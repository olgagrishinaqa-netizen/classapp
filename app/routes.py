"""HTML-страницы и JSON API classapp: аутентификация, задачи, новости,
учёт взносов/расходов, состав класса и управление пользователями."""

import json
import os
from datetime import date, datetime, timedelta
from functools import wraps
from uuid import uuid4

from flask import (
    Blueprint,
    current_app,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)
from flask_wtf.csrf import ValidationError as CSRFValidationError
from flask_wtf.csrf import generate_csrf, validate_csrf
from sqlalchemy import case, or_
from sqlalchemy.exc import IntegrityError
from werkzeug.utils import secure_filename as _werkzeug_secure_filename

from . import learning
from .audit import REGISTRATIONS, audit, audit_login, describe_device, mask_phone
from .extensions import db
from .forms import (
    WEEKDAY_CHOICES,
    BellScheduleEntryForm,
    ExpenseForm,
    GeneralInfoForm,
    LoginForm,
    NewsForm,
    PaymentForm,
    RegisterForm,
    RoleForm,
    ScheduleEntryForm,
    StudentForm,
    TaskForm,
    UserManagementForm,
    UserRoleForm,
)
from .learning import stats as learning_stats
from .models import (
    BellScheduleEntry,
    Expense,
    ExpenseReport,
    GeneralInfo,
    LearningAnswer,
    LearningAttempt,
    LoginEvent,
    News,
    NewsImage,
    Payment,
    ScheduleEntry,
    Student,
    Task,
    User,
    local_now,
)

bp = Blueprint("main", __name__)

STATUS_LABELS = {"created": "Создана", "in_progress": "В работе", "done": "Сделано"}
ROLE_LABELS = {"parent": "Родитель", "student": "Ученик", "admin": "Админ"}
ALLOWED_RECEIPT_EXTENSIONS = {"jpg", "jpeg", "png", "webp", "pdf"}
ALLOWED_IMAGE_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
ALLOWED_GENERAL_INFO_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png",
    "webp",
    "pdf",
    "doc",
    "docx",
    "xls",
    "xlsx",
}
MAX_NEWS_IMAGES = 10
WEEKDAY_LABELS = dict(WEEKDAY_CHOICES)


def current_user():
    """Возвращает залогиненного User по session['user_id'] либо None."""
    user_id = session.get("user_id")
    return db.session.get(User, user_id) if user_id else None


def secure_filename(filename):
    """Как werkzeug.secure_filename, но не теряет расширение у кириллических имён:
    «туалетка.jpg» у werkzeug превращается в «jpg» (без точки), и проверка
    расширения отклоняет файл. Здесь получится «file.jpg»."""
    filename = filename or ""
    stem, dot, extension = filename.rpartition(".")
    if not dot:
        return _werkzeug_secure_filename(filename)
    safe_extension = _werkzeug_secure_filename(extension)
    if not safe_extension:
        return ""
    safe_stem = _werkzeug_secure_filename(stem) or "file"
    return f"{safe_stem}.{safe_extension}"


def _has_allowed_extension(filename, allowed_extensions):
    """True, если расширение файла входит в белый список."""
    if "." not in filename:
        return False
    extension = filename.rsplit(".", 1)[1].lower()
    return extension in allowed_extensions


def _file_size_exceeds_limit(file_storage, max_bytes):
    """Проверяет размер загружаемого файла, не читая его целиком в память."""
    if not max_bytes:
        return False
    stream = file_storage.stream
    position = stream.tell()
    stream.seek(0, os.SEEK_END)
    size = stream.tell()
    stream.seek(position)
    return size > max_bytes


def _save_uploaded_file(
    file_storage,
    *,
    allowed_extensions,
    destination_folder,
    field_error_message,
):
    """Валидирует и сохраняет загруженный файл под уникальным именем.
    Возвращает (stored_name, None) либо (None, сообщение об ошибке)."""
    original_name = secure_filename(file_storage.filename)
    if not original_name:
        return None, "Укажите файл с допустимым именем."
    if not _has_allowed_extension(original_name, allowed_extensions):
        return None, field_error_message

    max_bytes = current_app.config.get("MAX_CONTENT_LENGTH")
    if _file_size_exceeds_limit(file_storage, max_bytes):
        max_mb = max(1, int(max_bytes // (1024 * 1024)))
        return None, f"Размер файла превышает лимит {max_mb} МБ."

    stored_name = f"{uuid4().hex}_{original_name}"
    os.makedirs(destination_folder, exist_ok=True)
    file_storage.save(os.path.join(destination_folder, stored_name))
    return stored_name, None


def _upload_folder():
    return current_app.config.get("UPLOAD_FOLDER", os.path.join(os.getcwd(), "uploads"))


def _receipts_folder():
    """Чеки лежат в подкаталоге общего UPLOAD_FOLDER: он на постоянном томе,
    входит в бэкап и отдаётся только авторизованным через /uploads/."""
    return os.path.join(_upload_folder(), "receipts")


def _attach_news_images(news_item, files):
    """Сохраняет загруженные файлы и прикрепляет их к новости (в сессию).
    Возвращает сообщение об ошибке либо None. Файлы, записанные до ошибки,
    удаляются, чтобы не оставлять сирот на диске."""
    files = [f for f in files if f and f.filename]
    if len(news_item.images) + len(files) > MAX_NEWS_IMAGES:
        return f"К новости можно прикрепить не более {MAX_NEWS_IMAGES} изображений."
    saved = []
    next_position = max((image.position for image in news_item.images), default=-1) + 1
    for file_storage in files:
        stored_name, error = _save_uploaded_file(
            file_storage,
            allowed_extensions=ALLOWED_IMAGE_EXTENSIONS,
            destination_folder=_upload_folder(),
            field_error_message="Допустимы JPG, PNG или WEBP.",
        )
        if error:
            for name in saved:
                _remove_uploaded_file(name)
            return error
        saved.append(stored_name)
        news_item.images.append(
            NewsImage(
                name=secure_filename(file_storage.filename),
                path=stored_name,
                position=next_position,
            )
        )
        next_position += 1
    return None


def _remove_uploaded_file(stored_name):
    try:
        os.remove(os.path.join(_upload_folder(), stored_name))
    except OSError:
        pass


def _remove_news_images(news_item, image_ids):
    """Открепляет выбранные картинки от новости. Возвращает имена файлов,
    которые нужно удалить с диска после успешного commit."""
    ids = {int(i) for i in image_ids if str(i).isdigit()}
    removed = []
    for image in list(news_item.images):
        if image.id in ids:
            news_item.images.remove(image)
            removed.append(image.path)
    return removed


def auth_required(view):
    """Декоратор для JSON API: требует активную сессию, иначе 401."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        if not current_user():
            return jsonify(error="Требуется авторизация"), 401
        return view(*args, **kwargs)

    return wrapped


def admin_required(view):
    """Декоратор для JSON API: требует роль admin, иначе 403."""

    @wraps(view)
    @auth_required
    def wrapped(*args, **kwargs):
        if not current_user().is_admin:
            return jsonify(error="Доступ только для администратора"), 403
        return view(*args, **kwargs)

    return wrapped


def login_required_page(view):
    """Декоратор для HTML-страниц: перенаправляет неавторизованных на /login."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        user = current_user()
        if not user or not user.is_authenticated:
            return redirect(url_for("main.login_page"))
        return view(*args, **kwargs)

    return wrapped


def admin_required_page(view):
    """Декоратор для HTML-страниц: доступ строго для роли администратора."""

    @wraps(view)
    @login_required_page
    def wrapped(*args, **kwargs):
        if not current_user().is_admin:
            flash("Доступ к этому разделу разрешён только администратору.", "error")
            return redirect(url_for("main.dashboard_page"))
        return view(*args, **kwargs)

    return wrapped


def user_json(user):
    """Сериализация User для JSON API."""
    return {
        "id": user.id,
        "full_name": user.full_name,
        "phone": user.phone,
        "role": user.role,
        "role_label": ROLE_LABELS.get(user.role, user.role),
    }


def task_json(task):
    """Сериализация Task для JSON API."""
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description or "",
        "deadline": task.deadline.strftime("%Y-%m-%d") if task.deadline else None,
        "status": task.status,
        "status_label": STATUS_LABELS[task.status],
        "priority": task.priority,
        "created_at": task.created_at.strftime("%d.%m.%Y"),
    }


PRIORITY_ORDER = {"high": 0, "medium": 1, "low": 2}


def _task_sort_key(task):
    """Сортировка активных задач: сначала по приоритету (высокий → низкий),
    внутри одного приоритета — по ближайшему дедлайну (без дедлайна — в конце)."""
    priority_rank = PRIORITY_ORDER.get(task.priority, 1)
    deadline_rank = task.deadline or date.max
    return (priority_rank, deadline_rank)


def news_json(news):
    """Сериализация News для JSON API."""
    return {
        "id": news.id,
        "title": news.title,
        "description": news.description or "",
        "status": news.status,
        "image_url": news.image_url,
        "image_urls": news.image_urls,
        "created_at": news.created_at.strftime("%d.%m.%Y %H:%M"),
        "updated_at": news.updated_at.strftime("%d.%m.%Y %H:%M"),
    }


@bp.get("/")
def index():
    return redirect(url_for("main.dashboard_page" if current_user() else "main.login_page"))


@bp.route("/login", methods=["GET", "POST"])
def login_page():
    if current_user():
        return redirect(url_for("main.tasks_page"))

    form = LoginForm()
    if form.validate_on_submit():
        phone = User.normalize_phone(form.username.data)
        user = User.query.filter_by(phone=phone).first()
        if user and user.check_password(form.password.data):
            user.last_login = local_now()
            db.session.commit()
            session["user_id"] = user.id
            session["active_role"] = "admin" if user.is_admin else user.role
            audit_login(True, phone, user)
            return redirect(url_for("main.dashboard_page"))
        audit_login(False, phone, reason="bad_password" if user else "unknown_user")
        flash("Неверный номер телефона или пароль.", "error")
    return render_template("login.html", form=form, show_navigation=False)


@bp.route("/register", methods=["GET", "POST"])
def register_page():
    if current_user():
        return redirect(url_for("main.tasks_page"))

    form = RegisterForm()
    if form.validate_on_submit():
        phone = User.normalize_phone(form.username.data)
        if not phone:
            form.username.errors.append("Введите корректный номер телефона.")
        elif User.query.filter_by(phone=phone).first():
            form.username.errors.append("Этот номер телефона уже зарегистрирован.")
            audit("register_rejected", phone=mask_phone(phone), reason="phone_exists")
        else:
            user = User(full_name=form.full_name.data.strip(), phone=phone, role="parent")
            user.set_password(form.password.data)
            db.session.add(user)
            db.session.commit()
            REGISTRATIONS.inc()
            audit("register", user_id=user.id, phone=mask_phone(phone))
            flash("Аккаунт создан. Теперь войдите в приложение.", "success")
            return redirect(url_for("main.login_page"))
    return render_template("register.html", form=form, show_navigation=False)


@bp.post("/logout")
def logout_page():
    audit("logout", user_id=session.get("user_id"), channel="web")
    session.clear()
    flash("Вы вышли из аккаунта.", "success")
    return redirect(url_for("main.login_page"))


def page_user():
    """Return the authenticated user and the session-selected presentation role."""
    user = current_user()
    if not user:
        return None, None
    active_role = session.get("active_role", user.role)
    if active_role == "admin" and not user.is_admin:
        active_role = user.role
        session["active_role"] = active_role
    return user, active_role


@bp.get("/dashboard")
def dashboard_page():
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))

    active_task_count = Task.query.filter(Task.status != "done").count()
    latest_news = News.query.filter_by(status="published").order_by(News.created_at.desc()).first()
    month_start = datetime.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    monthly_expenses = float(
        db.session.query(db.func.coalesce(db.func.sum(Expense.amount), 0))
        .filter(Expense.created_at >= month_start)
        .scalar()
        or 0
    )
    return render_template(
        "dashboard.html",
        user=user,
        current_user=user,
        active_role=active_role,
        active_task_count=active_task_count,
        monthly_expenses=monthly_expenses,
        latest_news=latest_news,
    )


