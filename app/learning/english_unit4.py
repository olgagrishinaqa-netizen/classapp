"""English 5, Unit 4. Special days.

Правила пересказаны своими словами, примеры и задания составлены самостоятельно.
В конце каждой темы — вопросы на повторение прошлых юнитов.
"""

from .english_helpers import ch, forms, ty

# fmt: off

SECTION = "Unit 4. Special days"

TOPICS = [
    {
        "section": SECTION, "par": "4.1", "slug": "special-days-vocab",
        "title": "Праздники Беларуси и Британии",
        "rule": (
            "Грамматический секрет: у праздников в английском своё имя — как у людей, поэтому пишем с большой буквы: "
            "Christmas, Easter, Victory Day. Название с Day — это день: on Victory Day, on New Year's Day.\n"
            "Мини-словарь (запоминаем парами «праздник — дата»):\n"
            "• New Year's Day [ˌnjuː ˈjɪəz deɪ] — 1st January • Christmas [ˈkrɪsməs] — 25th December (Британия)\n"
            "• Valentine's Day [ˈvælentaɪnz] — 14th February • Women's Day [ˈwɪmɪnz] — 8th March\n"
            "• April Fool's Day [ˌeɪprəl ˈfuːlz] — 1st April • Easter [ˈiːstə] — весной\n"
            "• Victory Day [ˈvɪkt(ə)ri] — 9th May • Independence Day [ˌɪndɪˈpendəns] — 3rd July (Беларусь)\n"
            "• Halloween [ˌhæləʊˈiːn] — 31st October\n"
            "• the Queen's Official Birthday — официальный день рождения королевы (так называли праздник в учебнике; сейчас в Британии правит король)"
        ),
        "example": (
            "In Belarus people celebrate Independence Day on 3rd July. — В Беларуси День Независимости отмечают 3 июля.\n"
            "In Britain people celebrate Christmas on 25th December.\n"
            "Children love Halloween. They like pumpkins."
        ),
        "questions": [
            ch("Какой праздник в Беларуси 9th May?", ["Victory Day", "Independence Day", "Women's Day"], 0,
               "9 мая — Victory Day, День Победы.",
               ("In Belarus people watch fireworks on 9th May. Which holiday is it?", ["Victory Day", "Halloween", "Easter"], 0)),
            ch("«День святого Валентина» по-английски:", ["Valentine's Day", "Women's Day", "Victory Day"], 0,
               "Valentine's Day — 14 февраля, день влюблённых.",
               ("On 14th February people send cards to the people they love. This is:", ["Valentine's Day", "April Fool's Day", "Halloween"], 0)),
            ch("April Fool's Day — праздник, когда люди:", ["шутят друг над другом", "дарят цветы мамам", "смотрят парад"], 0,
               "April Fool's Day (1 апреля) — день шуток: play jokes on friends.",
               ("On 1st April people ___.", ["play jokes", "paint eggs", "light candles"], 0)),
            ch("Какой праздник отмечают 8th March?", ["Women's Day", "Easter", "Halloween"], 0,
               "8 марта — Women's Day, Международный женский день.",
               ("On 8th March boys give flowers to mums and girls. It's:", ["Women's Day", "Valentine's Day", "Victory Day"], 0)),
            ch("Halloween отмечают:", ["31st October", "25th December", "1st January"], 0,
               "Halloween [ˌhæləʊˈiːn] — 31 октября, в конце осени.",
               ("Christmas в Британии отмечают:", ["25th December", "31st October", "14th February"], 0)),
            ch("Easter — в какое время года?", ["in spring", "in winter", "in autumn"], 0,
               "Easter (Пасха) приходится на весну: in spring.",
               ("В какое время года Halloween (31st October)?", ["in autumn", "in spring", "in summer"], 0)),
            ty("Допишите название праздника: New Year's ___ (1st January)", ["Day"],
               "New Year's Day — Новый год, первый день года.",
               ("Допишите название праздника: Independence ___ (3rd July)", ["Day"])),
            ty("Допишите название праздника: ___ Day (День Победы, одно слово)", ["Victory"],
               "Victory [ˈvɪkt(ə)ri] — победа. Victory Day — 9 мая.",
               ("Допишите название праздника: ___ Day (День святого Валентина, одно слово)", forms("Valentine's"))),
            ch("Поздравление с Рождеством:", ["Merry Christmas!", "Merry Easter!", "Happy Halloween Day!"], 0,
               "С Рождеством поздравляем так: Merry Christmas! С Пасхой — Happy Easter!",
               ("Поздравление с Пасхой:", ["Happy Easter!", "Merry Easter!", "Merry New Year!"], 0)),
            ch("In Belarus people celebrate Independence Day ___ 3rd July.", ["on", "in", "at"], 0,
               "Перед датой ставим on: on 3rd July.",
               ("In Belarus people celebrate Victory Day ___ 9th May.", ["on", "in", "at"], 0)),
            ty("Дневник Rotty и Moldy: «Rotty likes Halloween. He celebrates it on 25th December.» Исправьте второе предложение.",
               forms("He celebrates it on 31st October", "He celebrates it on 31 October", "He celebrates it on October 31st", end="."),
               "Halloween — 31 октября, а 25 декабря — Christmas. Монстры перепутали даты!",
               ("Дневник Rotty и Moldy: «Moldy loves Christmas. He celebrates it on 1st April.» Исправьте второе предложение.",
                forms("He celebrates it on 25th December", "He celebrates it on 25 December", "He celebrates it on December 25th", end="."))),
            ch("Повторение (Unit 3): Christmas is great. I love ___.", ["it", "them", "they"], 0,
               "Christmas — один праздник, значит it.",
               ("Повторение (Unit 3): Presents are great. Everybody loves ___.", ["them", "it", "they"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "4.2", "slug": "ordinal-numbers-dates",
        "title": "Порядковые числительные и даты",
        "rule": (
            "Грамматический секрет: порядковые числительные отвечают на вопрос «который по счёту?». "
            "Почти все получаются из числа + th: fourth (4th), sixth (6th), seventh (7th), tenth (10th). "
            "Три особых «неправильных»: first (1st), second (2nd), third (3rd). "
            "И ловушки с изменением корня: fifth (5th), eighth (8th), ninth (9th), twelfth (12th), twentieth (20th). "
            "Составные: twenty-first (21st), thirty-first (31st).\n"
            "Дату пишем 1st January или January 1st, а говорим the first of January. С датой — предлог on.\n"
            "Месяцы: January, February, March, April, May, June, July, August, September, October, November, December."
        ),
        "example": (
            "Nikita's birthday is on 12th May. — We say: on the twelfth of May.\n"
            "Independence Day is on 3rd July — the third of July.\n"
            "New Year's Day is on 1st January — the first of January."
        ),
        "questions": [
            ch("1st читается:", ["first", "one", "oneth"], 0,
               "1st — first, это одно из трёх особых слов (first, second, third).",
               ("2nd читается:", ["second", "two", "twoth"], 0)),
            ch("3rd читается:", ["third", "three", "threeth"], 0,
               "3rd — third. Корень меняется: three → third.",
               ("5th читается:", ["fifth", "fiveth", "five"], 0)),
            ch("8th читается:", ["eighth", "eightth", "eight"], 0,
               "Eight + th сливается: eighth (одна t).",
               ("9th читается:", ["ninth", "nineth", "nine"], 0)),
            ty("Напишите словами: 12th (одно слово)", ["twelfth"],
               "Twelve → twelfth: буква v меняется на f.",
               ("Напишите словами: 20th (одно слово)", ["twentieth"])),
            ty("Напишите словами: 4th (одно слово)", ["fourth"],
               "Four + th = fourth. Без u в корне нельзя: fourth, а не forth.",
               ("Напишите словами: 6th (одно слово)", ["sixth"])),
            ty("21st по-английски (через дефис)", ["twenty-first", "twenty first"],
               "Для составных числительных порядковым становится последнее слово: twenty-first.",
               ("22nd по-английски (через дефис)", ["twenty-second", "twenty second"])),
            ch("Как читается дата 3rd July?", ["the third of July", "three of July", "the three July"], 0,
               "Пишем 3rd July, читаем the third of July — с the и порядковым числом.",
               ("Как читается дата 9th May?", ["the ninth of May", "nine of May", "the nine May"], 0)),
            ch("Какая запись верная?", ["on 1st January", "in 1st January", "at 1st January"], 0,
               "Перед датой — on: on 1st January.",
               ("Какая запись верная?", ["on 14th February", "in 14th February", "at 14th February"], 0)),
            ch("Какой по счёту месяц February?", ["second", "first", "third"], 0,
               "January — первый, February — второй месяц года.",
               ("Какой по счёту месяц April?", ["fourth", "third", "fifth"], 0)),
            ty("25th December: on the ___ of December (одно слово через дефис)", ["twenty-fifth", "twenty fifth"],
               "Twenty-fifth: у fifth корень меняется (five → fifth).",
               ("31st October: on the ___ of October (одно слово через дефис)", ["thirty-first", "thirty first"])),
            ty("Дневник Rotty и Moldy: «Moldy's birthday is on the three of July.» Перепишите предложение без ошибки.",
               forms("Moldy's birthday is on the third of July", "Moldy's birthday is on 3rd July", end="."),
               "Нужно порядковое числительное: third, а не three.",
               ("Дневник Rotty и Moldy: «Rotty's birthday is on the five of May.» Перепишите предложение без ошибки.",
                forms("Rotty's birthday is on the fifth of May", "Rotty's birthday is on 5th May", end="."))),
            ch("Повторение (4.1): Independence Day is on ___.", ["3rd July", "9th May", "8th March"], 0,
               "Independence Day — День Независимости Беларуси, 3 июля.",
               ("Повторение (4.1): Victory Day is on ___.", ["9th May", "3rd July", "31st October"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "4.3", "slug": "prepositions-in-on-at-time",
        "title": "Предлоги времени: in / on / at",
        "rule": (
            "Грамматический секрет: предлоги времени — как воронка. at — самое точное (часы и моменты), "
            "on — дни и даты, in — самое широкое (месяцы, сезоны, годы, части дня).\n"
            "• at: at 5 o'clock, at night, at Christmas, at Easter, at the weekend\n"
            "• on: on Sunday, on 9th May, on New Year's Day, on Easter Day\n"
            "• in: in May, in winter, in 2026, in the morning\n"
            "Запомни пару: at Easter, но on Easter Day. Перед last, next, this, every предлог не нужен: last Sunday."
        ),
        "example": (
            "We get up at 7 o'clock. — Мы встаём в 7 часов.\n"
            "Liz's birthday is on 4th July. Nikita was born in May.\n"
            "People give presents at Christmas and on New Year's Day."
        ),
        "questions": [
            ch("___ 5 o'clock", ["at", "on", "in"], 0,
               "Точное время (часы) — at: at 5 o'clock.",
               ("___ night", ["at", "in", "on"], 0)),
            ch("___ Sunday", ["on", "in", "at"], 0,
               "День недели — on: on Sunday.",
               ("___ Friday", ["on", "in", "at"], 0)),
            ch("___ winter", ["in", "on", "at"], 0,
               "Время года — in: in winter.",
               ("___ summer", ["in", "on", "at"], 0)),
            ch("___ 2026", ["in", "on", "at"], 0,
               "Год — «большой период», поэтому in: in 2026, in 2010.",
               ("___ 2010", ["in", "on", "at"], 0)),
            ch("___ the morning", ["in", "on", "at"], 0,
               "Часть дня — in: in the morning, in the evening. Только at night!",
               ("___ the evening", ["in", "on", "at"], 0)),
            ch("___ Christmas", ["at", "on", "in"], 0,
               "Праздник целиком, как период — at: at Christmas, at Easter.",
               ("___ Easter", ["at", "on", "in"], 0)),
            ch("___ New Year's Day", ["on", "at", "in"], 0,
               "Если в названии есть Day — это день, поэтому on: on New Year's Day.",
               ("___ Easter Day", ["on", "at", "in"], 0)),
            ch("___ 9th May", ["on", "in", "at"], 0,
               "Конкретная дата — on: on 9th May.",
               ("___ 14th February", ["on", "in", "at"], 0)),
            ch("Выберите верное предложение:", ["We have a party on 1st January.", "We have a party in 1st January.", "We have a party at 1st January."], 0,
               "Конкретная дата — это день, поэтому используем on: on 1st January.",
               ("Выберите верное предложение:", ["The monsters wake up at night.", "The monsters wake up in night.", "The monsters wake up on night."], 0)),
            ty("Допишите предлог: Nikita was born ___ May.", ["in"],
               "Месяц — «большой период», поэтому in: in May, in June.",
               ("Допишите предлог: Liz was born ___ 12th May.", ["on"])),
            ty("Дневник Rotty и Moldy: «Rotty gets up in 7 o'clock on the morning.» Перепишите предложение без ошибки.",
               forms("Rotty gets up at 7 o'clock in the morning", "Rotty gets up at seven o'clock in the morning", end="."),
               "Часы — at, а часть дня — in. Монстры поменяли их местами.",
               ("Дневник Rotty и Moldy: «Moldy has dinner in 6 o'clock on the evening.» Перепишите предложение без ошибки.",
                forms("Moldy has dinner at 6 o'clock in the evening", "Moldy has dinner at six o'clock in the evening", end="."))),
            ch("Повторение (Unit 3): Он всегда смотрит новости в 6 часов. He ___ the news at 6 o'clock.",
               ["always watches", "watches always", "is always watch"], 0,
               "Always стоит перед обычным глаголом: always watches.",
               ("Повторение (Unit 3): Она никогда не смотрит ужастики ночью. She ___ horror films at night.",
                ["never watches", "watches never", "is never watch"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "4.4", "slug": "holiday-traditions",
        "title": "Как мы празднуем: Present и Past Simple",
        "rule": (
            "Грамматический секрет: традиции (что мы делаем обычно) — это Present Simple: We usually decorate the tree. "
            "А что было в прошлом году — Past Simple: Last year we celebrated at home.\n"
            "Сигналы Present: usually, always, every year. Сигналы Past: last year, yesterday, two years ago.\n"
            "С he, she, it в Present добавляем -s: Mum sends cards. Неправильные глаголы: send — sent, get — got, give — gave, light — lit.\n"
            "Мини-словарь:\n"
            "• celebrate [ˈselɪbreɪt] — праздновать • invite friends and relatives [ˈrelətɪvz] — приглашать друзей и родственников\n"
            "• decorate a tree [ˈdekəreɪt] — украшать ёлку • get / give presents — получать / дарить подарки\n"
            "• send cards — отправлять открытки • watch a parade [pəˈreɪd] / fireworks [ˈfaɪəwɜːks] — смотреть парад / салют\n"
            "• light candles [laɪt] — зажигать свечи • paint eggs — красить яйца"
        ),
        "example": (
            "Every year we decorate a Christmas tree. — Каждый год мы украшаем ёлку.\n"
            "Last year Mum sent cards to all our relatives. — В прошлом году мама отправила открытки родным.\n"
            "Liz got a present from her aunt. She was very happy."
        ),
        "questions": [
            ch("light candles значит:", ["зажигать свечи", "тушить свечи", "дарить свечи"], 0,
               "Light [laɪt] здесь глагол «зажигать». Candles — свечи.",
               ("Mum lights candles at Christmas. Это значит:", ["мама зажигает свечи", "мама покупает свечи", "мама тушит свечи"], 0)),
            ch("send cards значит:", ["отправлять открытки", "получать открытки", "рисовать открытки"], 0,
               "Send — отправлять. Получать — get.",
               ("invite friends значит:", ["приглашать друзей", "навещать друзей", "забывать друзей"], 0)),
            ch("watch fireworks значит:", ["смотреть салют", "смотреть парад", "слушать музыку"], 0,
               "Fireworks [ˈfaɪəwɜːks] — фейерверк, салют. Парад — a parade.",
               ("watch a parade значит:", ["смотреть парад", "смотреть салют", "смотреть мультфильм"], 0)),
            ch("Every year we ___ a Christmas tree.", ["decorate", "decorated", "decorating"], 0,
               "Every year — привычка, Present Simple: decorate (после we без -s).",
               ("Every Easter we ___ eggs.", ["paint", "painted", "painting"], 0)),
            ch("Last year we ___ Christmas at home.", ["celebrated", "celebrate", "celebrates"], 0,
               "Last year — прошлое. Celebrate + d: celebrated.",
               ("Last year Liz ___ a lot of cards. (send)", ["sent", "sended", "sends"], 0)),
            ch("Mum always ___ cards at New Year.", ["sends", "send", "sent"], 0,
               "Always — привычка, Present Simple. С mum (она) добавляем -s: sends.",
               ("Dad usually ___ candles on the table.", ["lights", "light", "lit"], 0)),
            ch("Last Easter we ___ eggs.", ["painted", "paint", "paints"], 0,
               "Last Easter — прошлое: paint + ed = painted.",
               ("Two years ago Mike ___ a Christmas tree.", ["decorated", "decorate", "decorates"], 0)),
            ch("Liz ___ a present from her aunt yesterday. (get)", ["got", "getted", "gets"], 0,
               "Get — неправильный глагол: got.",
               ("Nikita ___ Mike a card last week. (give)", ["gave", "gived", "gives"], 0)),
            ty("Допишите (Past Simple): Last New Year we ___ (watch) fireworks.", ["watched"],
               "Last New Year — прошлое: watch + ed.",
               ("Допишите (Past Simple): Last Easter we ___ (paint) eggs.", ["painted"])),
            ty("Составьте предложение: decorate / We / usually / the tree", forms("We usually decorate the tree", end="."),
               "Кто → наречие → глагол → что. Usually стоит перед глаголом.",
               ("Составьте предложение: send / My mum / always / cards", forms("My mum always sends cards", end="."))),
            ty("Дневник Rotty и Moldy: «Last Christmas Rotty sended a card to Moldy.» Перепишите предложение без ошибки.",
               forms("Last Christmas Rotty sent a card to Moldy", end="."),
               "Send — неправильный глагол: sent. Нельзя sended.",
               ("Дневник Rotty и Moldy: «Last Halloween Moldy gived Rotty a pumpkin.» Перепишите предложение без ошибки.",
                forms("Last Halloween Moldy gave Rotty a pumpkin", end="."))),
            ch("Повторение (Unit 2): ___ you celebrate Christmas last year?", ["Did", "Do", "Were"], 0,
               "Вопрос о прошлом с действием: Did.",
               ("Повторение (Unit 2): Where ___ Mike celebrate New Year?", ["did", "does", "was"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "4.5", "slug": "unit-3-4-review",
        "title": "Итог Части 1: праздники, даты, предлоги, местоимения",
        "rule": (
            "Грамматический секрет-шпаргалка:\n"
            "• like / love / hate + -ing: I love painting eggs.\n"
            "• после глагола — me, him, her, us, them: My friends invite me.\n"
            "• in / on / at: in May, on 9th May, at Easter.\n"
            "• дата: on the third of July.\n"
            "• always / never — перед глаголом, но после to be.\n"
            "• прошлое: went, saw, gave, sent, got.\n"
            "Мини-словарь: a party [ˈpɑːti] — вечеринка • a present — подарок • a card — открытка"
        ),
        "example": (
            "Liz loves painting eggs at Easter. — Лиз обожает красить яйца на Пасху.\n"
            "We always invite our relatives. They give us presents.\n"
            "Last year I celebrated my birthday on 12th May."
        ),
        "questions": [
            ch("Mike loves ___ fireworks.", ["watching", "watch", "watched"], 0,
               "После love глагол принимает -ing.",
               ("Nikita likes ___ presents.", ["giving", "give", "gives"], 0)),
            ch("My friends invite ___ to the party every year.", ["me", "I", "my"], 0,
               "После глагола invite нужна объектная форма: me.",
               ("Our relatives visit ___ at Christmas.", ["us", "we", "our"], 0)),
            ch("Christmas is ___ 25th December.", ["on", "in", "at"], 0,
               "Конкретная дата (день) — это on: on 25th December, on 31st October.",
               ("Halloween is ___ 31st October.", ["on", "in", "at"], 0)),
            ch("Easter is ___ spring.", ["in", "on", "at"], 0,
               "Время года — in: in spring.",
               ("Independence Day is ___ summer.", ["in", "on", "at"], 0)),
            ch("Liz's birthday is on the ___ of May. (5th)", ["fifth", "five", "fiveth"], 0,
               "Порядковое числительное: fifth.",
               ("Mike's birthday is on the ___ of June. (12th)", ["twelfth", "twelve", "twelveth"], 0)),
            ch("He ___ watches horror films. He hates them.", ["never", "always", "often"], 0,
               "Hates — «ненавидит», значит смотрит never (никогда).",
               ("She ___ plays the piano. She plays every day.", ["always", "never", "rarely"], 0)),
            ty("Допишите: My cousin is funny. I love playing with ___.", ["him"],
               "Cousin здесь мальчик (he). После with нужна форма him.",
               ("Допишите: My cousins are funny. I love playing with ___.", ["them"])),
            ch("Rotty watched ___ horror film. ___ film was boring.", ["a – The", "the – A", "an – The"], 0,
               "Первый раз — a (horror начинается с согласного), второй — The.",
               ("Moldy saw ___ action film. ___ film was exciting.", ["an – The", "a – The", "the – An"], 0)),
            ty("Составьте предложение: celebrated / we / last year / Easter / at home",
               forms("Last year we celebrated Easter at home", "We celebrated Easter at home last year", end="."),
               "Last year можно поставить в начало или в конец, но порядок «кто — что делал — что» не меняем.",
               ("Составьте предложение: gave / Liz / me / a card / yesterday",
                forms("Liz gave me a card yesterday", "Yesterday Liz gave me a card", end="."))),
            ty("Дневник Rotty и Moldy: «Rotty never watch cartoons.» Перепишите предложение без ошибки.",
               forms("Rotty never watches cartoons", end="."),
               "С Rotty (он) в Present Simple глагол получает -s: watches.",
               ("Дневник Rotty и Moldy: «Moldy hate parades.» Перепишите предложение без ошибки.",
                forms("Moldy hates parades", end="."))),
            ch("Повторение (Unit 1–2): Last Christmas my parents ___ in the country.", ["were", "was", "did"], 0,
               "Parents — они, прошлое время: were.",
               ("Повторение (Unit 1–2): Last Easter I ___ at my granny's.", ["was", "were", "did"], 0)),
            ch("Повторение (Unit 2): Did Liz ___ presents at Christmas?", ["get", "got", "gets"], 0,
               "После Did глагол в начальной форме: get, а не got.",
               ("Повторение (Unit 2): Did Mike ___ fireworks on New Year's Eve?", ["watch", "watched", "watches"], 0)),
        ],
    },
]
