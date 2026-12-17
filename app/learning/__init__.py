"""Раздел ученика: тесты по учебным предметам с подсказками из правил.

Содержание заданий лежит в модулях предметов (russian.py, belarusian.py, math.py,
english.py). Здесь — загрузка каталога и проверка ответов. Правильные ответы и
подсказки в браузер не отдаются: клиент видит их только после проверки на сервере,
и подсказка показывается лишь для неверно решённых заданий.

Структура каталога: предмет -> раздел (глава учебника) -> тема (параграф). У темы есть
правило с примером; у задания — пояснение «почему так» (hint) и необязательное
аналогичное задание `retry` для второй попытки после ошибки.
"""

import re

from . import belarusian, english, math, russian

_MODULES = (russian, belarusian, math, english)
DEFAULT_SECTION = "Темы"


_GLOSSARY_MARK = re.compile(r"Мини-словарь[^:\n]*:")


def split_rule(rule):
    """Делит карточку правила на текст, заголовок мини-словаря и его строки.

    Слова словаря после маркера «Мини-словарь:» (разделители « • » или переносы строк) выводятся
    отдельным блоком «одно слово — одна строка». Правило без словаря возвращается как есть."""
    text = rule.replace(" • ", "\n• ")
    mark = _GLOSSARY_MARK.search(text)
    if not mark:
        return rule.strip(), "", []
    entries = [line.strip().lstrip("•").strip() for line in text[mark.end() :].split("\n")]
    return text[: mark.start()].strip(), mark.group(0).rstrip(":"), [e for e in entries if e]


def _build_catalog():
    catalog = {}
    for module in _MODULES:
        subject = dict(module.SUBJECT)
        topics = {}
        sections = []
        for topic_data in module.TOPICS:
            topic = {k: v for k, v in topic_data.items() if k != "questions"}
            topic["subject"] = subject["slug"]
            topic.setdefault("section", DEFAULT_SECTION)
            topic.setdefault("par", "")
            topic.setdefault("example", "")
            topic["rule_text"], topic["glossary_title"], topic["glossary"] = split_rule(
                topic["rule"]
            )
            topic["questions"] = [
                {**question, "id": f"q{number}"}
                for number, question in enumerate(topic_data["questions"], start=1)
            ]
            for question in topic["questions"]:
                if "retry" in question:
                    question["retry"] = {**question["retry"], "id": f"{question['id']}r"}
            topics[topic["slug"]] = topic
            if not sections or sections[-1]["title"] != topic["section"]:
                sections.append({"title": topic["section"], "topics": []})
            sections[-1]["topics"].append(topic)
        subject["topics"] = topics
        subject["sections"] = sections
        catalog[subject["slug"]] = subject
    return catalog


CATALOG = _build_catalog()


def get_subject(slug):
    return CATALOG.get(slug)


def get_topic(subject_slug, topic_slug):
    subject = CATALOG.get(subject_slug)
    return subject["topics"].get(topic_slug) if subject else None


def public_question(question):
    """Вопрос без ответа и подсказки — то, что можно отдать в браузер."""
    kind = "choice" if "options" in question else "input"
    data = {"id": question["id"], "text": question["text"], "kind": kind}
    if kind == "choice":
        data["options"] = list(question["options"])
    return data


def normalize_answer(value):
    """Приводит ответ к виду для сравнения: регистр, ё/е, лишние пробелы."""
    text = str(value or "").strip().lower().replace("ё", "е")
    return " ".join(text.split())


def _is_correct(question, answer):
    if answer is None or answer == "":
        return False
    if "options" in question:
        try:
            index = int(answer)
        except (TypeError, ValueError):
            return False
        return index == question["answer"]
    normalized = normalize_answer(answer).replace(" / ", "/").replace(" /", "/").replace("/ ", "/")
    return normalized in {normalize_answer(a) for a in question["answers"]}


def check_retry(topic, question_id, answer):
    """Проверяет ответ на аналогичное задание (вторая попытка). Возвращает True/False,
    либо None, если такого задания нет. Результат нигде не сохраняется."""
    base_id = str(question_id).removesuffix("r")
    for question in topic["questions"]:
        if question["id"] == base_id and "retry" in question:
            return _is_correct(question["retry"], answer)
    return None


def check_one(question, answer, result_id=None):
    """Проверяет ответ на одно задание. Возвращает словарь результата: id, correct, answered
    и (для неверного ответа) hint и public-версию аналогичного задания retry."""
    answered = answer is not None and str(answer).strip() != ""
    correct = _is_correct(question, answer)
    result = {"id": result_id or question["id"], "correct": correct, "answered": answered}
    if answered and not correct:
        result["hint"] = question["hint"]
        if "retry" in question:
            result["retry"] = public_question(question["retry"])
    return result


def check_answers(topic, answers):
    """Проверяет ответы ученика. answers — словарь {id вопроса: ответ}.

    Возвращает (score, results): для каждого вопроса — correct, answered и
    hint (только для неверных ответов на заданные вопросы)."""
    answers = answers if isinstance(answers, dict) else {}
    results = [check_one(q, answers.get(q["id"])) for q in topic["questions"]]
    return sum(r["correct"] for r in results), results


REVIEW_KEY_SEPARATOR = "/"


def review_key(subject_slug, topic_slug, question_id):
    return REVIEW_KEY_SEPARATOR.join((subject_slug, topic_slug, question_id))


def find_question(key):
    """По ключу «предмет/тема/qN» возвращает (тема, задание) или None, если такого нет."""
    parts = str(key).split(REVIEW_KEY_SEPARATOR)
    if len(parts) != 3:
        return None
    topic = get_topic(parts[0], parts[1])
    if not topic:
        return None
    for question in topic["questions"]:
        if question["id"] == parts[2]:
            return topic, question
    return None