@bp.route("/news", methods=["GET", "POST"])
def news_page():
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))

    form = NewsForm()
    can_manage = user.is_admin and active_role == "admin"
    if form.validate_on_submit():
        if not can_manage:
            flash("Публиковать новости может только администратор.", "error")
        else:
            news_item = News(
                title=form.title.data.strip(),
                description=form.description.data.strip(),
                status=form.status.data,
            )
            image_error = _attach_news_images(news_item, form.images.data or [])
            if image_error:
                form.images.errors.append(image_error)
            else:
                db.session.add(news_item)
                db.session.commit()
                flash("Новость сохранена.", "success")
                return redirect(url_for("main.news_page"))

    query = News.query.order_by(News.created_at.desc())
    if not can_manage:
        query = query.filter_by(status="published")
    return render_template(
        "news.html",
        user=user,
        current_user=user,
        active_role=active_role,
        can_manage_news=can_manage,
        form=form,
        news_items=query.all(),
    )


@bp.post("/news/<int:news_id>/delete")
def delete_news_page(news_id):
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if not user.is_admin or active_role != "admin":
        flash("Удалять новости может только администратор.", "error")
        return redirect(url_for("main.news_page"))
    news_item = db.session.get(News, news_id)
    if not news_item:
        flash("Новость не найдена.", "error")
    else:
        stored_names = [image.path for image in news_item.images]
        db.session.delete(news_item)
        db.session.commit()
        for name in stored_names:
            _remove_uploaded_file(name)
        flash("Новость удалена.", "success")
    return redirect(url_for("main.news_page"))


@bp.route("/news/<int:news_id>/edit", methods=["GET", "POST"])
def edit_news_page(news_id):
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if not user.is_admin or active_role != "admin":
        flash("Редактировать новости может только администратор.", "error")
        return redirect(url_for("main.news_page"))
    news_item = db.session.get(News, news_id)
    if not news_item:
        flash("Новость не найдена.", "error")
        return redirect(url_for("main.news_page"))
    form = NewsForm(
        data={
            "title": news_item.title,
            "description": news_item.description,
            "status": news_item.status,
        }
    )
    if form.validate_on_submit():
        removed_files = _remove_news_images(news_item, request.form.getlist("remove_images"))
        image_error = _attach_news_images(news_item, form.images.data or [])
        if image_error:
            db.session.rollback()
            form.images.errors.append(image_error)
        else:
            news_item.title = form.title.data.strip()
            news_item.description = form.description.data.strip()
            news_item.status = form.status.data
            db.session.commit()
            for name in removed_files:
                _remove_uploaded_file(name)
            flash("Новость обновлена.", "success")
            return redirect(url_for("main.news_page"))
    return render_template(
        "news_edit.html",
        user=user,
        current_user=user,
        active_role=active_role,
        form=form,
        news_item=news_item,
    )


@bp.route("/schedule", methods=["GET", "POST"])
@login_required_page
def schedule_page():
    user, active_role = page_user()
    can_manage = user.is_admin and active_role == "admin"

    form = ScheduleEntryForm()
    if request.method == "POST":
        if not can_manage:
            flash("Заполнять расписание класса может только администратор.", "error")
        elif form.validate_on_submit():
            entry = ScheduleEntry(
                day_of_week=form.day_of_week.data,
                lesson_number=form.lesson_number.data,
                subject=form.subject.data.strip(),
                teacher=(form.teacher.data or "").strip() or None,
                room=(form.room.data or "").strip() or None,
            )
            db.session.add(entry)
            try:
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
                flash("Урок с таким номером в этот день уже есть в расписании.", "error")
            else:
                flash("Урок добавлен в расписание.", "success")
                return redirect(url_for("main.schedule_page"))

    entries = ScheduleEntry.query.order_by(
        ScheduleEntry.day_of_week.asc(), ScheduleEntry.lesson_number.asc()
    ).all()
    entries_by_day = {day: [] for day, _ in WEEKDAY_CHOICES}
    for entry in entries:
        entries_by_day.setdefault(entry.day_of_week, []).append(entry)

    return render_template(
        "schedule.html",
        user=user,
        current_user=user,
        active_role=active_role,
        can_manage=can_manage,
        form=form,
        weekday_choices=WEEKDAY_CHOICES,
        entries_by_day=entries_by_day,
    )


