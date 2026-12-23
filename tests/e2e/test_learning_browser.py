"""Раздел «Учёба» в браузере: карточка подсказки с правилом и вторая попытка."""

import pytest
from playwright.sync_api import expect

from app.models import User

pytestmark = pytest.mark.e2e

PASSWORD = "secret123"


@pytest.fixture()
def student_page(page, login, seed):
    def create(db):
        user = User(full_name="Анна Ученикова", phone="375297770030", role="student")
        user.set_password(PASSWORD)
        db.session.add(user)

    seed(create)
    login("297770030", PASSWORD)
    page.wait_for_url("**/dashboard")
    return page


class TestHintCard:
    def test_student_sees_sections_and_paragraphs(self, student_page):
        student_page.goto("/learn/belarusian")
        expect(student_page.get_by_role("heading", name="Сінтаксіс і пунктуацыя")).to_be_visible()
        expect(student_page.get_by_text("§ 28", exact=True)).to_be_visible()

    def test_wrong_answer_shows_rule_example_why_and_retry(self, student_page):
        student_page.goto("/learn/belarusian/word-combination")
        box = student_page.locator("[data-question=q1]")
        box.get_by_label("лісце падае", exact=True).check()  # неверно: это грамматическая основа
        student_page.locator("#quiz-submit").click()

        feedback = box.locator(".quiz-feedback")
        expect(feedback).to_contain_text("Вот правило:")
        expect(feedback).to_contain_text("Пример.")
        expect(feedback).to_contain_text("Почему так:")
        expect(feedback).to_contain_text("Попробуй похожее задание:")
        # неотвеченные задания не получают подсказку
        expect(student_page.locator("[data-question=q2] .quiz-feedback")).to_contain_text(
            "Выбери или впиши ответ."
        )

    def test_retry_accepts_right_and_rejects_wrong_answer(self, student_page):
        student_page.goto("/learn/belarusian/word-combination")
        box = student_page.locator("[data-question=q1]")
        box.get_by_label("лісце падае", exact=True).check()
        student_page.locator("#quiz-submit").click()
        feedback = box.locator(".quiz-feedback")
        expect(feedback).to_contain_text("Попробуй похожее задание:")

        feedback.get_by_label("восень", exact=True).check()  # неверно
        feedback.get_by_role("button", name="Проверить").click()
        expect(feedback).to_contain_text("Пока неверно")

        feedback.get_by_label("залатая восень", exact=True).check()  # верно
        feedback.get_by_role("button", name="Проверить").click()
        expect(feedback).to_contain_text("Верно! Теперь вернись к заданию выше")

    def test_all_correct_shows_success(self, student_page):
        student_page.goto("/learn/belarusian/word-combination")
        right = {
            "q1": "жоўтае лісце",
            "q2": "паехаць",
            "q3": "галоўнае слова",
            "q4": "прыметнікам",
            "q5": "не, гэта дзейнік і выказнік (граматычная аснова)",
        }
        for qid, label in right.items():
            student_page.locator(f"[data-question={qid}]").get_by_label(label, exact=True).check()
        student_page.locator("#quiz-submit").click()
        expect(student_page.locator("#quiz-summary")).to_contain_text("Отлично!")


class TestMistakesReview:
    def test_mistake_becomes_problem_rule_and_is_fixed_in_review(self, student_page):
        # 1. ошибаемся в первом задании темы
        student_page.goto("/learn/belarusian/word-combination")
        box = student_page.locator("[data-question=q1]")
        box.get_by_label("лісце падае", exact=True).check()
        student_page.locator("#quiz-submit").click()
        expect(box.locator(".quiz-feedback")).to_contain_text("Вот правило:")

        # 2. на главной раздела появилось проблемное правило и кнопка
        student_page.goto("/learn")
        expect(student_page.get_by_role("heading", name="Проблемные правила")).to_be_visible()
        expect(student_page.get_by_text("не исправлено: 1")).to_be_visible()
        student_page.get_by_role("link", name="Работа над ошибками (1)").click()
        student_page.wait_for_url("**/learn/review")

        # 3. неверный ответ — снова карточка подсказки, остаётся неисправленным
        review_box = student_page.locator("[data-question='belarusian/word-combination/q1']")
        expect(review_box).to_contain_text("§ 15–16")
        review_box.get_by_label("лісце падае", exact=True).check()
        student_page.locator("#quiz-submit").click()
        expect(review_box.locator(".quiz-feedback")).to_contain_text("Попробуй похожее задание:")
        expect(student_page.locator("#quiz-summary")).to_contain_text(
            "Осталось неисправленных заданий: 1"
        )

        # 4. верный ответ — ошибок не осталось
        review_box.get_by_label("жоўтае лісце", exact=True).check()
        student_page.locator("#quiz-submit").click()
        expect(student_page.locator("#quiz-summary")).to_contain_text(
            "Неисправленных ошибок не осталось"
        )

        # 5. после обновления страницы список пуст
        student_page.goto("/learn/review")
        expect(student_page.get_by_text("Неисправленных ошибок нет")).to_be_visible()
        student_page.goto("/learn")
        expect(student_page.get_by_text("Работа над ошибками (", exact=False)).to_have_count(0)


