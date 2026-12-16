"""English 5 (Part 2), Unit 9. Travelling.

Правила пересказаны своими словами, примеры и задания составлены самостоятельно.
В каждой теме — вопрос на повторение прошлых юнитов; последняя тема — итог всего курса.
"""

from .english_helpers import ch, forms, ty

# fmt: off

SECTION = "Unit 9. Travelling"

TOPICS = [
    {
        "section": SECTION, "par": "9.1", "slug": "countries-and-the",
        "title": "Англоговорящие страны и артикль the",
        "rule": (
            "Грамматический секрет: обычные названия стран — как имена, поэтому БЕЗ the: Belarus, Russia, Canada, Australia, "
            "New Zealand, India. Но аббревиатуры (и названия-объединения) получают the: the UK, the USA.\n"
            "Ловушка: New Zealand состоит из двух слов, но the не нужен!\n"
            "Люди: the UK → British, the USA → American, Canada → Canadian, Australia → Australian.\n"
            "Мини-словарь: the UK [ðə juː ˈkeɪ] — Великобритания • the USA [ðə juː es ˈeɪ] — США • Canada [ˈkænədə] • "
            "Australia [ɒˈstreɪliə] • New Zealand [ˌnjuː ˈziːlənd] • India [ˈɪndiə]"
        ),
        "example": (
            "Liz is from the UK. — Лиз из Великобритании.\n"
            "Mike's cousin lives in the USA. — Двоюродный брат Майка живёт в США.\n"
            "Nikita's friend lives in New Zealand."
        ),
        "questions": [
            ch("the UK — это:", ["Великобритания", "США", "Канада"], 0,
               "UK — United Kingdom, то есть Великобритания. Страна с the.",
               ("Big Ben is in the UK. Аббревиатура UK значит:", ["Великобритания", "США", "Индия"], 0)),
            ch("the USA — это:", ["США", "Австралия", "Индия"], 0,
               "USA — United States of America. Это аббревиатура, поэтому с the.",
               ("New York is in the USA. Аббревиатура USA значит:", ["США", "Великобритания", "Канада"], 0)),
            ch("Какой вариант верный?", ["Canada", "the Canada", "a Canada"], 0,
               "Обычная страна — без the: Canada.",
               ("Какой вариант верный?", ["Belarus", "the Belarus", "a Belarus"], 0)),
            ch("Какой вариант верный?", ["the UK", "UK", "a UK"], 0,
               "Аббревиатуру UK произносим с the: the UK.",
               ("Какой вариант верный?", ["the USA", "USA", "a USA"], 0)),
            ch("Mike lives in ___ UK.", ["the", "a", "—"], 0,
               "Mike lives in the UK. Артикль the нужен с аббревиатурой UK.",
               ("Liz's aunt lives in ___ USA.", ["the", "a", "—"], 0)),
            ch("Nikita's friend is from ___.", ["New Zealand", "the New Zealand", "a New Zealand"], 0,
               "Ловушка: в New Zealand два слова, но the не нужен.",
               ("Mike's uncle lives in ___.", ["Australia", "the Australia", "an Australia"], 0)),
            ch("Человек из Великобритании — это:", ["British", "Britain", "the UK"], 0,
               "Британец — British. Britain — это страна, а British — прилагательное.",
               ("Человек из Канады — это:", ["Canadian", "Canada", "the Canada"], 0)),
            ch("Выберите англоговорящую страну:", ["the USA", "Belarus", "Russia"], 0,
               "В США, Великобритании, Канаде, Австралии и Новой Зеландии говорят по-английски.",
               ("Выберите англоговорящую страну:", ["Canada", "Belarus", "Russia"], 0)),
            ty("Допишите артикль: Liz is from ___ UK. (the / a)", ["the"],
               "UK — аббревиатура, нужен the.",
               ("Допишите артикль: Mike's cousin lives in ___ USA. (the / a)", ["the"])),
            ty("Переведите на английский: Индия (одно слово)", ["India"],
               "India [ˈɪndiə] — Индия. Без the.",
               ("Переведите на английский: Канада (одно слово)", ["Canada"])),
            ty("Дневник Rotty и Moldy: «Rotty says: I want to go to the Canada.» Перепишите предложение без ошибки.",
               forms("I want to go to Canada", "Rotty says: I want to go to Canada", end="."),
               "Canada — обычное название страны, поэтому the не нужен.",
               ("Дневник Rotty и Moldy: «Moldy says: My cousin lives in USA.» Перепишите предложение без ошибки.",
                forms("My cousin lives in the USA", "Moldy says: My cousin lives in the USA", end="."))),
            ch("Повторение (Unit 8): ___ Pacific Ocean is the biggest ocean.", ["The", "A", "—"], 0,
               "Название океана всегда с the: the Pacific Ocean.",
               ("Повторение (Unit 8): Koalas live in ___.", ["Australia", "the Australia", "an Australia"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "9.2", "slug": "transport-by-on-foot",
        "title": "Транспорт: by и on foot",
        "rule": (
            "Грамматический секрет: «средство передвижения» — предлог by + транспорт БЕЗ артикля: by plane, by train, by car, "
            "by bus, by ship, by boat, by bike, by underground.\n"
            "Ловушка: пешком — on foot (на ногах), здесь предлог on, а не by!\n"
            "Вопрос: How do you get to school? — I go by bus. / I go on foot.\n"
            "Мини-словарь: a plane [pleɪn] — самолёт • a train [treɪn] — поезд • a ship [ʃɪp] — корабль • a boat [bəʊt] — лодка • "
            "underground [ˈʌndəɡraʊnd] — метро • on foot [fʊt] — пешком"
        ),
        "example": (
            "We travel to London by plane. — В Лондон мы летим на самолёте.\n"
            "Nikita goes to school on foot. — Никита ходит в школу пешком.\n"
            "Liz goes to the park by bike."
        ),
        "questions": [
            ch("by ship — это:", ["на корабле", "на самолёте", "на поезде"], 0,
               "Ship [ʃɪp] — большой корабль. Лодка — boat.",
               ("They crossed the ocean by ship. By ship значит:", ["на корабле", "на лодке", "на поезде"], 0)),
            ch("underground — это:", ["метро", "автобус", "такси"], 0,
               "Underground [ˈʌndəɡraʊnd] — «под землёй», то есть метро.",
               ("Many people go to work by underground. Underground значит:", ["метро", "лодка", "велосипед"], 0)),
            ch("on foot значит:", ["пешком", "на ноге", "на велосипеде"], 0,
               "On foot — идиома «пешком». Переводить по словам нельзя.",
               ("Nikita goes to school on foot. On foot значит:", ["пешком", "на автобусе", "на метро"], 0)),
            ch("Как сказать «на автобусе»?", ["by bus", "on bus", "by a bus"], 0,
               "Транспорт без артикля: by bus.",
               ("Как сказать «на самолёте»?", ["by plane", "on plane", "by a plane"], 0)),
            ch("Как сказать «пешком»?", ["on foot", "by foot", "in foot"], 0,
               "Пешком — on foot. Предлог by здесь не подходит.",
               ("I go to school ___. (пешком)", ["on foot", "by foot", "with foot"], 0)),
            ch("We go to the seaside ___. (на поезде)", ["by train", "on train", "by a train"], 0,
               "После by артикль не нужен: by train, by plane, by bus.",
               ("Dad goes to work ___. (на метро)", ["by underground", "on underground", "by the underground"], 0)),
            ch("Mike goes to school ___. (на велосипеде)", ["by bike", "on bike", "in bike"], 0,
               "Велосипед — тоже транспорт: by bike.",
               ("Liz goes to the park ___. (на велосипеде)", ["by bike", "on bike", "in bike"], 0)),
            ch("Выберите верное предложение:", ["I go to school by bus.", "I go to school by the bus.", "I go to school by a bus."], 0,
               "После by артикль не нужен: by bus.",
               ("Выберите верное предложение:", ["We went to Paris by plane.", "We went to Paris by the plane.", "We went to Paris by a plane."], 0)),
            ch("How do you get to school? — I go ___.", ["on foot", "by foot", "on feet"], 0,
               "Пешком — это идиома on foot, а by foot так не говорят.",
               ("How does Nikita get to the lake? — He goes ___. (пешком)", ["on foot", "by foot", "by feet"], 0)),
            ty("Допишите предлог (by / on): I go to school ___ bus.", ["by"],
               "Транспорт всегда с предлогом by: by bus, by train. А пешком — on foot.",
               ("Допишите предлог (by / on): We went to the park ___ foot.", ["on"])),
            ty("Дневник Rotty и Moldy: «I go to school by foot.» Перепишите предложение без ошибки.",
               forms("I go to school on foot", end="."),
               "Пешком — on foot. Монстры придумали by foot.",
               ("Дневник Rotty и Moldy: «We travelled to Minsk on bus.» Перепишите предложение без ошибки.",
                forms("We travelled to Minsk by bus", end="."))),
            ch("Повторение (Unit 8): The Nile is ___ river in Africa. (long)", ["the longest", "the most long", "longer"], 0,
               "Long — короткое слово: the longest.",
               ("Повторение (Unit 8): Everest is ___ mountain in the world. (high)", ["the highest", "the most high", "higher"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "9.3", "slug": "future-simple-will",
        "title": "Будущее время: will и won't",
        "rule": (
            "Грамматический секрет: Future Simple — «письмо в будущее». Берём will и добавляем глагол в начальной форме: "
            "I will see (I'll see), he will travel (he'll travel). Для всех лиц одинаково — никакого -s!\n"
            "Отрицание: will not = won't: You won't be bored.\n"
            "Слова-маркеры: tomorrow, next week / month / summer, in 2030, soon.\n"
            "Мини-словарь: tomorrow [təˈmɒrəʊ] — завтра • next week — на следующей неделе • in 2030 — в 2030 году • "
            "soon [suːn] — скоро • travel [ˈtræv(ə)l] — путешествовать"
        ),
        "example": (
            "I'll see a shark. — Я увижу акулу.\n"
            "We'll travel by plane next summer. — Следующим летом мы полетим на самолёте.\n"
            "You won't be bored. — Тебе не будет скучно."
        ),
        "questions": [
            ch("tomorrow значит:", ["завтра", "вчера", "сегодня"], 0,
               "Tomorrow [təˈmɒrəʊ] — завтра. Вчера — yesterday.",
               ("Tomorrow we'll go to the zoo. Слово tomorrow значит:", ["завтра", "вчера", "всегда"], 0)),
            ch("next summer значит:", ["следующим летом", "прошлым летом", "каждое лето"], 0,
               "Next — «следующий». Прошлый — last.",
               ("next week значит:", ["на следующей неделе", "на прошлой неделе", "каждую неделю"], 0)),
            ch("Какое слово — сигнал будущего?", ["tomorrow", "yesterday", "last year"], 0,
               "Tomorrow смотрит вперёд. Yesterday и last year — назад.",
               ("Какие слова — сигнал будущего?", ["next month", "two days ago", "yesterday"], 0)),
            ch("I ___ see a shark next week.", ["will", "am", "did"], 0,
               "Next week — будущее: I will see (I'll see).",
               ("We ___ travel by plane next summer.", ["will", "did", "are"], 0)),
            ch("She will ___ to Canada.", ["go", "goes", "went"], 0,
               "После will — начальная форма: will go. Не goes и не went.",
               ("They will ___ to the seaside.", ["go", "goes", "went"], 0)),
            ch("Выберите верное предложение:", ["He will travel by train.", "He will travels by train.", "He wills travel by train."], 0,
               "Will не меняется, и после него без -s: He will travel.",
               ("Выберите верное предложение:", ["We will visit London.", "We will visited London.", "We wills visit London."], 0)),
            ch("Сокращённая форма I will:", ["I'll", "I'd", "I'm"], 0,
               "I will сокращаем до I'll.",
               ("Сокращённая форма will not:", ["won't", "willn't", "will't"], 0)),
            ch("You ___ be bored. (отрицание, будущее)", ["won't", "don't", "aren't"], 0,
               "Отрицание Future Simple: will not = won't.",
               ("We ___ be late. (отрицание, будущее)", ["won't", "didn't", "aren't"], 0)),
            ch("Какое время? «We'll see a shark.»", ["Future Simple", "Past Simple", "Present Simple"], 0,
               "Здесь 'll — это will, значит Future Simple.",
               ("Какое время? «We saw a shark.»", ["Past Simple", "Future Simple", "Present Simple"], 0)),
            ty("Допишите (will / won't): Tomorrow I ___ visit my granny.", ["will"],
               "Утверждение про будущее — will: I will visit.",
               ("Допишите (will / won't): It's cold. I ___ swim in the sea.", forms("won't", "will not"))),
            ty("Дневник Rotty и Moldy: «Tomorrow I will to go to the zoo.» Перепишите предложение без ошибки.",
               forms("Tomorrow I will go to the zoo", end="."),
               "После will предлог to не нужен: will go.",
               ("Дневник Rotty и Moldy: «Next week we will went to the sea.» Перепишите предложение без ошибки.",
                forms("Next week we will go to the sea", end="."))),
            ch("Повторение (Unit 2): Yesterday we ___ a shark. (see)", ["saw", "seed", "will see"], 0,
               "Yesterday — прошедшее время, see → saw.",
               ("Повторение (Unit 2): Last summer we ___ to the mountains. (go)", ["went", "goed", "will go"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "9.4", "slug": "future-simple-questions",
        "title": "Вопросы в Future Simple и Барон Мюнхгаузен",
        "rule": (
            "Грамматический секрет: в вопросе will «выбегает» вперёд: You will travel → Will you travel? "
            "Краткие ответы: Yes, I will. / No, I won't.\n"
            "Специальные вопросы: слово + will + кто + глагол: Where will you go? When will they come? How will he travel? "
            "What will she see? Глагол — начальная форма, без -s.\n"
            "Барон Мюнхгаузен — герой книги о невероятных приключениях: он летал на пушечном ядре, а на голове у оленя выросло вишнёвое дерево.\n"
            "Мини-словарь: a cannonball [ˈkænənbɔːl] — пушечное ядро • a deer [dɪə] — олень • a cherry tree [ˈtʃeri] — вишня"
        ),
        "example": (
            "Will you travel by plane? — Yes, I will.\n"
            "Where will Elfin go tomorrow? — He'll go to the Elf Kingdom.\n"
            "Will the Baron fly on a cannonball? — No, he won't."
        ),
        "questions": [
            ch("a cannonball — это:", ["пушечное ядро", "ракета", "мяч"], 0,
               "Cannonball — «шар из пушки». Барон Мюнхгаузен летал на таком ядре.",
               ("Baron Munchausen flew on a cannonball. Слово cannonball значит:", ["пушечное ядро", "воздушный шар", "самолёт"], 0)),
            ch("a deer — это:", ["олень", "медведь", "лошадь"], 0,
               "Deer [dɪə] — олень. Множественное число то же: one deer, two deer.",
               ("A deer lives in the forest. Слово deer значит:", ["олень", "лиса", "бобёр"], 0)),
            ch("Will you travel by plane? Краткий ответ «да»:", ["Yes, I will.", "Yes, I do.", "Yes, I travel."], 0,
               "На вопрос с will отвечаем тоже с will: Yes, I will.",
               ("Will Liz come tomorrow? Краткий ответ «да»:", ["Yes, she will.", "Yes, she does.", "Yes, she comes."], 0)),
            ch("Will they go to the sea? Краткий ответ «нет»:", ["No, they won't.", "No, they don't.", "No, they willn't."], 0,
               "Отрицательный краткий ответ — won't.",
               ("Will Mike go to the zoo? Краткий ответ «нет»:", ["No, he won't.", "No, he doesn't.", "No, he willn't."], 0)),
            ch("___ you travel by plane next summer?", ["Will", "Do", "Did"], 0,
               "Про будущее — вопрос с Will.",
               ("___ Elfin find the last pearl?", ["Will", "Does", "Did"], 0)),
            ch("Will he ___ to Canada?", ["go", "goes", "went"], 0,
               "После will — начальная форма: go.",
               ("Will they ___ a shark?", ["see", "sees", "saw"], 0)),
            ch("Выберите верный вопрос:", ["Where will you go?", "Where you will go?", "Where will you to go?"], 0,
               "Порядок: слово → will → кто → глагол. Предлог to не нужен.",
               ("Выберите верный вопрос:", ["When will they come?", "When they will come?", "When will they comes?"], 0)),
            ch("Выберите верный вопрос:", ["How will he travel?", "How does he will travel?", "How he travel will?"], 0,
               "Does и will вместе не ставим: How will he travel?",
               ("Выберите верный вопрос:", ["What will Liz see?", "What does Liz will see?", "What Liz will see?"], 0)),
            ty("Составьте вопрос из слов: you / will / go / where", forms("Where will you go", end="?"),
               "Слово → will → кто → глагол: Where will you go?",
               ("Составьте вопрос из слов: will / what / Mike / see", forms("What will Mike see", end="?"))),
            ty("Составьте вопрос из слов: travel / Will / you / by ship", forms("Will you travel by ship", end="?"),
               "Will выбегает вперёд: Will you travel by ship?",
               ("Составьте вопрос из слов: visit / Will / they / London", forms("Will they visit London", end="?"))),
            ty("Дневник Rotty и Moldy: «Rotty asks: Will you to fly on a cannonball?» Перепишите вопрос без ошибки.",
               forms("Will you fly on a cannonball", "Rotty asks: Will you fly on a cannonball", end="?"),
               "После will предлог to не нужен: Will you fly?",
               ("Дневник Rotty и Moldy: «Moldy asks: Where you will go tomorrow?» Перепишите вопрос без ошибки.",
                forms("Where will you go tomorrow", "Moldy asks: Where will you go tomorrow", end="?"))),
            ch("Повторение (Unit 4): Christmas is ___ 25th December.", ["on", "in", "at"], 0,
               "Конкретная дата (день) — это on: on 25th December.",
               ("Повторение (Unit 2): ___ Elfin find the sixth pearl yesterday?", ["Did", "Will", "Does"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "9.5", "slug": "last-pearl-finale",
        "title": "Последняя жемчужина: финал курса",
        "rule": (
            "Грамматический секрет-финал: Elfin нашёл седьмую, последнюю жемчужину (the last pearl) и скоро вернётся в Королевство эльфов. "
            "А ты прошёл весь курс English 5! Теперь все три времени вместе:\n"
            "• Present Simple — привычки (every day): Elfin plays with Mike every day.\n"
            "• Past Simple — прошлое (yesterday, last year): Yesterday Elfin found the last pearl. Did he find it? — Yes, he did.\n"
            "• Future Simple — будущее (tomorrow, next week): Tomorrow he will go home. Will he go? — Yes, he will.\n"
            "Глагол to be: am / is / are → was / were → will be.\n"
            "Мини-словарь: the last pearl [lɑːst pɜːl] — последняя жемчужина • at last [ət lɑːst] — наконец • "
            "a kingdom [ˈkɪŋdəm] — королевство • hooray [huːˈreɪ] — ура!"
        ),
        "example": (
            "Yesterday Elfin found the last pearl. — Вчера Elfin нашёл последнюю жемчужину.\n"
            "Tomorrow he will go back to the Elf Kingdom. — Завтра он вернётся в Королевство эльфов.\n"
            "Every day Mike and Liz play with Elfin. — Каждый день Майк и Лиз играют с Elfin."
        ),
        "questions": [
            ch("Every day Mike ___ to school.", ["goes", "went", "will go"], 0,
               "Every day — привычка, Present Simple. С Mike добавляем -es: goes.",
               ("Every Sunday Liz ___ to the park.", ["goes", "went", "will go"], 0)),
            ch("Yesterday Elfin ___ the last pearl.", ["found", "finds", "will find"], 0,
               "Yesterday — прошлое, find → found.",
               ("Last week Mike ___ a pearl in the garden.", ["found", "finds", "will find"], 0)),
            ch("Tomorrow the monsters ___ in the Elf Kingdom.", ["will be", "were", "are"], 0,
               "Tomorrow — будущее: will be.",
               ("Next year Elfin ___ twelve.", ["will be", "was", "is"], 0)),
            ch("___ Elfin find the last pearl yesterday?", ["Did", "Will", "Does"], 0,
               "Yesterday — прошлое, значит Did.",
               ("___ Elfin go home tomorrow?", ["Will", "Did", "Does"], 0)),
            ch("Elfin ___ the Tree Monsters. They ran away. (see)", ["saw", "sees", "will see"], 0,
               "Ran away — прошлое, значит see → saw.",
               ("Rotty ___ a pearl in the museum last Friday. (take)", ["took", "takes", "will take"], 0)),
            ch("Rotty and Moldy ___ happy yesterday.", ["weren't", "aren't", "won't be"], 0,
               "Yesterday — прошлое, were not = weren't.",
               ("The monsters ___ happy tomorrow.", ["won't be", "weren't", "aren't"], 0)),
            ch("Какое время? «Elfin goes to the museum every Monday.»", ["Present Simple", "Past Simple", "Future Simple"], 0,
               "Every Monday — привычка, Present Simple.",
               ("Какое время? «Elfin will go to the museum on Monday.»", ["Future Simple", "Past Simple", "Present Simple"], 0)),
            ch("Какое время? «Elfin didn't take the pearl.»", ["Past Simple", "Future Simple", "Present Simple"], 0,
               "Didn't — признак Past Simple.",
               ("Какое время? «Elfin won't take the pearl.»", ["Future Simple", "Past Simple", "Present Simple"], 0)),
            ch("Выберите верное предложение:", ["Elfin will not forget his friends.", "Elfin will not forgets his friends.", "Elfin does not will forget his friends."], 0,
               "Will not + начальная форма: will not forget.",
               ("Выберите верное предложение:", ["Liz will visit Elfin.", "Liz will visits Elfin.", "Liz does will visit Elfin."], 0)),
            ty("Допишите (go / went / will go): Last summer Elfin ___ to Belarus.", ["went"],
               "Last summer — прошлое: go → went.",
               ("Допишите (go / went / will go): Next summer Elfin ___ to Belarus.", ["will go"])),
            ty("Дневник Rotty и Moldy: «Rotty says: Yesterday we will find the pearl.» Перепишите предложение без ошибки.",
               forms("Yesterday we found the pearl", "Rotty says: Yesterday we found the pearl", end="."),
               "Yesterday — прошлое, а will — для будущего. Нужно found.",
               ("Дневник Rotty и Moldy: «Moldy says: Tomorrow Elfin found the pearl.» Перепишите предложение без ошибки.",
                forms("Tomorrow Elfin will find the pearl", "Moldy says: Tomorrow Elfin will find the pearl", end="."))),
            ch("Повторение (Unit 1): Last July Elfin and Mike ___ in the mountains.", ["were", "was", "will be"], 0,
               "Elfin and Mike — они, прошлое время: were.",
               ("Повторение (Unit 1): Elfin ___ at the lake yesterday.", ["was", "were", "will be"], 0)),
        ],
    },
]