@bp.post("/schedule/<int:entry_id>/edit")
@login_required_page
def edit_schedule_entry_page(entry_id):
    user, active_role = page_user()
    if not user.is_admin or active_role != "admin":
        flash("Редактировать расписание класса может только администратор.", "error")
        return redirect(url_for("main.schedule_page"))
    entry = db.session.get(ScheduleEntry, entry_id)
    if not entry:
        flash("Урок не найден.", "error")
        return redirect(url_for("main.schedule_page"))

    entry.day_of_week = int(request.form.get("day_of_week", entry.day_of_week))
    entry.lesson_number = int(request.form.get("lesson_number", entry.lesson_number))
    entry.subject = (request.form.get("subject") or entry.subject).strip()
    entry.teacher = (request.form.get("teacher") or "").strip() or None
    entry.room = (request.form.get("room") or "").strip() or None
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        flash("Урок с таким номером в этот день уже есть в расписании.", "error")
    else:
        flash("Урок обновлён.", "success")
    return redirect(url_for("main.schedule_page"))


@bp.post("/schedule/<int:entry_id>/delete")
@login_required_page
def delete_schedule_entry_page(entry_id):
    user, active_role = page_user()
    if not user.is_admin or active_role != "admin":
        flash("Удалять из расписания класса может только администратор.", "error")
        return redirect(url_for("main.schedule_page"))
    entry = db.session.get(ScheduleEntry, entry_id)
    if entry:
        db.session.delete(entry)
        db.session.commit()
        flash("Урок удалён из расписания.", "success")
    return redirect(url_for("main.schedule_page"))


@bp.route("/bell-schedule", methods=["GET", "POST"])
@login_required_page
def bell_schedule_page():
    user, active_role = page_user()
    can_manage = user.is_admin and active_role == "admin"

    form = BellScheduleEntryForm()
    if request.method == "POST":
        if not can_manage:
            flash("Заполнять расписание звонков может только администратор.", "error")
        elif form.validate_on_submit():
            if form.end_time.data <= form.start_time.data:
                form.end_time.errors.append("Время окончания должно быть позже времени начала.")
            else:
                entry = BellScheduleEntry(
                    lesson_number=form.lesson_number.data,
                    start_time=form.start_time.data,
                    end_time=form.end_time.data,
                )
                db.session.add(entry)
                try:
                    db.session.commit()
                except IntegrityError:
                    db.session.rollback()
                    flash("Урок с таким номером уже есть в расписании звонков.", "error")
                else:
                    flash("Строка расписания звонков добавлена.", "success")
                    return redirect(url_for("main.bell_schedule_page"))

    entries = BellScheduleEntry.query.order_by(BellScheduleEntry.lesson_number.asc()).all()
    return render_template(
        "bell_schedule.html",
        user=user,
        current_user=user,
        active_role=active_role,
        can_manage=can_manage,
        form=form,
        entries=entries,
    )


@bp.post("/bell-schedule/<int:entry_id>/edit")
@login_required_page
def edit_bell_schedule_entry_page(entry_id):
    user, active_role = page_user()
    if not user.is_admin or active_role != "admin":
        flash("Редактировать расписание звонков может только администратор.", "error")
        return redirect(url_for("main.bell_schedule_page"))
    entry = db.session.get(BellScheduleEntry, entry_id)
    if not entry:
        flash("Строка расписания не найдена.", "error")
        return redirect(url_for("main.bell_schedule_page"))

    try:
        start_time = datetime.strptime(request.form.get("start_time", ""), "%H:%M").time()
        end_time = datetime.strptime(request.form.get("end_time", ""), "%H:%M").time()
    except ValueError:
        flash("Укажите корректное время в формате ЧЧ:ММ.", "error")
        return redirect(url_for("main.bell_schedule_page"))
    if end_time <= start_time:
        flash("Время окончания должно быть позже времени начала.", "error")
        return redirect(url_for("main.bell_schedule_page"))

    entry.lesson_number = int(request.form.get("lesson_number", entry.lesson_number))
    entry.start_time = start_time
    entry.end_time = end_time
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        flash("Урок с таким номером уже есть в расписании звонков.", "error")
    else:
        flash("Строка расписания звонков обновлена.", "success")
    return redirect(url_for("main.bell_schedule_page"))


@bp.post("/bell-schedule/<int:entry_id>/delete")
@login_required_page
def delete_bell_schedule_entry_page(entry_id):
    user, active_role = page_user()
    if not user.is_admin or active_role != "admin":
        flash("Удалять из расписания звонков может только администратор.", "error")
        return redirect(url_for("main.bell_schedule_page"))
    entry = db.session.get(BellScheduleEntry, entry_id)
    if entry:
        db.session.delete(entry)
        db.session.commit()
        flash("Строка расписания звонков удалена.", "success")
    return redirect(url_for("main.bell_schedule_page"))


@bp.route("/info", methods=["GET", "POST"])
@login_required_page
def general_info_page():
    user, active_role = page_user()
    if user.role == "student":
        return redirect(url_for("main.learn_page"))
    can_manage = user.is_admin and active_role == "admin"

    form = GeneralInfoForm()
    if form.validate_on_submit():
        if not can_manage:
            flash("Заполнять общую информацию может только администратор.", "error")
        else:
            file_name = None
            file_path = None
            uploaded = form.file.data
            if uploaded and uploaded.filename:
                upload_folder = current_app.config.get(
                    "UPLOAD_FOLDER", os.path.join(os.getcwd(), "uploads")
                )
                file_path, file_error = _save_uploaded_file(
                    uploaded,
                    allowed_extensions=ALLOWED_GENERAL_INFO_EXTENSIONS,
                    destination_folder=upload_folder,
                    field_error_message="Допустимы изображения, PDF, DOC(X) или XLS(X).",
                )
                if file_error:
                    form.file.errors.append(file_error)
                else:
                    file_name = secure_filename(uploaded.filename)
            if not form.file.errors:
                db.session.add(
                    GeneralInfo(
                        description=form.description.data.strip(),
                        file_name=file_name,
                        file_path=file_path,
                    )
                )
                db.session.commit()
                flash("Информация добавлена.", "success")
                return redirect(url_for("main.general_info_page"))

    items = GeneralInfo.query.order_by(GeneralInfo.created_at.desc()).all()
    return render_template(
        "general_info.html",
        user=user,
        current_user=user,
        active_role=active_role,
        can_manage=can_manage,
        form=form,
        items=items,
    )


@bp.post("/info/<int:info_id>/delete")
@login_required_page
def delete_general_info_page(info_id):
    user, active_role = page_user()
    if not user.is_admin or active_role != "admin":
        flash("Удалять общую информацию может только администратор.", "error")
        return redirect(url_for("main.general_info_page"))
    item = db.session.get(GeneralInfo, info_id)
    if item:
        db.session.delete(item)
        db.session.commit()
        flash("Запись удалена.", "success")
    return redirect(url_for("main.general_info_page"))


@bp.route("/info/<int:info_id>/edit", methods=["GET", "POST"])
@login_required_page
def edit_general_info_page(info_id):
    user, active_role = page_user()
    if not user.is_admin or active_role != "admin":
        flash("Редактировать общую информацию может только администратор.", "error")
        return redirect(url_for("main.general_info_page"))
    item = db.session.get(GeneralInfo, info_id)
    if not item:
        flash("Запись не найдена.", "error")
        return redirect(url_for("main.general_info_page"))

    form = GeneralInfoForm(description=item.description)
    if form.validate_on_submit():
        uploaded = form.file.data
        if uploaded and uploaded.filename:
            upload_folder = current_app.config.get(
                "UPLOAD_FOLDER", os.path.join(os.getcwd(), "uploads")
            )
            file_path, file_error = _save_uploaded_file(
                uploaded,
                allowed_extensions=ALLOWED_GENERAL_INFO_EXTENSIONS,
                destination_folder=upload_folder,
                field_error_message="Допустимы изображения, PDF, DOC(X) или XLS(X).",
            )
            if file_error:
                form.file.errors.append(file_error)
            else:
                item.file_name = secure_filename(uploaded.filename)
                item.file_path = file_path
        if not form.file.errors:
            item.description = form.description.data.strip()
            db.session.commit()
            flash("Запись обновлена.", "success")
            return redirect(url_for("main.general_info_page"))

    return render_template(
        "general_info_edit.html",
        user=user,
        current_user=user,
        active_role=active_role,
        form=form,
        item=item,
    )


