"""Английский язык, 5 класс.

Основа: English 5, Student's Book (Л. М. Лапицкая и др., Вышэйшая школа, 2020). Правила
пересказаны своими словами, примеры и задания составлены самостоятельно. Темы по юнитам лежат в
english_unit1.py … english_unit9.py; пять прежних тем (slug не менять: к ним привязаны результаты
учеников) собраны внизу в секции «Повторение».

Номера заданий qN позиционные и хранятся в learning_answer: порядок и число заданий в старых
темах менять нельзя, новые задания добавляют только в конец.
"""

from . import (
    english_unit1,
    english_unit2,
    english_unit3,
    english_unit4,
    english_unit5,
    english_unit6,
    english_unit7,
    english_unit8,
    english_unit9,
)
from .english_helpers import ch, ty

# fmt: off

SUBJECT = {
    "slug": "english",
    "title": "Английский язык",
    "icon": "Eng",
    "description": "По учебнику English 5 (Лапицкая): юниты, грамматика, слова",
    "source": "English 5, Student's Book (Л. М. Лапицкая и др., 2020). Правила пересказаны, задания составлены самостоятельно.",
}

REVIEW_SECTION = "Повторение"

_REVIEW_TOPICS = [
    {
        "section": REVIEW_SECTION, "slug": "verb-to-be",
        "title": "Глагол to be (am / is / are)",
        "rule": (
            "Глагол to be в настоящем времени: I am, he / she / it is, we / you / they are. "
            "Для множественного числа существительных используется are: my parents are. "
            "Вопрос: Are you a pupil? Отрицание: He is not (isn't) a teacher."
        ),
        "questions": [
            ty("She ___ a pupil. (am / is / are)", ["is"],
               "She — один человек, а с he, she, it глагол to be принимает форму is. Am бывает только с I, а are — со многими.",
               ("My sister ___ a doctor. (am / is / are)", ["is"])),
            ty("I ___ eleven years old. (am / is / are)", ["am"],
               "С местоимением I всегда am: I am (I'm). Не «I is» и не «I are».",
               ("I ___ a pupil of class five. (am / is / are)", ["am"])),
            ty("They ___ my friends. (am / is / are)", ["are"],
               "They — «они», то есть много людей, поэтому are. Запомни тройку: we, you, they → are.",
               ("You and Mike ___ good friends. (am / is / are)", ["are"])),
            ch("My parents ___ at home.", ["is", "are", "am"], 1,
               "Parents — это «родители», их двое и больше. Для множественного числа берём are: my parents are.",
               ("The children ___ in the garden.", ["is", "are", "am"], 1)),
            ch("___ you a pupil?", ["Is", "Am", "Are"], 2,
               "В вопросе to be идёт перед подлежащим: Are you…? С you всегда are, даже если ты один.",
               ("___ Mike at home now?", ["Is", "Are", "Am"], 0)),
            ch("Выберите верное отрицание: He ___ a teacher.", ["isn't", "aren't", "amn't"], 0,
               "He — один человек, значит is, а отрицание — is not, сокращённо isn't. Формы amn't в английском не существует.",
               ("Выберите верное отрицание: We ___ late.", ["aren't", "isn't", "amn't"], 0)),
        ],
    },
    {
        "section": REVIEW_SECTION, "slug": "plural-nouns",
        "title": "Множественное число существительных",
        "rule": (
            "Обычно множественное число образуется добавлением -s: book — books. "
            "После -s, -x, -ch, -sh добавляется -es: box — boxes, bus — buses. "
            "Если слово оканчивается на согласную + y, то y меняется на -ies: city — cities. "
            "Исключения нужно запомнить: child — children, man — men, woman — women, foot — feet, tooth — teeth."
        ),
        "questions": [
            ty("Напишите множественное число слова: box", ["boxes"],
               "Слово оканчивается на -x, поэтому добавляем -es: boxes. С одним -s слово не произнести.",
               ("Напишите множественное число слова: watch", ["watches"])),
            ty("Напишите множественное число слова: child", ["children"],
               "Child — «ребёнок» — слово-исключение. Просто -s не добавляем: child → children.",
               ("Напишите множественное число слова: woman", ["women"])),
            ty("Напишите множественное число слова: city", ["cities"],
               "Слово оканчивается на согласную + y, поэтому y меняется на ies: city → cities. Сравни: boy → boys (перед y гласная).",
               ("Напишите множественное число слова: baby", ["babies"])),
            ch("Выберите правильное множественное число слова «foot»:", ["foots", "feet", "feets"], 1,
               "Foot (нога, ступня) — исключение: много ног — feet. Рядом запомни ещё пару: tooth → teeth.",
               ("Выберите правильное множественное число слова «tooth»:", ["tooths", "teeth", "teeths"], 1)),
            ch("Выберите правильное множественное число слова «bus»:", ["buss", "buses", "busies"], 1,
               "Bus оканчивается на -s, поэтому добавляем -es: buses.",
               ("Выберите правильное множественное число слова «dress»:", ["dresss", "dresses", "dressies"], 1)),
            ch("Выберите правильное множественное число слова «man»:", ["mans", "men", "mens"], 1,
               "Man — «мужчина» — исключение: man → men. Рядом запомни: woman → women.",
               ("Выберите правильное множественное число слова «woman»:", ["womans", "women", "womens"], 1)),
        ],
    },
    {
        "section": REVIEW_SECTION, "slug": "present-simple",
        "title": "Present Simple",
        "rule": (
            "Present Simple используется для регулярных действий и фактов. С he, she, it к глаголу "
            "добавляется -s / -es: he works, she goes, it watches. Вопрос и отрицание строятся с do / does: "
            "Does he like pizza? He doesn't like pizza. После does и doesn't глагол стоит в начальной форме "
            "(без -s)."
        ),
        "questions": [
            ty("She ___ (go) to school every day. Напишите правильную форму.", ["goes"],
               "С she глагол получает окончание. После буквы o добавляем -es, а не просто -s: goes.",
               ("He ___ (do) his homework every day. Напишите правильную форму.", ["does"])),
            ty("My brother ___ (watch) TV in the evening. Напишите правильную форму.", ["watches"],
               "Watch оканчивается на -ch, поэтому для he, she, it добавляем -es: watches.",
               ("My mum ___ (teach) English. Напишите правильную форму.", ["teaches"])),
            ch("___ he like pizza?", ["Do", "Does", "Is"], 1,
               "В вопросах Present Simple с he, she, it помощник — does. Is не подходит: после него стоит имя или прилагательное.",
               ("___ she play tennis?", ["Do", "Does", "Is"], 1)),
            ch("He doesn't ___ milk.", ["likes", "like", "liking"], 1,
               "После doesn't глагол стоит в начальной форме: He doesn't like. Окончание -s уже «ушло» в does.",
               ("She doesn't ___ TV in the morning.", ["watches", "watch", "watching"], 1)),
            ch("They ___ football on Sunday.", ["plays", "play", "playing"], 1,
               "С they, we, you, I глагол остаётся без окончания: they play. Окончание -s только для he, she, it.",
               ("My friends ___ computer games.", ["plays", "play", "playing"], 1)),
            ch("Выберите правильное предложение:", ["She read books.", "She reads books.", "She does reads books."], 1,
               "С she в утверждении глагол получает -s: She reads. Слово does нужно только в вопросах и отрицаниях.",
               ("Какое предложение верное?", ["My brother likes cartoons.", "My brother like cartoons.", "My brother does likes cartoons."], 0)),
        ],
    },
    {
        "section": REVIEW_SECTION, "slug": "articles-there-is",
        "title": "Артикли a / an и there is / there are",
        "rule": (
            "Артикль a ставится перед словами, которые начинаются с согласного звука (a book, a university), "
            "an — перед словами, которые начинаются с гласного звука (an apple, an hour). "
            "There is используется с единственным числом (There is a book on the table), "
            "there are — со множественным (There are two cats in the room)."
        ),
        "questions": [
            ch("___ apple", ["a", "an"], 1,
               "Apple начинается с гласного звука [æ], поэтому an apple.",
               ("___ egg", ["a", "an"], 1)),
            ch("___ book", ["a", "an"], 0,
               "Book начинается с согласного звука [b], значит a book.",
               ("___ cat", ["a", "an"], 0)),
            ch("___ umbrella", ["a", "an"], 1,
               "Umbrella начинается с гласного звука [ʌ], поэтому an umbrella.",
               ("___ orange", ["a", "an"], 1)),
            ch("___ university", ["a", "an"], 0,
               "Слово начинается со звука [j] («ю»), хотя буква u. Смотрим на звук, а не на букву: a university.",
               ("___ uniform", ["a", "an"], 0)),
            ch("There ___ a book on the table.", ["is", "are"], 0,
               "Книга одна, поэтому there is. There are — для двух и более предметов.",
               ("There ___ an apple in the bag.", ["is", "are"], 0)),
            ch("There ___ two cats in the room.", ["is", "are"], 1,
               "Cats — две кошки, множественное число, поэтому there are.",
               ("There ___ three pencils on the desk.", ["is", "are"], 1)),
        ],
    },
    {
        "section": REVIEW_SECTION, "slug": "have-got-can",
        "title": "have got и can",
        "rule": (
            "Для выражения принадлежности используется have got / has got: I have got a dog, "
            "she has got a cat. Отрицание: haven't got / hasn't got. "
            "Can обозначает умение и возможность; после can глагол стоит в начальной форме, "
            "без to и без -s: He can swim. Вопрос: Can you swim? — Yes, I can. / No, I can't."
        ),
        "questions": [
            ty("She ___ got a dog. (have / has)", ["has"],
               "С she, he, it используется has got. Have got — только с I, we, you, they.",
               ("My brother ___ got a bike. (have / has)", ["has"])),
            ty("I ___ got a brother. (have / has)", ["have"],
               "С I — have got: I have got (I've got) a brother.",
               ("We ___ got a dog. (have / has)", ["have"])),
            ch("He ___ got a bike.", ["haven't", "hasn't", "doesn't"], 1,
               "С he отрицание — hasn't got. Doesn't здесь не нужен: got уже содержит глагол have.",
               ("She ___ got a cat.", ["haven't", "hasn't", "doesn't"], 1)),
            ch("___ you swim?", ["Can", "Do", "Are"], 0,
               "Вопрос об умении начинаем с can: Can you swim? Do и Are здесь не подходят.",
               ("___ your brother ride a bike?", ["Can", "Do", "Is"], 0)),
            ch("Birds ___ fly.", ["can", "cans", "can to"], 0,
               "Can не меняется по лицам и не принимает to: birds can fly (не cans, не can to).",
               ("Fish ___ swim.", ["can", "cans", "can to"], 0)),
            ch("Выберите правильное предложение:", ["He can swims.", "He can swim.", "He cans swim."], 1,
               "После can глагол в начальной форме, без to и без -s: He can swim. Окончание -s не нужно: can его «забрал».",
               ("Какое предложение верное?", ["She can dance.", "She can dances.", "She cans dance."], 0)),
        ],
    },
]

TOPICS = (
    english_unit1.TOPICS + english_unit2.TOPICS + english_unit3.TOPICS + english_unit4.TOPICS
    + english_unit5.TOPICS + english_unit6.TOPICS + english_unit7.TOPICS + english_unit8.TOPICS
    + english_unit9.TOPICS + _REVIEW_TOPICS
)