def _english_slugs():
    from app import learning

    return list(learning.CATALOG["english"]["topics"])


def _answer_correctly(page, topic):
    """Отвечает на все задания темы верно: выбор — по тексту варианта, ввод — первым допустимым ответом."""
    for q in topic["questions"]:
        box = page.locator(f"[data-question={q['id']}]")
        if "options" in q:
            box.get_by_label(q["options"][q["answer"]], exact=True).check()
        else:
            box.locator("input[type=text]").fill(q["answers"][0])


class TestEnglishCourseInBrowser:
    """Курс английского (Unit 1–9 + «Повторение»): карточки, перемешанные варианты, прохождение."""

    def test_subject_page_lists_nine_units_and_review_last(self, student_page):
        student_page.goto("/learn/english")
        headings = student_page.locator("section h2").all_inner_texts()
        assert len(headings) == 10
        assert headings[0].startswith("Unit 1.") and headings[8].startswith("Unit 9.")
        assert headings[-1].lower() == "повторение"
        expect(student_page.get_by_text("9.5", exact=True)).to_be_visible()

    @pytest.mark.parametrize("slug", _english_slugs())
    def test_topic_renders_card_and_can_be_completed(self, student_page, slug):
        from app import learning

        errors = []
        student_page.on("pageerror", lambda exc: errors.append(str(exc)))
        topic = learning.get_topic("english", slug)

        student_page.goto(f"/learn/english/{slug}")
        expect(student_page.locator("fieldset.quiz-question")).to_have_count(
            len(topic["questions"])
        )

        # карточка правила: абзацы и списки сохраняются (pre-line), текст не обрезан
        student_page.locator("details summary").first.click()
        rule = student_page.locator("details p").first
        expect(rule).to_be_visible()
        assert rule.evaluate("e => getComputedStyle(e).whiteSpace") == "pre-line"
        if "\n" in topic["rule_text"]:
            # переносы строк сохраняются в отображаемом тексте (при white-space: normal они схлопнулись бы)
            assert "\n" in rule.inner_text()

        # мини-словарь — отдельный список «одно слово — одна строка», а не абзац
        assert student_page.locator("details li").count() == len(topic["glossary"])

        # верные ответы на всё — «Отлично!»
        _answer_correctly(student_page, topic)
        student_page.locator("#quiz-submit").click()
        expect(student_page.locator("#quiz-summary")).to_contain_text("Отлично!")
        assert errors == []

    def test_wrong_answer_shows_long_card_with_paragraphs_and_retry(self, student_page):
        from app import learning

        topic = learning.get_topic("english", "past-simple-did")
        q = topic["questions"][3]  # Did Mike ___ the dinosaur museum?
        wrong = next(o for i, o in enumerate(q["options"]) if i != q["answer"])

        student_page.goto("/learn/english/past-simple-did")
        box = student_page.locator(f"[data-question={q['id']}]")
        box.get_by_label(wrong, exact=True).check()
        student_page.locator("#quiz-submit").click()

        feedback = box.locator(".quiz-feedback")
        expect(feedback).to_contain_text("Вот правило:")
        expect(feedback).to_contain_text("Did — как магнит")
        expect(feedback).not_to_contain_text(
            "Мини-словарь"
        )  # в подсказке только правило, без словаря
        expect(feedback).to_contain_text("Почему так:")
        expect(feedback).to_contain_text("Попробуй похожее задание:")
        paragraphs = feedback.locator("p[style*=pre-line]")
        assert paragraphs.count() == 2  # правило и пример
        assert paragraphs.first.evaluate("e => getComputedStyle(e).whiteSpace") == "pre-line"

        # вторая попытка: другое задание на то же правило, неверно → верно
        retry = q["retry"]
        right = retry["options"][retry["answer"]]
        wrong_retry = next(o for i, o in enumerate(retry["options"]) if i != retry["answer"])
        feedback.get_by_label(wrong_retry, exact=True).check()
        feedback.get_by_role("button", name="Проверить").click()
        expect(feedback).to_contain_text("Пока неверно")
        feedback.get_by_label(right, exact=True).check()
        feedback.get_by_role("button", name="Проверить").click()
        expect(feedback).to_contain_text("Верно! Теперь вернись к заданию выше")

    def test_typed_wrong_answer_gets_hint_and_typed_retry(self, student_page):
        from app import learning

        topic = learning.get_topic("english", "past-simple-did")
        q = next(x for x in topic["questions"] if x["text"].startswith("Дневник"))
        student_page.goto("/learn/english/past-simple-did")
        box = student_page.locator(f"[data-question={q['id']}]")
        box.locator("input[type=text]").fill("Yesterday we didn't found the pearl.")
        student_page.locator("#quiz-submit").click()
        feedback = box.locator(".quiz-feedback")
        expect(feedback).to_contain_text("Почему так:")
        field = feedback.locator("input[type=text]")
        field.fill("Moldy didn’t eat the cake.")  # типографский апостроф с телефона
        feedback.get_by_role("button", name="Проверить").click()
        expect(feedback).to_contain_text("Верно! Теперь вернись к заданию выше")