LOGIN_LOG_FILTERS = {
    "success": ("login_success",),
    "failed": ("login_failed",),
    "logout": ("logout",),
    "register": ("register", "register_rejected"),
}
LOGIN_EVENT_LABELS = {
    "login_success": "Вход",
    "login_failed": "Неудачный вход",
    "logout": "Выход",
    "register": "Регистрация",
    "register_rejected": "Регистрация отклонена",
}
LOGIN_REASON_LABELS = {
    "bad_password": "неверный пароль",  # nosec B105 - текст метки, не пароль
    "unknown_user": "номер не найден",
    "phone_exists": "номер уже занят",
}


@bp.get("/admin/login-log")
def login_log_page():
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if not user.is_admin or active_role != "admin":
        flash("Журнал входов доступен только администратору.", "error")
        return redirect(url_for("main.dashboard_page"))

    selected = request.args.get("filter", "")
    query = LoginEvent.query.order_by(LoginEvent.created_at.desc(), LoginEvent.id.desc())
    if selected in LOGIN_LOG_FILTERS:
        query = query.filter(LoginEvent.event.in_(LOGIN_LOG_FILTERS[selected]))
    page = request.args.get("page", 1, type=int)
    pagination = query.paginate(page=max(page, 1), per_page=30, error_out=False)

    user_ids = {event.user_id for event in pagination.items if event.user_id}
    names = (
        {u.id: u.full_name for u in User.query.filter(User.id.in_(user_ids)).all()}
        if user_ids
        else {}
    )

    since = local_now() - timedelta(hours=24)
    recent = LoginEvent.query.filter(LoginEvent.created_at >= since)
    stats = {
        "success": recent.filter_by(event="login_success").count(),
        "failed": recent.filter_by(event="login_failed").count(),
        "users": (
            db.session.query(db.func.count(db.distinct(LoginEvent.user_id)))
            .filter(LoginEvent.created_at >= since, LoginEvent.event == "login_success")
            .scalar()
            or 0
        ),
    }
    rows = [
        {
            "time": event.created_at,
            "label": LOGIN_EVENT_LABELS.get(event.event, event.event),
            "kind": event.event,
            "name": names.get(event.user_id)
            or ("удалённый пользователь" if event.user_id else None),
            "phone": event.phone,
            "ip": event.ip,
            "device": describe_device(event.user_agent),
            "channel": event.channel,
            "reason": LOGIN_REASON_LABELS.get(event.reason, event.reason),
        }
        for event in pagination.items
    ]
    return render_template(
        "login_log.html",
        user=user,
        current_user=user,
        active_role=active_role,
        rows=rows,
        pagination=pagination,
        selected=selected,
        stats=stats,
    )


def _user_form():
    """Форма пользователя с актуальным списком родителей для выбора."""
    form = UserManagementForm()
    parents = User.query.filter_by(role="parent").order_by(User.full_name.asc()).all()
    form.parent_id.choices = [("", "— выберите родителя —")] + [
        (str(p.id), f"{p.full_name} (+{p.phone})") for p in parents
    ]
    return form


def _resolve_parent(form):
    """Возвращает (parent_id, ошибка). Родитель нужен только ученику и должен иметь роль parent."""
    if form.role.data != "student":
        return None, None
    raw = (form.parent_id.data or "").strip()
    if not raw:
        return None, "Выберите родителя ученика."
    parent = db.session.get(User, int(raw)) if raw.isdigit() else None
    if not parent or parent.role != "parent":
        return None, "Выберите родителя из списка."
    return parent.id, None


@bp.route("/users", methods=["GET", "POST"])
def users_page():
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if not user.is_admin or active_role != "admin":
        flash("Доступ к пользователям разрешен только администратору.", "error")
        return redirect(url_for("main.dashboard_page"))

    form = _user_form()
    if request.method == "POST":
        if request.form.get("action") != "create_user":
            flash("Неизвестное действие.", "error")
        elif not form.validate_on_submit():
            flash("Проверьте заполнение обязательных полей.", "error")
        else:
            phone = User.normalize_phone(form.phone.data)
            if not phone.startswith("375") or len(phone) != 12:
                form.phone.errors.append("Введите номер в формате +375 (XX) XXX-XX-XX.")
            elif User.query.filter_by(phone=phone).first():
                form.phone.errors.append("Этот номер телефона уже зарегистрирован.")
            elif _resolve_parent(form)[1]:
                form.parent_id.errors.append(_resolve_parent(form)[1])
            else:
                full_name = " ".join(
                    part.strip()
                    for part in (
                        form.last_name.data,
                        form.first_name.data,
                        form.middle_name.data or "",
                    )
                    if part.strip()
                )
                new_user = User(
                    full_name=full_name,
                    phone=phone,
                    role=form.role.data,
                    parent_id=_resolve_parent(form)[0],
                )
                if form.password.data:
                    new_user.set_password(form.password.data)
                else:
                    form.password.errors.append("Укажите пароль не короче 6 символов.")
                if not form.password.errors:
                    db.session.add(new_user)
                    db.session.commit()
                    flash("Пользователь создан.", "success")
                    return redirect(url_for("main.users_page"))

    selected_role = request.args.get("role_filter")
    query = User.query
    if selected_role in {"parent", "student"}:
        query = query.filter_by(role=selected_role)
    role_order = case((User.role == "admin", 0), else_=1)
    users_list = query.order_by(role_order, User.full_name.asc()).all()
    return render_template(
        "users.html",
        user=user,
        current_user=user,
        active_role=active_role,
        users=users_list,
        selected_role=selected_role,
        form=form,
        role_form=UserRoleForm(),
    )


@bp.post("/users/edit/<int:user_id>")
def edit_user_page(user_id):
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if not user.is_admin or active_role != "admin":
        flash("Редактировать пользователей может только администратор.", "error")
        return redirect(url_for("main.dashboard_page"))

    target_user = db.session.get(User, user_id)
    if not target_user:
        flash("Пользователь не найден.", "error")
        return redirect(url_for("main.users_page"))
    form = _user_form()
    if not form.validate_on_submit():
        flash("Проверьте заполнение обязательных полей.", "error")
        return redirect(url_for("main.users_page"))

    parent_id, parent_error = _resolve_parent(form)
    phone = User.normalize_phone(form.phone.data)
    existing_user = User.query.filter_by(phone=phone).first()
    if not phone.startswith("375") or len(phone) != 12:
        flash("Введите номер в формате +375 (XX) XXX-XX-XX.", "error")
    elif existing_user and existing_user.id != target_user.id:
        flash("Этот номер телефона уже зарегистрирован.", "error")
    elif (
        target_user.is_admin
        and form.role.data != "admin"
        and User.query.filter_by(role="admin").count() == 1
    ):
        flash("Нельзя изменить роль последнего администратора.", "error")
    elif parent_error and not (target_user.role == "student" and target_user.parent_id is None):
        flash(parent_error, "error")
    else:
        target_user.parent_id = parent_id
        target_user.full_name = " ".join(
            part.strip()
            for part in (form.last_name.data, form.first_name.data, form.middle_name.data or "")
            if part.strip()
        )
        target_user.phone = phone
        target_user.role = form.role.data
        if form.password.data:
            target_user.set_password(form.password.data)
        db.session.commit()
        flash("Данные пользователя обновлены.", "success")
    return redirect(url_for("main.users_page"))


@bp.post("/users/delete/<int:user_id>")
def delete_user_page(user_id):
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if not user.is_admin or active_role != "admin":
        flash("Удалять пользователей может только администратор.", "error")
        return redirect(url_for("main.dashboard_page"))

    target_user = db.session.get(User, user_id)
    if not target_user:
        flash("Пользователь не найден.", "error")
    elif target_user.id == user.id:
        flash("Нельзя удалить собственный аккаунт.", "error")
    elif target_user.is_admin and User.query.filter_by(role="admin").count() == 1:
        flash("Нельзя удалить последнего администратора.", "error")
    elif target_user.payments:
        flash("Нельзя удалить пользователя с историей взносов.", "error")
    else:
        db.session.delete(target_user)
        db.session.commit()
        flash("Пользователь удален.", "success")
    return redirect(url_for("main.users_page"))


