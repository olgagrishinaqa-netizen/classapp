"""Общие помощники для тем по английскому языку (формат как в belarusian.py)."""

import random
import zlib

# fmt: off


def _shuffled(text, options, answer):
    """Детерминированно перемешивает варианты (чтобы верный не всегда стоял первым). Порядок
    зависит только от текста задания, поэтому одинаков при каждом запуске."""
    order = list(range(len(options)))
    # не криптография: нужен лишь повторяемый порядок вариантов, зависящий от текста задания
    random.Random(zlib.crc32(text.encode("utf-8"))).shuffle(order)  # nosec B311
    return [options[i] for i in order], order.index(answer)


def _retry_text(text, retry_text):
    """Аналогичное задание обязано отличаться от основного."""
    return f"Ещё один пример. {retry_text}" if retry_text.strip() == text.strip() else retry_text


def forms(*answers, end=""):
    """Допустимые варианты ответа: с точкой / знаком вопроса и без, обычный апостроф и ’ (так
    печатают телефоны). Первый вариант — основной (его принимает тест на целостность данных)."""
    result = []
    for answer in answers:
        for variant in (answer, answer.replace("'", "’")):
            for tail in ("", end):
                candidate = variant + tail
                if candidate not in result:
                    result.append(candidate)
    return result


def ch(text, options, answer, hint, retry=None):
    """Выбор ответа. retry = (текст, варианты, номер верного)."""
    options, answer = _shuffled(text, options, answer)
    question = {"text": text, "options": options, "answer": answer, "hint": hint}
    if retry:
        retry_text = _retry_text(text, retry[0])
        retry_options, retry_answer = _shuffled(retry_text, retry[1], retry[2])
        question["retry"] = {"text": retry_text, "options": retry_options, "answer": retry_answer}
    return question


def ty(text, answers, hint, retry=None):
    """Ввод ответа. retry = (текст, список допустимых ответов)."""
    question = {"text": text, "answers": answers, "hint": hint}
    if retry:
        question["retry"] = {"text": _retry_text(text, retry[0]), "answers": retry[1]}
    return question