class TestAnswerDraft:
    """Черновик ответов: не теряется при перезагрузке и закрытии вкладки."""

    def test_answers_survive_reload(self, student_page):
        student_page.goto("/learn/english/verb-to-be")
        student_page.locator("[data-question=q1] input[type=text]").fill("is")
        student_page.locator("[data-question=q2] input[type=text]").fill("am")
        student_page.locator("[data-question=q4]").locator("input[type=radio]").nth(1).check()

        student_page.reload()

        expect(student_page.locator("[data-question=q1] input[type=text]")).to_have_value("is")
        expect(student_page.locator("[data-question=q2] input[type=text]")).to_have_value("am")
        expect(student_page.locator("[data-question=q3] input[type=text]")).to_have_value("")
        expect(student_page.locator("[data-question=q4] input[type=radio]").nth(1)).to_be_checked()
        expect(student_page.locator("#quiz-summary")).to_contain_text("вернули твои ответы (3)")

    def test_draft_is_per_topic(self, student_page):
        student_page.goto("/learn/english/verb-to-be")
        student_page.locator("[data-question=q1] input[type=text]").fill("is")
        student_page.goto("/learn/english/plural-nouns")
        expect(student_page.locator("#quiz-summary")).to_be_hidden()
        expect(student_page.locator("[data-question=q1] input[type=text]")).to_have_value("")

    def test_draft_kept_after_mistakes_and_cleared_after_perfect_run(self, student_page):
        from app import learning

        topic = learning.get_topic("english", "verb-to-be")
        student_page.goto("/learn/english/verb-to-be")
        student_page.locator("[data-question=q1] input[type=text]").fill("are")  # неверно
        student_page.locator("#quiz-submit").click()
        expect(student_page.locator("#quiz-summary")).to_contain_text("Результат:")
        student_page.reload()
        expect(student_page.locator("[data-question=q1] input[type=text]")).to_have_value("are")

        _answer_correctly(student_page, topic)
        student_page.locator("#quiz-submit").click()
        expect(student_page.locator("#quiz-summary")).to_contain_text("Отлично!")
        student_page.reload()
        expect(student_page.locator("[data-question=q1] input[type=text]")).to_have_value("")
        expect(student_page.locator("#quiz-summary")).to_be_hidden()

    def test_logout_clears_drafts(self, student_page):
        student_page.goto("/learn/english/verb-to-be")
        student_page.locator("[data-question=q1] input[type=text]").fill("is")
        student_page.goto("/profile")
        student_page.get_by_role("button", name="Выйти из аккаунта").click()
        student_page.wait_for_url("**/login")
        keys = student_page.evaluate(
            "Object.keys(localStorage).filter(k => k.startsWith('learn-draft:'))"
        )
        assert keys == []