@bp.post("/users/<int:user_id>/role")
def update_user_role_page(user_id):
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if not user.is_admin or active_role != "admin":
        flash("Изменять роли может только администратор.", "error")
        return redirect(url_for("main.dashboard_page"))
    form = UserRoleForm()
    target_user = db.session.get(User, user_id)
    if not target_user:
        flash("Пользователь не найден.", "error")
    elif form.validate_on_submit():
        next_role = form.role.data
        if (
            target_user.is_admin
            and next_role != "admin"
            and User.query.filter_by(role="admin").count() == 1
        ):
            flash("Нельзя изменить роль последнего администратора.", "error")
        else:
            target_user.role = next_role
            if next_role != "student":
                target_user.parent_id = None
            db.session.commit()
            flash("Роль пользователя обновлена.", "success")
    else:
        flash("Выберите корректную роль.", "error")
    return redirect(url_for("main.users_page"))


@bp.route("/admin/students", methods=["GET", "POST"])
@login_required_page
def admin_students_page():
    user, active_role = page_user()
    if getattr(user, "role", None) != "admin":
        flash("Доступ к разделу «Состав класса» разрешён только администратору.", "error")
        return redirect(url_for("main.index"))

    form = StudentForm()

    if request.method == "POST":
        if form.validate_on_submit():
            new_student = Student(
                last_name=form.last_name.data.strip(),
                first_name=form.first_name.data.strip(),
                birth_date=form.birth_date.data,
            )
            db.session.add(new_student)
            try:
                db.session.commit()
            except IntegrityError:
                db.session.rollback()
                flash(
                    f"Ученик «{new_student.last_name} {new_student.first_name}» "
                    "уже есть в списке класса.",
                    "error",
                )
            else:
                current_app.logger.info(
                    "student_created",
                    extra={
                        "event": "student_created",
                        "student_id": new_student.id,
                        "student_full_name": new_student.full_name,
                        "admin_id": user.id,
                        "admin_full_name": user.full_name,
                    },
                )
                flash(
                    f"Ученик «{new_student.full_name}» добавлен в состав класса.",
                    "success",
                )
                return redirect(url_for("main.admin_students_page"))
        else:
            flash("Проверьте правильность заполнения формы.", "error")

    search_query = (request.args.get("search") or "").strip()
    students_query = Student.query
    if search_query:
        words = search_query.split()
        for word in words:
            pattern = f"%{word}%"
            students_query = students_query.filter(
                or_(Student.last_name.ilike(pattern), Student.first_name.ilike(pattern))
            )

    students = students_query.order_by(Student.last_name.asc(), Student.first_name.asc()).all()

    return render_template(
        "admin_students.html",
        form=form,
        students=students,
        search_query=search_query,
        user=user,
        current_user=user,
        active_role=active_role,
    )


def _students_page_redirect():
    search_query = (request.args.get("search") or request.form.get("search") or "").strip()
    if search_query:
        return redirect(url_for("main.admin_students_page", search=search_query))
    return redirect(url_for("main.admin_students_page"))


@bp.post("/admin/students/<int:student_id>/edit")
@login_required_page
def edit_student_page(student_id):
    user, active_role = page_user()
    if getattr(user, "role", None) != "admin":
        flash("Редактировать состав класса может только администратор.", "error")
        return redirect(url_for("main.index"))

    student = db.session.get(Student, student_id)
    if not student:
        flash("Ученик не найден.", "error")
        return _students_page_redirect()

    form = StudentForm()
    if form.validate_on_submit():
        student.last_name = form.last_name.data.strip()
        student.first_name = form.first_name.data.strip()
        student.birth_date = form.birth_date.data
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash(
                f"Ученик «{form.last_name.data.strip()} {form.first_name.data.strip()}» "
                "уже есть в списке класса.",
                "error",
            )
        else:
            current_app.logger.info(
                "student_updated",
                extra={
                    "event": "student_updated",
                    "student_id": student.id,
                    "student_full_name": student.full_name,
                    "admin_id": user.id,
                    "admin_full_name": user.full_name,
                },
            )
            flash(f"Данные ученика «{student.full_name}» обновлены.", "success")
    else:
        flash("Проверьте правильность заполнения формы.", "error")
    return _students_page_redirect()


@bp.post("/admin/students/<int:student_id>/delete")
@login_required_page
def delete_student_page(student_id):
    user, active_role = page_user()
    if getattr(user, "role", None) != "admin":
        flash("Удалять учеников может только администратор.", "error")
        return redirect(url_for("main.index"))

    student = db.session.get(Student, student_id)
    if not student:
        flash("Ученик не найден.", "error")
        return _students_page_redirect()

    student_full_name = student.full_name
    db.session.delete(student)
    db.session.commit()
    current_app.logger.info(
        "student_deleted",
        extra={
            "event": "student_deleted",
            "student_id": student_id,
            "student_full_name": student_full_name,
            "admin_id": user.id,
            "admin_full_name": user.full_name,
        },
    )
    flash(f"Ученик «{student_full_name}» удалён из состава класса.", "success")
    return _students_page_redirect()


@bp.route("/profile", methods=["GET", "POST"])
def profile_page():
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))

    form = RoleForm()
    form.role.data = active_role
    return render_template(
        "profile.html",
        user=user,
        current_user=user,
        active_role=active_role,
        form=form,
    )


@bp.post("/change_role")
def change_role():
    user = current_user()
    if not user:
        return redirect(url_for("main.login_page"))
    form = RoleForm()
    if not form.validate_on_submit():
        flash("Выберите корректную роль.", "error")
    elif form.role.data == "admin" and not user.is_admin:
        flash("Режим администратора недоступен для этого аккаунта.", "error")
    else:
        session["active_role"] = form.role.data
        flash(f"Включен режим: {ROLE_LABELS[form.role.data]}.", "success")
    return redirect(url_for("main.profile_page"))


@bp.route("/tasks", methods=["GET", "POST"])
def tasks_page():
    user = current_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if user.role == "student":
        return redirect(url_for("main.learn_page"))

    form = TaskForm()
    if request.method == "POST":
        if not user.is_admin:
            flash("Создавать задачи может только администратор.", "error")
            return redirect(url_for("main.tasks_page"))
        if form.validate_on_submit():
            db.session.add(
                Task(
                    title=form.title.data.strip(),
                    description=(form.description.data or "").strip(),
                    deadline=form.deadline.data,
                    priority=form.priority.data,
                )
            )
            db.session.commit()
            flash("Задача создана.", "success")
            return redirect(url_for("main.tasks_page"))
        else:
            flash("Проверьте правильность заполнения формы.", "error")

    active_tasks = Task.query.filter(Task.status != "done").order_by(Task.created_at.desc()).all()
    active_tasks = sorted(active_tasks, key=_task_sort_key)
    completed_tasks = (
        Task.query.filter(Task.status == "done").order_by(Task.created_at.desc()).all()
    )
    return render_template(
        "tasks.html",
        user=user,
        current_user=user,
        form=form,
        now_date=datetime.now().date(),
        active_tasks=active_tasks,
        completed_tasks=completed_tasks,
    )


@bp.post("/tasks/<int:task_id>/complete")
def complete_task_page(task_id):
    user = current_user()
    if not user:
        return redirect(url_for("main.login_page"))
    task = db.session.get(Task, task_id)
    if not task:
        flash("Задача не найдена.", "error")
    elif not user.is_admin:
        flash("Изменять статус задач может только администратор.", "error")
    else:
        task.status = "done" if task.status != "done" else "created"
        db.session.commit()
        flash("Статус задачи обновлен.", "success")
    return redirect(url_for("main.tasks_page"))


