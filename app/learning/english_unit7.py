"""English 5 (Part 2), Unit 7. On the farm.

Правила пересказаны своими словами, примеры и задания составлены самостоятельно.
В каждой теме — вопрос на повторение прошлых юнитов.
"""

from .english_helpers import ch, forms, ty

# fmt: off

SECTION = "Unit 7. On the farm"

TOPICS = [
    {
        "section": SECTION, "par": "7.1", "slug": "city-country-adjectives",
        "title": "Город и деревня: прилагательные",
        "rule": (
            "Грамматический секрет: прилагательные-антонимы учим парами — мозг запоминает сразу два слова. "
            "Они отвечают на вопрос «какой?» и стоят перед существительным (a quiet village) или после to be (The village is quiet). "
            "Артикль a / an зависит от первого звука: an old house, a modern house, an interesting book.\n"
            "Мини-словарь:\n"
            "• clean [kliːn] — чистый ↔ dirty [ˈdɜːti] — грязный\n"
            "• quiet [ˈkwaɪət] — тихий ↔ noisy [ˈnɔɪzi] — шумный\n"
            "• healthy [ˈhelθi] — полезный ↔ unhealthy [ʌnˈhelθi] — вредный\n"
            "• interesting [ˈɪntrəstɪŋ] — интересный ↔ boring [ˈbɔːrɪŋ] — скучный\n"
            "• modern [ˈmɒd(ə)n] — современный ↔ old [əʊld] — старый\n"
            "• fast [fɑːst] — быстрый ↔ slow [sləʊ] — медленный\n"
            "• safe [seɪf] — безопасный ↔ dangerous [ˈdeɪndʒərəs] — опасный\n"
            "• good [ɡʊd] — хороший ↔ bad [bæd] — плохой"
        ),
        "example": (
            "The village is quiet and clean. — Деревня тихая и чистая.\n"
            "The city is noisy, but it is interesting. — Город шумный, но интересный.\n"
            "Mike lives in an old house. Liz lives in a modern house."
        ),
        "questions": [
            ch("quiet — противоположное по смыслу слово:", ["noisy", "clean", "slow"], 0,
               "Quiet [ˈkwaɪət] — тихий, а noisy [ˈnɔɪzi] — шумный. Учи пару вместе: quiet ↔ noisy.",
               ("The village is quiet, the city is ___.", ["noisy", "old", "healthy"], 0)),
            ch("clean — противоположное по смыслу слово:", ["dirty", "safe", "slow"], 0,
               "Clean — чистый, dirty — грязный. Пара слов для комнаты, улицы и города.",
               ("Rotty's room is dirty, Mike's room is ___.", ["clean", "modern", "boring"], 0)),
            ch("safe — это:", ["безопасный", "быстрый", "тихий"], 0,
               "Safe [seɪf] — безопасный. Запомни пару: safe ↔ dangerous.",
               ("Cycling in the park is safe. Слово safe значит:", ["безопасный", "опасный", "старый"], 0)),
            ch("dangerous значит:", ["опасный", "интересный", "современный"], 0,
               "Dangerous [ˈdeɪndʒərəs] — опасный. Это длинное слово, поэтому позже ему понадобится more.",
               ("The road is dangerous. Слово dangerous значит:", ["опасный", "безопасный", "медленный"], 0)),
            ch("modern — противоположное по смыслу слово:", ["old", "noisy", "bad"], 0,
               "Modern — современный, old — старый. Для зданий и вещей это главная пара.",
               ("The church is old. Противоположное по смыслу к old:", ["modern", "quiet", "dirty"], 0)),
            ch("healthy — противоположное по смыслу слово:", ["unhealthy", "boring", "dirty"], 0,
               "Приставка un- даёт противоположное значение: healthy → unhealthy.",
               ("Fruit is healthy, crisps are ___.", ["unhealthy", "slow", "noisy"], 0)),
            ch("Выберите артикль: ___ old house", ["an", "a"], 0,
               "Артикль зависит от первого звука следующего слова: old начинается с гласного [əʊ], поэтому an.",
               ("Выберите артикль: ___ interesting book", ["an", "a"], 0)),
            ch("Выберите артикль: ___ modern school", ["a", "an"], 0,
               "Modern начинается с согласного звука [m], поэтому a.",
               ("Выберите артикль: ___ quiet village", ["a", "an"], 0)),
            ch("Выберите верное предложение:", ["The village is quiet.", "The village quiet is.", "The village is a quiet."], 0,
               "После to be прилагательное стоит без артикля: The village is quiet.",
               ("Выберите верное предложение:", ["The city is noisy.", "The city noisy is.", "The city is a noisy."], 0)),
            ty("Переведите на английский: медленный (одно слово)", ["slow"],
               "Slow [sləʊ] — медленный. Пара: slow ↔ fast.",
               ("Переведите на английский: быстрый (одно слово)", ["fast"])),
            ty("Дневник Rotty и Moldy: «Rotty lives in a old house.» Перепишите предложение без ошибки.",
               forms("Rotty lives in an old house", end="."),
               "Old начинается с гласного звука, поэтому нужен артикль an, а не a.",
               ("Дневник Rotty и Moldy: «Moldy lives in an modern tree.» Перепишите предложение без ошибки.",
                forms("Moldy lives in a modern tree", end="."))),
            ch("Повторение (Unit 6): The library is on the other side of the street. It's ___ the bank.", ["opposite", "next to", "behind"], 0,
               "На другой стороне улицы — opposite.",
               ("Повторение (Unit 5): There aren't ___ apples.", ["any", "some", "a"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "7.2", "slug": "comparative-adjectives",
        "title": "Сравнительная степень: -er и more",
        "rule": (
            "Грамматический секрет: когда сравниваем двоих, короткое слово «подрастает» окончанием -er, а после него ставим than (чем): "
            "The train is faster than the bus.\n"
            "Как писать: на -e добавляем только r (nice → nicer); одна гласная + одна согласная — удваиваем (big → bigger); "
            "на -y меняем y на i (dirty → dirtier, noisy → noisier).\n"
            "Длинные слова не меняем, а ставим перед ними more: more interesting than, more dangerous than, more modern than.\n"
            "Два упрямых слова: good → better, bad → worse.\n"
            "Мини-словарь: than [ðæn] — чем • better [ˈbetə] — лучше • worse [wɜːs] — хуже"
        ),
        "example": (
            "The village is quieter than the city. — Деревня тише, чем город.\n"
            "The city is more interesting than the village. — Город интереснее, чем деревня.\n"
            "My new bike is better than my old bike. — Мой новый велосипед лучше старого."
        ),
        "questions": [
            ty("fast → ___ (сравнительная степень)", ["faster"],
               "Короткое слово + er: fast → faster.",
               ("slow → ___ (сравнительная степень)", ["slower"])),
            ty("nice → ___ (сравнительная степень)", ["nicer"],
               "На конце уже есть e, добавляем только r: nicer.",
               ("safe → ___ (сравнительная степень)", ["safer"])),
            ty("big → ___ (сравнительная степень)", ["bigger"],
               "Одна гласная + одна согласная: g удваиваем. Bigger.",
               ("hot → ___ (сравнительная степень)", ["hotter"])),
            ty("dirty → ___ (сравнительная степень)", ["dirtier"],
               "Согласная + y: y меняется на i и добавляем er: dirtier.",
               ("noisy → ___ (сравнительная степень)", ["noisier"])),
            ch("interesting → ___", ["more interesting", "interestinger", "most interesting"], 0,
               "Interesting — длинное слово. Перед такими словами ставим more.",
               ("dangerous → ___", ["more dangerous", "dangerouser", "most dangerous"], 0)),
            ch("good → ___", ["better", "gooder", "more good"], 0,
               "Good — упрямое слово: good → better.",
               ("bad → ___", ["worse", "badder", "more bad"], 0)),
            ch("The train is ___ the bus. (fast)", ["faster than", "faster that", "more fast than"], 0,
               "Короткое слово fast получает -er, а после него идёт than.",
               ("The bus is ___ the car. (slow)", ["slower than", "slower that", "more slow than"], 0)),
            ch("Life in the city is ___ life in the village. (interesting)", ["more interesting than", "interestinger than", "more interesting that"], 0,
               "Длинное слово — more + прилагательное + than.",
               ("A jungle is ___ a garden. (dangerous)", ["more dangerous than", "dangerouser than", "more dangerous that"], 0)),
            ch("Выберите верное предложение:", ["My cat is bigger than your dog.", "My cat is more big than your dog.", "My cat is biger than your dog."], 0,
               "Big — короткое слово: удваиваем g и добавляем er.",
               ("Выберите верное предложение:", ["Today is hotter than yesterday.", "Today is more hot than yesterday.", "Today is hoter than yesterday."], 0)),
            ty("Допишите слово: The village is quieter ___ the city. (чем)", ["than"],
               "После сравнительной степени ставим than — «чем».",
               ("Допишите слово: Mike is taller ___ Elfin. (чем)", ["than"])),
            ty("Дневник Rotty и Moldy: «Crisps are more good than fruit.» Перепишите предложение без ошибки.",
               forms("Crisps are better than fruit", end="."),
               "Good — упрямое слово: не more good, а better. Монстры, конечно, спорят.",
               ("Дневник Rotty и Moldy: «My tree is more dirty than your tree.» Перепишите предложение без ошибки.",
                forms("My tree is dirtier than your tree", end="."))),
            ch("Повторение (Unit 6): You ___ cross the street when the light is red.", ["mustn't", "must", "should"], 0,
               "На красный нельзя: mustn't.",
               ("Повторение (Unit 6): Drivers ___ stop at the red light.", ["must", "mustn't", "shouldn't"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "7.3", "slug": "farm-animals-plurals",
        "title": "Домашние животные и исключения множественного числа",
        "rule": (
            "Грамматический секрет: у некоторых слов своё множественное число, его надо запомнить. "
            "a goose → geese [ɡiːs], a mouse → mice [maɪs], a sheep → sheep (не меняется!). "
            "Плюс «упрямые» из прошлых тем: man → men, woman → women, child → children, tooth → teeth, foot → feet. "
            "Остальные — обычное -s: horses, pigs, cows, ducks, hens, turkeys (гласная + y → просто s).\n"
            "Мини-словарь:\n"
            "• a horse [hɔːs] — лошадь • a pig [pɪɡ] — свинья • a cow [kaʊ] — корова • a goose [ɡuːs] — гусь\n"
            "• a duck [dʌk] — утка • a hen [hen] — курица • a turkey [ˈtɜːki] — индюк • a sheep [ʃiːp] — овца • a mouse [maʊs] — мышь"
        ),
        "example": (
            "There are two geese and five sheep on the farm. — На ферме два гуся и пять овец.\n"
            "The cat catches mice. — Кошка ловит мышей.\n"
            "The farmer's children feed the hens."
        ),
        "questions": [
            ch("a goose — это:", ["гусь", "утка", "курица"], 0,
               "Goose [ɡuːs] — гусь. Множественное число запомни сразу: geese.",
               ("a hen — это:", ["курица", "утка", "корова"], 0)),
            ch("a sheep — это:", ["овца", "свинья", "лошадь"], 0,
               "Sheep [ʃiːp] — овца. Это слово не меняется: one sheep, two sheep.",
               ("a pig — это:", ["свинья", "овца", "корова"], 0)),
            ch("a turkey — это:", ["индюк", "гусь", "мышь"], 0,
               "Turkey [ˈtɜːki] — индюк. Множественное число обычное: turkeys.",
               ("a duck — это:", ["утка", "гусь", "индюк"], 0)),
            ch("goose во множественном числе:", ["geese", "gooses", "geeses"], 0,
               "Goose — исключение: goose → geese. Как tooth → teeth, foot → feet.",
               ("Two ___ swim in the pond. (goose)", ["geese", "gooses", "goose"], 0)),
            ch("mouse во множественном числе:", ["mice", "mouses", "mices"], 0,
               "Mouse — исключение: mouse → mice [maɪs].",
               ("The cat sees three ___. (mouse)", ["mice", "mouses", "mouse"], 0)),
            ch("sheep — пять овец:", ["sheep", "sheeps", "sheepes"], 0,
               "Sheep не меняется: one sheep, five sheep. Только артикль и числа подскажут, сколько их.",
               ("There are ten ___ in the field. (sheep)", ["sheep", "sheeps", "sheepes"], 0)),
            ch("Выберите верное предложение:", ["There are two geese.", "There are two gooses.", "There is two geese."], 0,
               "Geese — много, поэтому there are и форма geese.",
               ("Выберите верное предложение:", ["The farm has three mice.", "The farm has three mouses.", "The farm has three mouse."], 0)),
            ch("Какое слово НЕ меняется во множественном числе?", ["sheep", "pig", "cow"], 0,
               "Sheep — особое слово. Pigs и cows получают обычное -s.",
               ("Какое слово — исключение (необычное множественное число)?", ["mouse", "horse", "duck"], 0)),
            ty("Напишите множественное число слова: horse", ["horses"],
               "Horse оканчивается на -e, и мы просто добавляем s: horses.",
               ("Напишите множественное число слова: turkey", ["turkeys"])),
            ty("Напишите множественное число слова: woman", ["women"],
               "Woman — исключение из прошлых тем: woman → women.",
               ("Напишите множественное число слова: child", ["children"])),
            ty("Дневник Rotty и Moldy: «Rotty counts: There are three sheeps and two gooses.» Перепишите предложение без ошибки.",
               forms("There are three sheep and two geese", end="."),
               "Sheep не меняется, а goose превращается в geese. Монстры ошиблись дважды!",
               ("Дневник Rotty и Moldy: «Moldy sees four mouses.» Перепишите предложение без ошибки.",
                forms("Moldy sees four mice", end="."))),
            ch("Повторение (Unit 5): Liz's ___ hurt after the long walk. (ноги)", ["feet", "foots", "foot"], 0,
               "Foot — исключение: foot → feet. Поэтому hurt без -s.",
               ("Повторение (Unit 5): The dentist looked at Mike's ___. (зубы)", ["teeth", "tooths", "tooth"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "7.4", "slug": "farm-work",
        "title": "Работа на ферме: Present и Past Simple",
        "rule": (
            "Грамматический секрет: работа на ферме — это готовые блоки. Что фермер делает обычно — Present Simple "
            "(Farmer Jack feeds the hens every day). Что делал вчера — Past Simple (Yesterday he fed the hens).\n"
            "Неправильные глаголы: feed — fed, grow — grew, drive — drove, ride — rode. Правильные: milk — milked, collect — collected, water — watered.\n"
            "Мини-словарь:\n"
            "• feed animals [fiːd] — кормить животных • milk cows [mɪlk] — доить коров • collect eggs [kəˈlekt] — собирать яйца\n"
            "• grow vegetables and fruit [ɡrəʊ] — выращивать овощи и фрукты • drive a tractor [ˈtræktə] — водить трактор\n"
            "• ride a horse — ездить на лошади • water flowers [ˈwɔːtə] — поливать цветы"
        ),
        "example": (
            "Farmer Jack feeds the hens every day. — Фермер Джек каждый день кормит кур.\n"
            "Yesterday he drove a tractor and collected eggs. — Вчера он водил трактор и собирал яйца.\n"
            "Liz rode a horse and watered the flowers."
        ),
        "questions": [
            ch("milk cows значит:", ["доить коров", "кормить коров", "пасти коров"], 0,
               "Milk здесь не существительное, а глагол: milk cows — доить коров.",
               ("Farmer Jack milks the cows. Слово milks здесь значит:", ["доит", "пьёт", "продаёт"], 0)),
            ch("collect eggs значит:", ["собирать яйца", "варить яйца", "красить яйца"], 0,
               "Collect [kəˈlekt] — собирать. Помнишь Easter? Там eggs красят (paint), а на ферме собирают.",
               ("Liz collects eggs every morning. Слово collects значит:", ["собирает", "ест", "покупает"], 0)),
            ch("grow vegetables значит:", ["выращивать овощи", "есть овощи", "покупать овощи"], 0,
               "Grow [ɡrəʊ] — расти и выращивать.",
               ("My granny grows flowers. Слово grows значит:", ["выращивает", "срывает", "поливает"], 0)),
            ch("Какое слово подходит к слову tractor?", ["drive", "ride", "fly"], 0,
               "Машины водят — drive, а на лошади ездят верхом — ride.",
               ("Какое слово подходит к слову horse?", ["ride", "drive", "collect"], 0)),
            ch("Present: Farmer Jack ___ the hens every day. (feed)", ["feeds", "feed", "fed"], 0,
               "Every day — привычка, Present Simple. С Farmer Jack (он) добавляем -s: feeds.",
               ("Present: Liz ___ the pigs every day. (feed)", ["feeds", "feed", "fed"], 0)),
            ch("Past: Yesterday Farmer Jack ___ the hens. (feed)", ["fed", "feeded", "feeds"], 0,
               "Feed — неправильный глагол: fed. Yesterday подсказывает прошлое.",
               ("Past: Last week Liz ___ the pigs. (feed)", ["fed", "feeded", "feeds"], 0)),
            ch("Past: Last summer Mike ___ a tractor. (drive)", ["drove", "drived", "drives"], 0,
               "Drive — неправильный глагол: drove.",
               ("Past: Last Sunday Dad ___ a tractor to the field. (drive)", ["drove", "drived", "drives"], 0)),
            ch("Past: Nikita ___ vegetables last year. (grow)", ["grew", "growed", "grows"], 0,
               "Grow — неправильный глагол: grew [gruː].",
               ("Past: Granny ___ apples in her garden last year. (grow)", ["grew", "growed", "grows"], 0)),
            ty("Past: Liz ___ (ride) a horse yesterday.", ["rode"],
               "Ride — неправильный глагол: rode.",
               ("Past: Mike ___ (ride) a pony last week.", ["rode"])),
            ty("Past: Yesterday we ___ (collect) eggs.", ["collected"],
               "Collect — правильный глагол: collect + ed = collected.",
               ("Past: Last Monday the children ___ (water) the flowers.", ["watered"])),
            ty("Дневник Rotty и Moldy: «Yesterday Rotty feeded the pigs.» Перепишите предложение без ошибки.",
               forms("Yesterday Rotty fed the pigs", end="."),
               "Feed — неправильный глагол: fed. Форма feeded не существует.",
               ("Дневник Rotty и Moldy: «Last week Moldy growed carrots.» Перепишите предложение без ошибки.",
                forms("Last week Moldy grew carrots", end="."))),
            ch("Повторение (Unit 6): The barn is at the back of the farmhouse. It is ___ the farmhouse.", ["behind", "in front of", "between"], 0,
               "Если сарай стоит позади дома (с его задней стороны), то он behind.",
               ("Повторение (Unit 6): The tractor is at the front of the barn. It is ___ the barn.", ["in front of", "behind", "opposite"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "7.5", "slug": "unit-7-review",
        "title": "Итог Unit 7: Country Mouse и Town Mouse",
        "rule": (
            "Грамматический секрет-шпаргалка:\n"
            "• короткое слово: -er + than (faster than), у -y → ier (noisier); длинное: more … than\n"
            "• good → better, bad → worse\n"
            "• goose → geese, mouse → mice, sheep → sheep\n"
            "• Past Simple фермы: fed, grew, drove, rode\n"
            "История про двух мышей — старая басня: деревенская мышь пошла в гости к городской, "
            "а в городе оказалось шумно и опасно.\n"
            "Мини-словарь: a fable [ˈfeɪb(ə)l] — басня • a cat [kæt] — кошка • cheese [tʃiːz] — сыр"
        ),
        "example": (
            "The Town Mouse lived in a big city. The Country Mouse lived in a quiet village.\n"
            "The city was noisier and more dangerous than the village.\n"
            "The Country Mouse said: «My home is better!»"
        ),
        "questions": [
            ch("The village is ___ than the city. (quiet)", ["quieter", "more quiet", "quietest"], 0,
               "Quiet — короткое слово, поэтому quiet + er = quieter, а потом than.",
               ("The city is ___ than the village. (noisy)", ["noisier", "more noisy", "noisiest"], 0)),
            ch("The city is ___ than the village. (dangerous)", ["more dangerous", "dangerouser", "most dangerous"], 0,
               "Длинное слово — more + dangerous + than.",
               ("The city is ___ than the village. (interesting)", ["more interesting", "interestinger", "most interesting"], 0)),
            ch("The Country Mouse said: «My home is ___ than your city.» (good)", ["better", "gooder", "more good"], 0,
               "Good — исключение: good → better.",
               ("The weather today is ___ than yesterday. (bad)", ["worse", "badder", "more bad"], 0)),
            ch("The Town Mouse saw two ___ in the barn. (mouse)", ["mice", "mouses", "mouse"], 0,
               "Mouse — исключение: mouse → mice.",
               ("The farmer has ten ___ in the field. (sheep)", ["sheep", "sheeps", "sheepes"], 0)),
            ch("The cat is ___ than the mouse. (big)", ["bigger", "biger", "more big"], 0,
               "Big — короткое слово: удваиваем g и добавляем er: bigger.",
               ("The city is ___ than the village in July. (hot)", ["hotter", "hoter", "more hot"], 0)),
            ch("Выберите верное предложение:", ["The goose is bigger than the duck.", "The goose is more big than the duck.", "The goose is biger than the duck."], 0,
               "Короткое слово big: bigger than.",
               ("Выберите верное предложение:", ["The pig is dirtier than the cow.", "The pig is more dirty than the cow.", "The pig is dirtyer than the cow."], 0)),
            ch("Yesterday the Country Mouse ___ to the city. (go)", ["went", "goed", "go"], 0,
               "Go — неправильный глагол: went.",
               ("Last week the Town Mouse ___ to the village. (come)", ["came", "comed", "come"], 0)),
            ch("The Country Mouse ___ «Goodbye!» and ran home. (say)", ["said", "sayed", "says"], 0,
               "Say — неправильный глагол: said [sed].",
               ("The mice ___ the cat and ran away. (see)", ["saw", "seed", "see"], 0)),
            ty("Допишите (than / that): The city is bigger ___ the village.", ["than"],
               "Для сравнения нужно than, а не that.",
               ("Допишите (than / that): Mike is faster ___ Liz.", ["than"])),
            ty("Напишите множественное число слова: goose", ["geese"],
               "Goose → geese. Запомни пары: goose — geese, mouse — mice.",
               ("Напишите множественное число слова: mouse", ["mice"])),
            ty("Дневник Rotty и Moldy: «The city is more noisy than the village.» Перепишите предложение без ошибки.",
               forms("The city is noisier than the village", end="."),
               "Noisy оканчивается на -y, поэтому noisier. More ставим только перед длинными словами.",
               ("Дневник Rotty и Moldy: «The village is more safe than the city.» Перепишите предложение без ошибки.",
                forms("The village is safer than the city", end="."))),
            ch("Повторение (Unit 5): You ___ stay in bed when you have a temperature. (совет)", ["should", "mustn't", "shoulds"], 0,
               "Это совет: should + глагол без to.",
               ("Повторение (Unit 6): You ___ run across the road. (нельзя)", ["mustn't", "must", "should"], 0)),
        ],
    },
]
