"""English 5, Unit 1. School holidays: places to go.

Правила пересказаны своими словами, примеры и задания составлены самостоятельно.
Герои — Elfin, Mike, Liz, Nikita и лесные монстры Rotty и Moldy (они вечно всё путают).
"""

from .english_helpers import ch, forms, ty

# fmt: off

SECTION = "Unit 1. School holidays: places to go"

TOPICS = [
    {
        "section": SECTION, "par": "1.1", "slug": "holiday-places",
        "title": "Where were you? Места отдыха",
        "rule": (
            "Учим места отдыха готовыми блоками — так слова запоминаются легче, чем по одному:\n"
            "• at the seaside [ˈsiːsaɪd] — на море, у моря\n"
            "• in the country [ˈkʌntri] — за городом, в деревне\n"
            "• at summer camp [kæmp] — в летнем лагере\n"
            "• in the mountains [ˈmaʊntɪnz] — в горах\n"
            "• in town [taʊn] — в городе\n"
            "• at home — дома\n"
            "• abroad [əˈbrɔːd] — за границей\n"
            "Грамматический секрет: at — это «точка» (at home, at camp), in — «внутри» (in town, in the mountains). "
            "А слово abroad живёт без предлога: He is abroad, а не in abroad."
        ),
        "example": (
            "Liz was at the seaside in July. — Лиз была на море в июле.\n"
            "Nikita was at summer camp in June. — Никита был в летнем лагере в июне.\n"
            "Elfin was in the country with Mike. — Elfin был за городом вместе с Майком."
        ),
        "questions": [
            ch("«На море» по-английски: ___", ["at the seaside", "in the seaside", "on the seaside"], 0,
               "Море как место отдыха — готовый блок at the seaside: с предлогом at и с the. Блок надо запомнить целиком.",
               ("Mrs Read's family likes holidays ___.", ["at the seaside", "in seaside", "at seaside"], 0)),
            ch("Mike was ___ with his granny. (за городом, в деревне)", ["in the country", "at the country", "abroad"], 0,
               "Слово country здесь значит «сельская местность», и говорим in the country. Abroad — это уже другая страна.",
               ("Elfin picked berries ___. (за городом)", ["in the country", "in town", "at home"], 0)),
            ch("Nikita's cousin flew to Italy. He was ___.", ["abroad", "in abroad", "at abroad"], 0,
               "Abroad — наречие, предлог перед ним не нужен: He was abroad.",
               ("Mike's aunt lives in Spain. She lives ___.", ["abroad", "in abroad", "at abroad"], 0)),
            ty("Допишите блок: at summer ___ (летний лагерь)", ["camp"],
               "Блок at summer camp. Camp [kæmp] — лагерь.",
               ("Допишите блок: in the ___ (в горах)", ["mountains"])),
            ch("Соберите словосочетание «в горах»:", ["in the mountains", "at the mountains", "in mountains the"], 0,
               "Горы — «внутри» (in), и стоит the: in the mountains.",
               ("Соберите словосочетание «в городе»:", ["in town", "on town", "at town"], 0)),
            ch("Liz was ___ summer camp in June.", ["at", "in", "on"], 0,
               "Лагерь — это «точка» на карте, поэтому at summer camp.",
               ("Mike's brother was ___ the seaside in August.", ["at", "in", "on"], 0)),
            ch("She was ___ home yesterday.", ["at", "in", "to"], 0,
               "At home — устойчивое сочетание, как «дома» в русском. Предлог to показывает направление, а не место.",
               ("We were ___ home last night.", ["at", "in", "to"], 0)),
            ty("Переведите на английский: в горах (три слова)", forms("in the mountains"),
               "Выучи блок целиком: in the mountains.",
               ("Переведите на английский: на море (три слова)", forms("at the seaside"))),
            ty("Дневник Rotty и Moldy: «Yesterday we were in abroad.» Перепишите предложение без ошибки.",
               forms("Yesterday we were abroad", end="."),
               "Монстры, как всегда, поставили лишний предлог. Abroad — слово без предлога: we were abroad.",
               ("Дневник Rotty и Moldy: «Rotty was at the mountains in July.» Перепишите предложение без ошибки.",
                forms("Rotty was in the mountains in July", end="."))),
            ch("Mike says: «It was hot and sunny. I swam in the sea.» Where was Mike?",
               ["at the seaside", "in the mountains", "at home"], 0,
               "Купался в море, значит был at the seaside. Угадывать место по смыслу — отличный способ запомнить блоки.",
               ("Liz says: «We climbed up high and saw snow.» Where was Liz?",
                ["in the mountains", "at the seaside", "in town"], 0)),
            ch("Повторение (to be): Nikita ___ at summer camp now.", ["is", "are", "am"], 0,
               "Nikita — это один человек (he), поэтому is. Am только с I, are — с we, you, they.",
               ("Повторение (to be): Mike and Liz ___ in the country now.", ["are", "is", "am"], 0)),
            ty("Подсказка для Elfin: допишите слово at the sea___ (на море)", ["seaside"],
               "Seaside — море как место отдыха: sea + side («сторона моря»).",
               ("Допишите слово: ab___ (за границей)", ["abroad"])),
        ],
    },
    {
        "section": SECTION, "par": "1.2", "slug": "to-be-there-is-are",
        "title": "am / is / are и There is / There are",
        "rule": (
            "Грамматический секрет: глагол to be — «мостик» между человеком и тем, где он или какой он. "
            "Выбираем мостик по числу: I → am; he, she, it, Elfin → is; we, you, they, my parents → are. "
            "Один — is, много — are! Сокращения: I'm, he's, you're.\n"
            "There is + один предмет, There are + много: There is a lake. There are two lakes.\n"
            "Мини-словарь:\n"
            "• a lake [leɪk] — озеро\n"
            "• a river [ˈrɪvə] — река\n"
            "• a lot of / lots of — много"
        ),
        "example": (
            "Mike is in the country. Liz and Elfin are in the park.\n"
            "There is a river near the camp. — Возле лагеря есть река.\n"
            "There are lots of flowers in the garden. — В саду много цветов."
        ),
        "questions": [
            ch("Что значит lake?", ["озеро", "река", "лес"], 0,
               "Lake [leɪk] — озеро. Река — river, лес — wood.",
               ("Elfin swims in a lake. Слово lake значит:", ["озеро", "гора", "дом"], 0)),
            ch("Фраза a lot of значит:", ["много", "немного", "ни одного"], 0,
               "A lot of — готовый блок «много». Lots of — то же самое: lots of berries.",
               ("There are lots of berries in the wood. «Lots of» значит:", ["много", "мало", "нет"], 0)),
            ty("Переведите на английский: река (одно слово)", ["river", "a river"],
               "River [ˈrɪvə] — река, а lake — озеро. Не путай: в реке вода течёт, в озере стоит.",
               ("Переведите на английский: озеро (одно слово)", ["lake", "a lake"])),
            ch("I ___ in the country now.", ["am", "is", "are"], 0,
               "С местоимением I всегда am: I am (I'm).",
               ("I ___ at summer camp today.", ["am", "is", "are"], 0)),
            ch("Elfin ___ in the woods.", ["is", "are", "am"], 0,
               "Elfin — один, это he. С he, she, it используем is.",
               ("Lucky ___ in the garden.", ["is", "are", "am"], 0)),
            ch("Mike and Liz ___ at the seaside.", ["are", "is", "am"], 0,
               "Mike and Liz — двое, это they. С they используем are.",
               ("My granny and grandad ___ in the country.", ["are", "is", "am"], 0)),
            ty("Допишите: My parents ___ abroad. (am / is / are)", ["are"],
               "Parents — много людей (they), значит are.",
               ("Допишите: Nikita's cousins ___ at home. (am / is / are)", ["are"])),
            ch("There ___ a big lake near the camp.", ["is", "are"], 0,
               "Озеро одно, поэтому there is. There are — только если предметов несколько.",
               ("There ___ a swing in the garden.", ["is", "are"], 0)),
            ch("There ___ lots of berries in the wood.", ["are", "is"], 0,
               "Lots of berries — много ягод, значит множественное число: there are.",
               ("There ___ many flowers in the garden.", ["are", "is"], 0)),
            ty("Дневник Rotty и Moldy: «There is two lakes in the wood.» Перепишите предложение без ошибки.",
               forms("There are two lakes in the wood", end="."),
               "Озера два, а монстры написали is. Для двух и более — there are.",
               ("Дневник Rotty и Moldy: «There are a swing near the house.» Перепишите предложение без ошибки.",
                forms("There is a swing near the house", end="."))),
            ch("Повторение (1.1): Liz is ___ the seaside.", ["at", "in", "on"], 0,
               "Мы запомнили блок at the seaside — предлог at.",
               ("Повторение (1.1): My uncle is ___ the mountains.", ["in", "at", "on"], 0)),
            ty("Повторение (1.1): Mike's aunt lives ___. (за границей, одно слово)", ["abroad"],
               "Abroad — за границей. Предлог не нужен.",
               ("Повторение (1.1): Rotty and Moldy don't like to travel ___. (за границу)", ["abroad"])),
        ],
    },
    {
        "section": SECTION, "par": "1.3", "slug": "was-were",
        "title": "was / were: рассказываем о прошлом",
        "rule": (
            "Грамматический секрет: у to be в прошлом всего две формы. am и is превращаются в was, "
            "а are превращается в were. Сегодня: I am at home. Вчера: I was at home. "
            "Один — was (I, he, she, it, Mike), много — were (we, you, they, my parents).\n"
            "Слова-сигналы прошлого: yesterday, last summer, last week, two days ago, in June.\n"
            "Мини-словарь:\n"
            "• yesterday [ˈjestədeɪ] — вчера\n"
            "• last summer — прошлым летом\n"
            "• two days ago — два дня назад (ago ставим после!)"
        ),
        "example": (
            "Nikita was at the seaside last summer. — Никита был на море прошлым летом.\n"
            "My parents were in town yesterday. — Мои родители вчера были в городе.\n"
            "There was a swing near the house. There were two swings near the house."
        ),
        "questions": [
            ch("Слово yesterday значит:", ["вчера", "завтра", "сегодня"], 0,
               "Yesterday [ˈjestədeɪ] — вчера. Завтра — tomorrow.",
               ("Yesterday Mike was at the zoo. Слово yesterday значит:", ["вчера", "завтра", "сегодня"], 0)),
            ch("«Два дня назад» по-английски:", ["two days ago", "two days last", "ago two days"], 0,
               "Ago ставится после времени: two days ago, a week ago.",
               ("«Пять часов назад» по-английски:", ["five hours ago", "ago five hours", "last five hours"], 0)),
            ch("Какое слово подсказывает, что нужно was или were?", ["now", "last summer", "today"], 1,
               "Last summer — «прошлым летом», значит действие уже закончилось. Now и today — настоящее время.",
               ("Какое слово подсказывает прошедшее время?", ["every day", "two days ago", "now"], 1)),
            ch("I ___ at home last Sunday.", ["was", "were", "am"], 0,
               "С I в прошлом только was. Am превратился в was.",
               ("I ___ at the cafe yesterday.", ["was", "were", "am"], 0)),
            ch("Liz ___ at summer camp in July.", ["was", "were", "is"], 0,
               "Liz — это she, один человек: was.",
               ("Ken ___ at the seaside last week.", ["was", "were", "is"], 0)),
            ty("My parents ___ in the country last summer. (was / were)", ["were"],
               "Parents — много людей (they), значит were.",
               ("The children ___ in the park yesterday. (was / were)", ["were"])),
            ch("My friend and I ___ at the zoo yesterday.", ["were", "was", "are"], 0,
               "My friend and I — это мы (we), много людей: were.",
               ("Nikita and his dad ___ abroad last winter.", ["were", "was", "are"], 0)),
            ch("There ___ a lot of mushrooms in the wood.", ["were", "was"], 0,
               "Mushrooms — грибов много, значит там было много: there were.",
               ("There ___ many flowers in the garden.", ["were", "was"], 0)),
            ch("There ___ a big wave at the seaside.", ["was", "were"], 0,
               "Волна одна — there was. Для нескольких предметов нужно were.",
               ("There ___ a swing in the garden last year.", ["was", "were"], 0)),
            ty("Дневник Rotty и Moldy: «Yesterday Rotty and Moldy was in the park.» Перепишите предложение без ошибки.",
               forms("Yesterday Rotty and Moldy were in the park", end="."),
               "Rotty and Moldy — двое монстров (they), поэтому were.",
               ("Дневник Rotty и Moldy: «Last Sunday Elfin were at the lake.» Перепишите предложение без ошибки.",
                forms("Last Sunday Elfin was at the lake", end="."))),
            ch("Повторение: Now we ___ at school. Yesterday we ___ at the cinema.",
               ["are – were", "were – are", "are – was"], 0,
               "Сейчас (now) — are, вчера (yesterday) — were. Обе формы для we.",
               ("Повторение: Now Mike ___ at home. Last week he ___ in the mountains.",
                ["is – was", "was – is", "is – were"], 0)),
            ty("Переведите на английский: прошлым летом (два слова)", forms("last summer"),
               "Last summer — предлог не нужен: не in last summer.",
               ("Переведите на английский: вчера (одно слово)", ["yesterday"])),
        ],
    },
    {
        "section": SECTION, "par": "1.4", "slug": "was-were-not-questions",
        "title": "wasn't / weren't и вопросы",
        "rule": (
            "Грамматический секрет: у to be есть всё нужное, помощник did тут не нужен! "
            "Отрицание — добавь not: was not = wasn't, were not = weren't. "
            "Вопрос — поставь was / were на первое место: You were at the zoo. → Were you at the zoo? "
            "Краткие ответы: Yes, I was. / No, they weren't.\n"
            "Wh-вопросы: Where was he? Who were you with? When was it? What was the weather like? How was it?\n"
            "Мини-словарь:\n"
            "• sunny / rainy / windy / foggy — солнечно / дождливо / ветрено / туманно\n"
            "• What was the weather like? — Какая была погода?\n"
            "• fun / great / boring — весело / здорово / скучно"
        ),
        "example": (
            "Liz wasn't at home. She was at the seaside. — Лиз не была дома, она была на море.\n"
            "Were your parents at the camp? — No, they weren't.\n"
            "Where was Mike? — He was in the mountains."
        ),
        "questions": [
            ch("What was the weather like? — It was ___.", ["sunny", "seaside", "abroad"], 0,
               "What was the weather like? — «Какая была погода?». В ответе нужно слово о погоде: sunny, rainy, windy.",
               ("What was the weather like in July? — It was ___.", ["rainy", "mountains", "yesterday"], 0)),
            ch("Какое слово НЕ описывает погоду?", ["sunny", "windy", "camp", "rainy"], 2,
               "Sunny, windy, rainy — это погода. Camp — лагерь, место.",
               ("Какое слово НЕ описывает погоду?", ["foggy", "cloudy", "summer house", "hot"], 2)),
            ch("How was your holiday? — It was ___.", ["fun", "abroad", "Tuesday"], 0,
               "How was…? спрашивает, понравилось ли. Отвечаем словом-оценкой: fun, great, boring.",
               ("How was it there? — It was ___.", ["boring", "lake", "ago"], 0)),
            ch("Liz ___ at home yesterday. She was at the zoo.", ["wasn't", "weren't", "didn't"], 0,
               "Liz — одна (she): wasn't. Did здесь не нужен: у to be своё отрицание.",
               ("Mike ___ at school on Sunday.", ["wasn't", "weren't", "didn't"], 0)),
            ch("The children ___ in the mountains. They were at the seaside.", ["weren't", "wasn't", "didn't"], 0,
               "Children — они (they): weren't.",
               ("My parents ___ abroad last year. They stayed at home.", ["weren't", "wasn't", "didn't"], 0)),
            ty("Напишите отрицание: Nikita was at the cinema. → Nikita ___ at the cinema.",
               forms("wasn't", "was not"),
               "Добавляем not: was not, коротко — wasn't.",
               ("Напишите отрицание: Rotty was at the party. → Rotty ___ at the party.", forms("wasn't", "was not"))),
            ch("___ you at summer camp last July?", ["Were", "Was", "Did"], 0,
               "Вопрос: were — на первое место. С you всегда were, а Did не нужен.",
               ("___ Mike at the zoo yesterday?", ["Was", "Were", "Did"], 0)),
            ty("Краткий ответ: Were Mike and Liz at the zoo? — No, they ___.", forms("weren't", "were not"),
               "В коротком ответе повторяем were: No, they weren't.",
               ("Краткий ответ: Was Elfin in the park? — Yes, he ___.", ["was"])),
            ch("Выберите вопрос: ___? — In the mountains.", ["Where were you", "Who were you", "How were you"], 0,
               "Ответ «в горах» — это место, значит вопрос Where.",
               ("Выберите вопрос: ___? — With my cousin.", ["Who were you with", "Where were you", "When were you"], 0)),
            ty("Составьте вопрос из слов: was / the weather / what / like", forms("What was the weather like", end="?"),
               "Порядок: вопросительное слово → was → предмет → like. Получается What was the weather like?",
               ("Составьте вопрос из слов: were / you / where / yesterday", forms("Where were you yesterday", end="?"))),
            ty("Дневник Rotty и Moldy: «Moldy didn't was at the party.» Перепишите предложение без ошибки.",
               forms("Moldy wasn't at the party", end="."),
               "Монстры добавили did, но у to be он не нужен. Просто wasn't.",
               ("Дневник Rotty и Moldy: «We didn't were at the lake.» Перепишите предложение без ошибки.",
                forms("We weren't at the lake", end="."))),
            ch("Повторение (1.3): Last Monday I ___ in Minsk.", ["was", "were", "did"], 0,
               "I в прошлом — только was.",
               ("Повторение (1.3): Last Friday my cousins ___ at the camp.", ["were", "was", "did"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "1.5", "slug": "dates-in-on-last-ago",
        "title": "Даты и время: in / on, last / ago",
        "rule": (
            "Грамматический секрет: предлоги времени — как адрес. Большое (месяц, сезон, год) — in: in June, in summer. "
            "Конкретный день — on: on Monday, on 3rd July. Часы — at: at 5 o'clock.\n"
            "Пишем 3rd July, а говорим the third of July. Порядковые: 1st first, 2nd second, 3rd third, 4th fourth.\n"
            "Перед last, yesterday, this, next предлог не нужен: last July (а не in last July). "
            "А ago ставим после: two weeks ago."
        ),
        "example": (
            "Nikita was at school on 1st September. — Никита был в школе первого сентября.\n"
            "Mike was in the mountains in July. Liz was at the zoo two days ago.\n"
            "We say: on the first of September."
        ),
        "questions": [
            ch("___ June", ["in", "on", "at"], 0,
               "Месяц — «большой период», значит in June.",
               ("___ August", ["in", "on", "at"], 0)),
            ch("___ 3rd July", ["on", "in", "at"], 0,
               "Конкретная дата — это день, значит on: on 3rd July.",
               ("___ 9th May", ["on", "in", "at"], 0)),
            ch("Как читается 3rd July?", ["the third of July", "three of July", "the three July"], 0,
               "Пишем 3rd, читаем the third of July. Число — порядковое (third), а не количественное (three).",
               ("Как читается 1st September?", ["the first of September", "one of September", "the one September"], 0)),
            ty("Напишите словами: 1st (одно слово)", ["first"],
               "1st — first, 2nd — second, 3rd — third.",
               ("Напишите словами: 3rd (одно слово)", ["third"])),
            ch("Как правильно: I was at the seaside ___.", ["last July", "in last July", "on last July"], 0,
               "Перед last предлог не ставим: просто last July. Это частая ошибка!",
               ("Как правильно: I was at camp ___.", ["last June", "in last June", "at last June"], 0)),
            ch("Выберите правильную фразу:", ["two weeks ago", "ago two weeks", "two ago weeks"], 0,
               "Ago идёт после времени: two weeks ago, five days ago.",
               ("Выберите правильную фразу:", ["three days ago", "ago three days", "three ago days"], 0)),
            ch("Nikita was at school ___ 1st September.", ["on", "in", "at"], 0,
               "Конкретная дата (день) — это on: on 1st September, on 21st April.",
               ("Mrs Read was in London ___ 21st April.", ["on", "in", "at"], 0)),
            ch("We were at the seaside ___ August.", ["in", "on", "at"], 0,
               "Месяц — «большой период», поэтому in: in August, in July.",
               ("Liz was abroad ___ July.", ["in", "on", "at"], 0)),
            ty("Допишите предлог: ___ Saturday", ["on"],
               "Дни недели — on: on Saturday.",
               ("Допишите предлог: ___ July", ["in"])),
            ty("Составьте предложение: Mike / was / in the mountains / two weeks ago",
               forms("Mike was in the mountains two weeks ago", end="."),
               "Кто → was → где → когда. Время ago стоит в конце.",
               ("Составьте предложение: Liz / was / at the seaside / three days ago",
                forms("Liz was at the seaside three days ago", end="."))),
            ty("Дневник Rotty и Moldy: «Rotty was at the lake on last Sunday.» Перепишите предложение без ошибки.",
               forms("Rotty was at the lake last Sunday", end="."),
               "Перед last предлог не нужен: last Sunday.",
               ("Дневник Rotty и Moldy: «Moldy was in the wood in yesterday.» Перепишите предложение без ошибки.",
                forms("Moldy was in the wood yesterday", end="."))),
            ch("Повторение (1.3): Last July my parents ___ in the mountains.", ["were", "was", "are"], 0,
               "Parents — они (they), прошлое время: were.",
               ("Повторение (1.3): Two days ago Elfin ___ in the wood.", ["was", "were", "is"], 0)),
        ],
    },
]