@bp.route("/expenses", methods=["GET", "POST"])
def expenses_page():
    user, active_role = page_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if user.role == "student":
        return redirect(url_for("main.learn_page"))

    expense_form = ExpenseForm()
    payment_form = PaymentForm()
    students = Student.query.order_by(Student.last_name, Student.first_name).all()
    payment_form.student_id.choices = [(student.id, student.full_name) for student in students]
    can_manage = user.is_admin

    if request.method == "POST":
        if not can_manage:
            flash("Добавлять взносы и расходы может только администратор.", "error")
        elif request.form.get("action") == "add_payment":
            if not students:
                flash("Сначала добавьте учеников в состав класса.", "error")
            elif payment_form.validate_on_submit():
                payer = db.session.get(Student, payment_form.student_id.data)
                if not payer:
                    flash("Выберите ученика из состава класса.", "error")
                else:
                    db.session.add(Payment(student_id=payer.id, amount=payment_form.amount.data))
                    db.session.commit()
                    flash("Взнос успешно зафиксирован.", "success")
                    return redirect(url_for("main.expenses_page"))
            else:
                flash("Взнос не сохранён: проверьте поля формы.", "error")
        elif request.form.get("action") == "add_expense":
            if expense_form.validate_on_submit():
                receipt_filename = None
                receipt = expense_form.receipt.data
                if receipt:
                    receipt_dir = _receipts_folder()
                    receipt_filename, receipt_error = _save_uploaded_file(
                        receipt,
                        allowed_extensions=ALLOWED_RECEIPT_EXTENSIONS,
                        destination_folder=receipt_dir,
                        field_error_message="Допустимы JPG, PNG, WEBP или PDF.",
                    )
                    if receipt_error:
                        expense_form.receipt.errors.append(receipt_error)
                if not expense_form.receipt.errors:
                    db.session.add(
                        Expense(
                            title=expense_form.title.data.strip(),
                            amount=expense_form.amount.data,
                            category=(expense_form.category.data or "Общие").strip(),
                            receipt_path=receipt_filename,
                        )
                    )
                    db.session.commit()
                    flash("Расход успешно добавлен.", "success")
                    return redirect(url_for("main.expenses_page"))
            if expense_form.errors:
                flash("Расход не сохранён: проверьте поля формы.", "error")
        else:
            flash("Неизвестное действие.", "error")

    total_deposited = db.session.query(db.func.coalesce(db.func.sum(Payment.amount), 0)).scalar()
    total_spent = db.session.query(db.func.coalesce(db.func.sum(Expense.amount), 0)).scalar()
    current_balance = total_deposited - total_spent
    return render_template(
        "expenses.html",
        user=user,
        current_user=user,
        active_role=active_role,
        can_manage=can_manage,
        expense_form=expense_form,
        payment_form=payment_form,
        expenses=Expense.query.order_by(Expense.created_at.desc()).all(),
        payments=Payment.query.order_by(Payment.created_at.desc()).all(),
        total_deposited=total_deposited,
        total_spent=total_spent,
        total_expenses=total_spent,
        current_balance=current_balance,
        balance=current_balance,
    )


@bp.route("/expenses/edit/<int:expense_id>", methods=["GET", "POST"])
def edit_expense_page(expense_id):
    user = current_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if not user.is_admin:
        flash("Редактировать расходы может только администратор.", "error")
        return redirect(url_for("main.expenses_page"))

    expense = db.session.get(Expense, expense_id)
    if not expense:
        flash("Расход не найден.", "error")
        return redirect(url_for("main.expenses_page"))

    form = ExpenseForm(obj=expense)
    if form.validate_on_submit():
        receipt = form.receipt.data
        if receipt:
            receipt_dir = _receipts_folder()
            receipt_filename, receipt_error = _save_uploaded_file(
                receipt,
                allowed_extensions=ALLOWED_RECEIPT_EXTENSIONS,
                destination_folder=receipt_dir,
                field_error_message="Допустимы JPG, PNG, WEBP или PDF.",
            )
            if receipt_error:
                form.receipt.errors.append(receipt_error)
            else:
                expense.receipt_path = receipt_filename
        if not form.receipt.errors:
            expense.title = form.title.data.strip()
            expense.amount = form.amount.data
            expense.category = (form.category.data or "Общие").strip()
            db.session.commit()
            flash("Расход обновлен.", "success")
            return redirect(url_for("main.expenses_page"))

    return render_template(
        "expense_edit.html", user=user, current_user=user, form=form, expense=expense
    )


@bp.route("/payments/edit/<int:payment_id>", methods=["GET", "POST"])
def edit_payment_page(payment_id):
    user = current_user()
    if not user:
        return redirect(url_for("main.login_page"))
    if not user.is_admin:
        flash("Редактировать взносы может только администратор.", "error")
        return redirect(url_for("main.expenses_page"))

    payment = db.session.get(Payment, payment_id)
    if not payment:
        flash("Взнос не найден.", "error")
        return redirect(url_for("main.expenses_page"))

    students = Student.query.order_by(Student.last_name, Student.first_name).all()
    form = PaymentForm(obj=payment)
    form.student_id.choices = [(student.id, student.full_name) for student in students]
    if form.validate_on_submit():
        payer = db.session.get(Student, form.student_id.data)
        if not payer:
            form.student_id.errors.append("Выберите ученика из состава класса.")
        else:
            payment.student_id = payer.id
            payment.amount = form.amount.data
            db.session.commit()
            flash("Взнос обновлен.", "success")
            return redirect(url_for("main.expenses_page"))

    return render_template(
        "payment_edit.html", user=user, current_user=user, form=form, payment=payment
    )


@bp.post("/api/login")
def login():
    data = request.get_json(silent=True)
    if data is None:
        data = request.form or {}
    phone = User.normalize_phone(data.get("phone"))
    user = User.query.filter_by(phone=phone).first()
    if not user or not user.check_password(data.get("password") or ""):
        audit_login(False, phone, reason="bad_password" if user else "unknown_user", channel="api")
        return jsonify(error="Неверный телефон или пароль"), 401
    user.last_login = local_now()
    db.session.commit()
    session["user_id"] = user.id
    session["active_role"] = "admin" if user.is_admin else user.role
    audit_login(True, phone, user, channel="api")
    return jsonify(user=user_json(user), active_role=session["active_role"])


@bp.post("/api/logout")
def logout():
    audit("logout", user_id=session.get("user_id"), channel="api")
    session.clear()
    return jsonify(ok=True)


@bp.get("/api/me")
def me():
    user = current_user()
    if not user:
        return jsonify(user=None)
    return jsonify(user=user_json(user), active_role=session.get("active_role", user.role))


@bp.post("/api/role")
@auth_required
def switch_role():
    user = current_user()
    role = (request.get_json(silent=True) or {}).get("role")
    if role not in {"admin", "parent"} or (role == "admin" and not user.is_admin):
        return jsonify(error="Недопустимая роль"), 400
    session["active_role"] = role
    return jsonify(active_role=role)


@bp.get("/api/users")
@admin_required
def users():
    return jsonify(
        users=[user_json(user) for user in User.query.order_by(User.created_at.desc()).all()]
    )


@bp.post("/api/users")
@admin_required
def create_user():
    data = request.form if request.form else (request.get_json(silent=True) or {})
    required = ["full_name", "phone", "role", "password"]
    cleaned = {field: str(data.get(field, "") or "").strip() for field in required}
    if any(not value for value in cleaned.values()):
        return jsonify(error="Заполните все обязательные поля"), 400

    role_aliases = {
        "parent": "parent",
        "родитель": "parent",
        "student": "student",
        "ученик": "student",
    }
    role = role_aliases.get(cleaned["role"].lower(), cleaned["role"]) if cleaned["role"] else ""
    if role not in {"parent", "student"}:
        return jsonify(error="Роль должна быть Родитель или Ученик"), 400

    normalized_phone = User.normalize_phone(cleaned["phone"])
    if not normalized_phone:
        return jsonify(error="Введите корректный номер телефона"), 400
    user = User(full_name=cleaned["full_name"], phone=normalized_phone, role=role)
    user.set_password(cleaned["password"])
    db.session.add(user)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify(error="Такой номер телефона уже используется"), 409
    return jsonify(user=user_json(user)), 201


@bp.put("/api/users/<int:user_id>")
@admin_required
def update_user(user_id):
    user = db.session.get(User, user_id)
    if not user:
        return jsonify(error="Пользователь не найден"), 404

    actor = current_user()
    data = request.get_json(silent=True) or {}
    if "full_name" in data and str(data["full_name"]).strip():
        user.full_name = str(data["full_name"]).strip()
    if "role" in data and str(data["role"]).strip():
        role_aliases = {
            "parent": "parent",
            "родитель": "parent",
            "student": "student",
            "ученик": "student",
            "admin": "admin",
            "админ": "admin",
        }
        raw_role = str(data["role"]).strip().lower()
        next_role = role_aliases.get(raw_role, raw_role)
        if next_role not in {"parent", "student", "admin"}:
            return jsonify(error="Недопустимая роль"), 400
        if (
            user.is_admin
            and next_role != "admin"
            and User.query.filter_by(role="admin").count() == 1
        ):
            return jsonify(error="Нельзя изменить роль последнего администратора"), 400
        if actor and actor.id == user.id and actor.is_admin and next_role != "admin":
            return jsonify(error="Нельзя понизить собственную роль администратора через API"), 400
        user.role = next_role
    if "phone" in data and str(data["phone"]).strip():
        normalized_phone = User.normalize_phone(data["phone"])
        if not normalized_phone:
            return jsonify(error="Введите корректный номер телефона"), 400
        user.phone = normalized_phone
    if data.get("password"):
        user.set_password(data["password"])
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify(error="Такой номер телефона уже используется"), 409
    return jsonify(user=user_json(user))


@bp.get("/api/news")
@auth_required
def news():
    user = current_user()
    query = News.query.order_by(News.created_at.desc())
    if not user or not user.is_admin:
        query = query.filter_by(status="published")
    return jsonify(news=[news_json(item) for item in query.all()])


@bp.post("/api/news")
@admin_required
def create_news():
    data = request.form if request.form else (request.get_json(silent=True) or {})
    title = (data.get("title") or "").strip()
    description = (data.get("description") or "").strip()
    status = (data.get("status") or "draft").strip()
    if not title or not description:
        return jsonify(error="Укажите заголовок и описание новости"), 400
    if status not in {"draft", "published"}:
        return jsonify(error="Некорректный статус новости"), 400

    news_item = News(title=title, description=description, status=status)
    image_error = _attach_news_images(
        news_item, request.files.getlist("image") + request.files.getlist("images")
    )
    if image_error:
        return jsonify(error=image_error), 400
    db.session.add(news_item)
    db.session.commit()
    return jsonify(news=news_json(news_item)), 201


@bp.patch("/api/news/<int:news_id>")
@admin_required
def update_news(news_id):
    news_item = db.session.get(News, news_id)
    if not news_item:
        return jsonify(error="Новость не найдена"), 404

    data = request.form if request.form else (request.get_json(silent=True) or {})
    if "title" in data and str(data.get("title") or "").strip():
        news_item.title = str(data["title"]).strip()
    if "description" in data and str(data.get("description") or "").strip():
        news_item.description = str(data["description"]).strip()
    if "status" in data and str(data.get("status") or "").strip() in {"draft", "published"}:
        news_item.status = str(data["status"]).strip()

    removed_files = _remove_news_images(
        news_item, data.getlist("remove_images") if hasattr(data, "getlist") else []
    )
    image_error = _attach_news_images(
        news_item, request.files.getlist("image") + request.files.getlist("images")
    )
    if image_error:
        db.session.rollback()
        return jsonify(error=image_error), 400
    db.session.commit()
    for name in removed_files:
        _remove_uploaded_file(name)
    return jsonify(news=news_json(news_item))


@bp.get("/api/tasks")
@auth_required
def tasks():
    return jsonify(
        tasks=[task_json(task) for task in Task.query.order_by(Task.created_at.desc()).all()]
    )


@bp.post("/api/tasks")
@admin_required
def create_task():
    data = request.get_json(silent=True) or {}
    if not (data.get("title") or "").strip():
        return jsonify(error="Укажите название задачи"), 400
    deadline = None
    raw_deadline = (data.get("deadline") or "").strip()
    if raw_deadline:
        try:
            deadline = datetime.strptime(raw_deadline, "%Y-%m-%d").date()
        except ValueError:
            return jsonify(error="Некорректный формат дедлайна, ожидается ГГГГ-ММ-ДД"), 400
    task = Task(
        title=data["title"].strip(),
        description=(data.get("description") or "").strip(),
        deadline=deadline,
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(task=task_json(task)), 201


@bp.patch("/api/tasks/<int:task_id>")
@admin_required
def update_task(task_id):
    task = db.session.get(Task, task_id)
    data = request.get_json(silent=True) or {}
    if not task or data.get("status") not in STATUS_LABELS:
        return jsonify(error="Задача или статус не найдены"), 404
    task.status = data["status"]
    db.session.commit()
    return jsonify(task=task_json(task))


@bp.get("/api/reports")
@admin_required
def reports():
    reports_data = []
    for report in ExpenseReport.query.order_by(ExpenseReport.created_at.desc()).all():
        reports_data.append(
            {
                "id": report.id,
                "income": float(report.income),
                "items": report.expense_items or [],
                "total_expenses": report.total_expenses,
                "balance": report.balance,
                "receipt_name": report.receipt_name,
            }
        )
    return jsonify(reports=reports_data)


@bp.post("/api/reports")
@admin_required
def create_report():
    try:
        income = float(request.form.get("income", "0"))
        items = json.loads(request.form.get("items", "[]"))
    except (TypeError, ValueError):
        return jsonify(error="Проверьте суммы"), 400
    if income < 0 or not isinstance(items, list):
        return jsonify(error="Некорректные данные отчетности"), 400
    normalized = []
    for item in items:
        try:
            amount = float(item.get("amount", 0))
            if not item.get("title") or amount < 0:
                raise ValueError
            normalized.append({"title": item["title"].strip(), "amount": amount})
        except (AttributeError, TypeError, ValueError):
            return jsonify(error="Каждая статья должна иметь название и сумму"), 400
    receipt = request.files.get("receipt")
    receipt_name = None
    receipt_path = None
    if receipt and receipt.filename:
        upload_folder = current_app.config.get(
            "UPLOAD_FOLDER", os.path.join(os.getcwd(), "uploads")
        )
        receipt_path, receipt_error = _save_uploaded_file(
            receipt,
            allowed_extensions=ALLOWED_RECEIPT_EXTENSIONS,
            destination_folder=upload_folder,
            field_error_message="Допустимы JPG, PNG, WEBP или PDF.",
        )
        if receipt_error:
            return jsonify(error=receipt_error), 400
        receipt_name = secure_filename(receipt.filename)
    report = ExpenseReport(
        income=income,
        expense_items=normalized,
        receipt_name=receipt_name,
        receipt_path=receipt_path,
    )
    db.session.add(report)
    db.session.commit()
    return (
        jsonify(
            report={
                "income": income,
                "items": normalized,
                "total_expenses": report.total_expenses,
                "balance": report.balance,
            }
        ),
        201,
    )


@bp.get("/uploads/<path:filename>")
@auth_required
def uploaded_file(filename):
    upload_folder = current_app.config.get("UPLOAD_FOLDER", os.path.join(os.getcwd(), "uploads"))
    return send_from_directory(upload_folder, filename)


# ---------------------------------------------------------------------------
# Раздел ученика: тесты по предметам 5 класса с подсказками из правил
# ---------------------------------------------------------------------------

LEARNING_ROLES = {"student", "admin"}


def learning_required(view):
    """Раздел «Учёба» доступен ученику (и администратору для проверки содержимого)."""

    @wraps(view)
    @login_required_page
    def wrapped(*args, **kwargs):
        if current_user().role not in LEARNING_ROLES:
            flash("Раздел «Учёба» доступен только ученикам.", "error")
            return redirect(url_for("main.dashboard_page"))
        return view(*args, **kwargs)

    return wrapped


def _best_scores(user_id, subject_slug=None):
    """{(предмет, тема): (лучший балл, всего)} по сохранённым попыткам ученика."""
    query = db.session.query(
        LearningAttempt.subject,
        LearningAttempt.topic,
        db.func.max(LearningAttempt.score),
        db.func.max(LearningAttempt.total),
    ).filter(LearningAttempt.user_id == user_id)
    if subject_slug:
        query = query.filter(LearningAttempt.subject == subject_slug)
    rows = query.group_by(LearningAttempt.subject, LearningAttempt.topic).all()
    return {(subject, topic): (best, total) for subject, topic, best, total in rows}


@bp.get("/learn")
@learning_required
def learn_page():
    best = _best_scores(current_user().id)
    subjects = []
    for subject in learning.CATALOG.values():
        topics_total = len(subject["topics"])
        done = sum(
            1
            for slug, topic in subject["topics"].items()
            if best.get((subject["slug"], slug), (0, 0))[0] == len(topic["questions"])
        )
        subjects.append({**subject, "topics_total": topics_total, "topics_done": done})
    return render_template(
        "learn.html",
        subjects=subjects,
        problems=learning_stats.problem_rules(current_user().id),
        unresolved=learning_stats.unresolved_count(current_user().id),
        current_user=current_user(),
        user=current_user(),
    )


@bp.get("/learn/<subject_slug>")
@learning_required
def learn_subject_page(subject_slug):
    subject = learning.get_subject(subject_slug)
    if not subject:
        flash("Такого предмета нет.", "error")
        return redirect(url_for("main.learn_page"))
    best = _best_scores(current_user().id, subject_slug)
    return render_template(
        "learn_subject.html",
        subject=subject,
        best=best,
        current_user=current_user(),
        user=current_user(),
    )


@bp.get("/learn/<subject_slug>/<topic_slug>")
@learning_required
def learn_topic_page(subject_slug, topic_slug):
    topic = learning.get_topic(subject_slug, topic_slug)
    if not topic:
        flash("Такой темы нет.", "error")
        return redirect(url_for("main.learn_page"))
    return render_template(
        "learn_topic.html",
        subject=learning.get_subject(subject_slug),
        topic=topic,
        questions=[learning.public_question(q) for q in topic["questions"]],
        retry_url=url_for("main.learn_retry", subject_slug=subject_slug, topic_slug=topic_slug),
        csrf_token_value=generate_csrf(),
        current_user=current_user(),
        user=current_user(),
    )


def _learning_api_guard():
    """Общие проверки JSON-эндпоинтов раздела: роль и CSRF. Возвращает (user, ошибка)."""
    user = current_user()
    if user.role not in LEARNING_ROLES:
        return None, (jsonify(error="Раздел доступен только ученикам"), 403)
    if current_app.config.get("WTF_CSRF_ENABLED", True):
        try:
            validate_csrf(request.headers.get("X-CSRFToken", ""))
        except CSRFValidationError:
            return None, (jsonify(error="Сессия устарела, обновите страницу"), 400)
    return user, None


@bp.post("/learn/<subject_slug>/<topic_slug>/retry")
@auth_required
def learn_retry(subject_slug, topic_slug):
    """Проверяет вторую попытку — аналогичное задание после ошибки. Ничего не сохраняет."""
    _, error = _learning_api_guard()
    if error:
        return error
    topic = learning.get_topic(subject_slug, topic_slug)
    if not topic:
        return jsonify(error="Тема не найдена"), 404
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify(error="Некорректный формат ответа"), 400
    correct = learning.check_retry(topic, payload.get("id", ""), payload.get("answer"))
    if correct is None:
        return jsonify(error="Задание не найдено"), 404
    return jsonify(correct=correct)


@bp.post("/learn/<subject_slug>/<topic_slug>/check")
@auth_required
def learn_check(subject_slug, topic_slug):
    """Проверяет ответы ученика, сохраняет попытку, возвращает результат и подсказки."""
    user, error = _learning_api_guard()
    if error:
        return error
    topic = learning.get_topic(subject_slug, topic_slug)
    if not topic:
        return jsonify(error="Тема не найдена"), 404
    payload = request.get_json(silent=True)
    answers = payload.get("answers") if isinstance(payload, dict) else None
    if not isinstance(answers, dict):
        return jsonify(error="Некорректный формат ответов"), 400

    score, results = learning.check_answers(topic, answers)
    total = len(topic["questions"])
    attempt = LearningAttempt(
        user_id=user.id, subject=subject_slug, topic=topic_slug, score=score, total=total
    )
    db.session.add(attempt)
    db.session.flush()
    _record_answers(user.id, attempt.id, subject_slug, topic_slug, results)
    db.session.commit()
    return jsonify(score=score, total=total, results=results)


def _record_answers(user_id, attempt_id, subject_slug, topic_slug, results):
    """Сохраняет ответы по заданиям (только данные ответы) для аналитики ошибок."""
    for result in results:
        if result["answered"]:
            db.session.add(
                LearningAnswer(
                    user_id=user_id,
                    attempt_id=attempt_id,
                    subject=subject_slug,
                    topic=topic_slug,
                    question_id=result["id"],
                    correct=result["correct"],
                )
            )


@bp.get("/learn/review")
@learning_required
def learn_review_page():
    """«Работа над ошибками»: неисправленные задания из разных тем (до 10 штук)."""
    user = current_user()
    questions = []
    for key, topic, question in learning_stats.review_items(user.id):
        item = learning.public_question({**question, "id": key})
        item.update(
            subject=topic["subject"],
            topic_title=topic["title"],
            par=topic["par"],
            rule=topic["rule_text"],
            example=topic["example"],
            retry_url=url_for(
                "main.learn_retry", subject_slug=topic["subject"], topic_slug=topic["slug"]
            ),
        )
        questions.append(item)
    return render_template(
        "learn_review.html",
        questions=questions,
        csrf_token_value=generate_csrf(),
        current_user=user,
        user=user,
    )


@bp.post("/learn/review/check")
@auth_required
def learn_review_check():
    """Проверяет ответы работы над ошибками, обновляет учёт неисправленных заданий."""
    user, error = _learning_api_guard()
    if error:
        return error
    payload = request.get_json(silent=True)
    answers = payload.get("answers") if isinstance(payload, dict) else None
    if (
        not isinstance(answers, dict)
        or not answers
        or len(answers) > learning_stats.REVIEW_SIZE * 3
    ):
        return jsonify(error="Некорректный формат ответов"), 400

    results = []
    for key, answer in answers.items():
        found = learning.find_question(key)
        if not found:
            continue
        topic, question = found
        result = learning.check_one(question, answer, result_id=key)
        results.append(result)
        if result["answered"]:
            db.session.add(
                LearningAnswer(
                    user_id=user.id,
                    attempt_id=None,
                    subject=topic["subject"],
                    topic=topic["slug"],
                    question_id=question["id"],
                    correct=result["correct"],
                )
            )
    if not results:
        return jsonify(error="Задания не найдены"), 404
    db.session.commit()
    score = sum(1 for r in results if r["correct"])
    return jsonify(
        score=score,
        total=len(results),
        results=results,
        remaining=learning_stats.unresolved_count(user.id),
    )


@bp.get("/children")
@login_required_page
def children_results_page():
    """Результаты тестов детей для родителя (администратору — всех учеников)."""
    user = current_user()
    if user.role not in {"parent", "admin"}:
        flash("Раздел «Результаты детей» доступен родителям.", "error")
        return redirect(url_for("main.dashboard_page"))

    if user.role == "admin":
        children = User.query.filter_by(role="student").order_by(User.full_name.asc()).all()
    else:
        children = (
            User.query.filter_by(parent_id=user.id, role="student")
            .order_by(User.full_name.asc())
            .all()
        )

    attempts = {}
    if children:
        rows = (
            db.session.query(
                LearningAttempt.user_id,
                LearningAttempt.subject,
                LearningAttempt.topic,
                db.func.max(LearningAttempt.score),
                db.func.max(LearningAttempt.total),
                db.func.count(LearningAttempt.id),
                db.func.max(LearningAttempt.created_at),
            )
            .filter(LearningAttempt.user_id.in_([c.id for c in children]))
            .group_by(LearningAttempt.user_id, LearningAttempt.subject, LearningAttempt.topic)
            .all()
        )
        for child_id, subject, topic, best, total, count, last in rows:
            attempts[(child_id, subject, topic)] = (best, total, count, last)

    report = []
    for child in children:
        subjects = []
        for subject in learning.CATALOG.values():
            topics = []
            for slug, topic in subject["topics"].items():
                best, total, count, last = attempts.get(
                    (child.id, subject["slug"], slug), (None, len(topic["questions"]), 0, None)
                )
                topics.append(
                    {
                        "title": topic["title"],
                        "best": best,
                        "total": total,
                        "count": count,
                        "last": last,
                    }
                )
            subjects.append({"title": subject["title"], "topics": topics})
        report.append(
            {
                "child": child,
                "subjects": subjects,
                "problems": learning_stats.problem_rules(child.id, 3),
            }
        )

    return render_template(
        "children.html", report=report, current_user=user, user=user, active_role=user.role
    )
