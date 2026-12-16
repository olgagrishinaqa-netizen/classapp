"""English 5, Unit 2. School holidays: things to do.

Правила пересказаны своими словами, примеры и задания составлены самостоятельно.
В конце каждой темы — вопросы на повторение Unit 1 (интервальное повторение).
"""

from .english_helpers import ch, forms, ty

# fmt: off

SECTION = "Unit 2. School holidays: things to do"

TOPICS = [
    {
        "section": SECTION, "par": "2.1", "slug": "holiday-activities",
        "title": "go fishing, go for a picnic: занятия на каникулах",
        "rule": (
            "Грамматический секрет: у занятий на каникулах три готовые «формулы». Учи их целиком, а не по словам!\n"
            "1) go + -ing: go fishing, go swimming, go mountain climbing\n"
            "2) go for a + существительное: go for a walk, go for a picnic, go for a swim\n"
            "3) go to the + место: go to the woods, the lake, the zoo\n"
            "Мини-словарь:\n"
            "• go fishing [ˈfɪʃɪŋ] — ходить на рыбалку\n"
            "• go for a picnic [ˈpɪknɪk] — пойти на пикник\n"
            "• go for a walk [wɔːk] — пойти погулять\n"
            "• go mountain climbing [ˈklaɪmɪŋ] — ходить в горы\n"
            "• pick berries / mushrooms [ˈmʌʃruːmz] — собирать ягоды / грибы\n"
            "• play on the swing / slide / see-saw — качаться на качелях / кататься с горки / на доске-качелях"
        ),
        "example": (
            "Let's go fishing! — Пойдём рыбачить!\n"
            "Mike and Liz go for a picnic in the park. — Майк и Лиз идут на пикник в парк.\n"
            "Nikita's granny picks mushrooms in the wood. — Бабушка Никиты собирает грибы в лесу."
        ),
        "questions": [
            ch("Let's ___! (рыбачить)", ["go fishing", "go fish", "go for fishing"], 0,
               "После go с занятием идёт -ing без предлога: go fishing.",
               ("Let's ___ in the lake! (купаться)", ["go swimming", "go swim", "go for swimming"], 0)),
            ch("Let's go for a ___ in the park. (пикник)", ["picnic", "fishing", "climbing"], 0,
               "Формула go for a требует существительное: go for a picnic. Слова с -ing сюда не подходят.",
               ("Let's go for a ___ along the river. (прогулка)", ["walk", "walking", "swimming"], 0)),
            ch("We like to go mountain ___.", ["climbing", "climb", "climbs"], 0,
               "Go mountain climbing: после go нужна форма на -ing.",
               ("Rotty hates to go mountain ___.", ["climbing", "climb", "climbed"], 0)),
            ch("Granny picks mushrooms. Это значит:", ["собирает грибы", "покупает грибы", "моет грибы"], 0,
               "Pick — собирать (ягоды, грибы, цветы).",
               ("Nikita picks berries. Это значит:", ["собирает ягоды", "ест ягоды", "продаёт ягоды"], 0)),
            ch("___ on the slide", ["play", "go", "pick"], 0,
               "С горкой, качелями и доской-качелями используем play on the…",
               ("___ on the see-saw", ["play", "go", "pick"], 0)),
            ty("Допишите блок: go for a ___ (прогулка)", ["walk"],
               "Go for a walk [wɔːk] — пойти погулять.",
               ("Допишите блок: go for a ___ (окунуться, поплавать)", ["swim"])),
            ty("Допишите блок: go to the ___ (в лес; слово во множественном числе)", ["woods"],
               "В английском лес — the woods. Go to the woods.",
               ("Допишите блок: go to the ___ (в зоопарк)", ["zoo"])),
            ch("Какой вариант верный?", ["go for a swim", "go for a swimming", "go for swim"], 0,
               "После go for a нужно существительное: swim (заплыв). Swimming — это уже go swimming.",
               ("Какой вариант верный?", ["go for a walk", "go for a walking", "go for walk"], 0)),
            ty("Дневник Rotty и Moldy: «Let's go for fishing!» Перепишите реплику без ошибки.",
               forms("Let's go fishing", end="!"),
               "Монстры перепутали формулы. Go fishing — без for. For нужен только в go for a walk.",
               ("Дневник Rotty и Moldy: «Let's go swim in the lake!» Перепишите реплику без ошибки.",
                forms("Let's go swimming in the lake", end="!"))),
            ch("Liz has sandwiches and a blanket. They are going to ___.",
               ["go for a picnic", "go fishing", "go swimming"], 0,
               "Сэндвичи и плед — всё для пикника: go for a picnic.",
               ("Mike has a fishing rod and a bucket. They are going to ___.",
                ["go fishing", "go for a picnic", "go mountain climbing"], 0)),
            ch("Повторение (Unit 1): Liz likes the mountains. She was ___ the mountains last July.",
               ["in", "at", "on"], 0,
               "Мы запомнили блок in the mountains.",
               ("Повторение (Unit 1): Nikita was ___ summer camp last June.", ["at", "in", "on"], 0)),
            ty("Повторение (Unit 1): Last Sunday Mike and Liz ___ in the park. (was / were)", ["were"],
               "Mike and Liz — они (they), прошлое время: were.",
               ("Повторение (Unit 1): Yesterday Elfin ___ at the lake. (was / were)", ["was"])),
        ],
    },
    {
        "section": SECTION, "par": "2.2", "slug": "past-simple-regular",
        "title": "Past Simple: правильные глаголы (-ed)",
        "rule": (
            "Грамматический секрет: правильный глагол «надевает» окончание -ed, когда рассказывает о прошлом: "
            "play → played. Для всех лиц одинаково, никакого -s: Liz played, we played, they played.\n"
            "Как писать: на -e только d (like → liked); согласная + y → ied (tidy → tidied), "
            "но гласная + y просто ed (play → played); одна гласная + одна согласная → удваиваем (stop → stopped).\n"
            "Как читать -ed: [t] после глухих (helped, liked), [d] после звонких (played), [ɪd] после t и d (visited, wanted).\n"
            "Мини-словарь:\n"
            "• visit — навещать • help — помогать • watch — смотреть • listen — слушать • dance — танцевать"
        ),
        "example": (
            "Nikita visited his granny. — Никита навестил бабушку.\n"
            "Liz tidied her room and stopped to rest. — Лиз убрала комнату и остановилась отдохнуть.\n"
            "The children helped Mum. — Дети помогли маме."
        ),
        "questions": [
            ty("play → ___ (Past Simple)", ["played"],
               "К play просто добавляем -ed: played. Перед y стоит гласная a, поэтому y не меняется.",
               ("listen → ___ (Past Simple)", ["listened"])),
            ty("like → ___ (Past Simple)", ["liked"],
               "На конце уже есть e, добавляем только d: liked.",
               ("dance → ___ (Past Simple)", ["danced"])),
            ty("tidy → ___ (Past Simple)", ["tidied"],
               "Согласная + y: y превращается в i и добавляем ed: tidied.",
               ("study → ___ (Past Simple)", ["studied"])),
            ty("stop → ___ (Past Simple)", ["stopped"],
               "Одна гласная + одна согласная: согласную удваиваем. Stopped.",
               ("plan → ___ (Past Simple)", ["planned"])),
            ch("enjoy → ___", ["enjoyed", "enjoied", "enjoyd"], 0,
               "Перед y гласная o, y остаётся: enjoyed.",
               ("stay → ___", ["stayed", "staied", "stayd"], 0)),
            ch("Liz ___ football yesterday.", ["played", "play", "plays"], 0,
               "Вчера — прошедшее время, значит play + ed: played.",
               ("Nikita ___ his granny last July.", ["visited", "visit", "visits"], 0)),
            ch("My granny ___ us in the garden yesterday.", ["helped", "help", "helps"], 0,
               "Yesterday — сигнал прошедшего времени. Помогла — helped.",
               ("Mike ___ TV after dinner yesterday.", ["watched", "watch", "watchs"], 0)),
            ch("Как читается -ed в слове visited?", ["[ɪd]", "[t]", "[d]"], 0,
               "После звуков t и d окончание читается [ɪd]: visited, wanted.",
               ("Как читается -ed в слове wanted?", ["[ɪd]", "[t]", "[d]"], 0)),
            ch("Как читается -ed в слове helped?", ["[t]", "[d]", "[ɪd]"], 0,
               "После глухого звука p читаем [t]: helped.",
               ("Как читается -ed в слове liked?", ["[t]", "[d]", "[ɪd]"], 0)),
            ty("Дневник Rotty и Moldy: «Yesterday Moldy tidyed his tree.» Перепишите предложение без ошибки.",
               forms("Yesterday Moldy tidied his tree", end="."),
               "Согласная + y: y меняем на i. Tidied!",
               ("Дневник Rotty и Moldy: «Yesterday Rotty stoped near the lake.» Перепишите предложение без ошибки.",
                forms("Yesterday Rotty stopped near the lake", end="."))),
            ch("Повторение (Unit 1): Liz and Mike ___ in the park two days ago.", ["were", "was", "are"], 0,
               "Two days ago — прошлое, Liz and Mike — они: were.",
               ("Повторение (Unit 1): I ___ at the cinema last night.", ["was", "were", "am"], 0)),
            ty("Повторение (Unit 1): Last July Mike visited his granny ___ the country. (предлог)", ["in"],
               "In the country — за городом, в деревне.",
               ("Повторение (Unit 1): Nikita danced ___ the disco at camp. (предлог)", ["at"])),
        ],
    },
    {
        "section": SECTION, "par": "2.3", "slug": "past-simple-irregular",
        "title": "Past Simple: неправильные глаголы",
        "rule": (
            "Грамматический секрет: неправильные глаголы «упрямые» — окончание -ed к ним не прибавишь. "
            "У каждого своя форма, зато она одна для всех лиц: I went, she went, they went. Учи парами!\n"
            "• go — went • come — came • see — saw • give — gave\n"
            "• say — said [sed] • run — ran • swim — swam • drive — drove\n"
            "• fly — flew [fluː] • eat — ate • drink — drank • make — made • take — took • have — had • meet — met\n"
            "Ещё лучше — запоминать блоками: went to the park, saw a giraffe, swam in the lake, flew over the sea."
        ),
        "example": (
            "Mike went to the zoo and saw a giraffe. — Майк пошёл в зоопарк и увидел жирафа.\n"
            "Elfin flew over the sea. Lucky swam to the doll.\n"
            "Mrs Read said «Hello!» and gave Liz a book."
        ),
        "questions": [
            ch("go → ___", ["went", "goed", "gone"], 0,
               "Go — неправильный глагол: went. Формы goed не бывает!",
               ("Last week the Hunters ___ to the mountains. (go)", ["went", "goed", "go"], 0)),
            ch("see → ___", ["saw", "seed", "seen"], 0,
               "See — saw [sɔː]. Seen — совсем другая форма, её учат позже.",
               ("Mike ___ a fox in the wood. (see)", ["saw", "seed", "see"], 0)),
            ch("swim → ___", ["swam", "swimmed", "swum"], 0,
               "Swim — swam. Помни пары, как в песенке: swim — swam.",
               ("Lucky ___ in the sea. (swim)", ["swam", "swimmed", "swim"], 0)),
            ch("give → ___", ["gave", "gived", "given"], 0,
               "Give — gave. Gived не существует.",
               ("Elfin ___ Liz the pearl. (give)", ["gave", "gived", "gives"], 0)),
            ty("come → ___", ["came"],
               "Come — came [keɪm]. Приходили все: I came, she came, they came.",
               ("run → ___", ["ran"])),
            ty("fly → ___", ["flew"],
               "Fly — flew [fluː]. Elfin flew over the sea.",
               ("drive → ___", ["drove"])),
            ty("say → ___ (читается [sed])", ["said"],
               "Say — said [sed]. Читается не «сайд», а [sed].",
               ("eat → ___", ["ate"])),
            ch("Dad ___ the minibus to the seaside. (drive)", ["drove", "drived", "driven"], 0,
               "Drive — drove. Dad drove the minibus.",
               ("Mum ___ us to the country last Sunday. (drive)", ["drove", "drived", "drive"], 0)),
            ch("Соберите блок: «улетел над морем»", ["flew over the sea", "fly over the sea", "flied over the sea"], 0,
               "Fly — flew. Блок целиком: flew over the sea.",
               ("Соберите блок: «побежал домой»", ["ran home", "runned home", "run homed"], 0)),
            ch("Выберите верное предложение:",
               ["Elfin went to the lake.", "Elfin goed to the lake.", "Elfin wented to the lake."], 0,
               "У go форма went. Никаких -ed.",
               ("Выберите верное предложение:",
                ["Liz saw a monster.", "Liz seed a monster.", "Liz sawed a monster."], 0)),
            ty("Дневник Rotty и Moldy: «Yesterday Rotty runned to the park.» Перепишите предложение без ошибки.",
               forms("Yesterday Rotty ran to the park", end="."),
               "Run — неправильный глагол: ran. Монстры прибавили -ed по привычке.",
               ("Дневник Rotty и Moldy: «Yesterday Moldy comed to the museum.» Перепишите предложение без ошибки.",
                forms("Yesterday Moldy came to the museum", end="."))),
            ch("Повторение (Unit 1): Two days ago Elfin ___ at the lake. Then he ___ to the wood.",
               ["was – went", "were – went", "was – goed"], 0,
               "Elfin — один (was), а go — неправильный: went.",
               ("Повторение (Unit 1): Last week Liz ___ in the country. Then she ___ home.",
                ["was – came", "were – came", "was – comed"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "2.4", "slug": "past-simple-did",
        "title": "Did и didn't: вопросы и отрицания",
        "rule": (
            "Грамматический секрет: Did — как магнит. Он забирает прошедшее время на себя, "
            "поэтому основной глагол возвращается в начальную форму. Did you go? ✔ (Did you went? ✘).\n"
            "Отрицание: didn't + глагол в начальной форме: Liz didn't ride a pony. "
            "Краткие ответы: Yes, I did. / No, I didn't.\n"
            "Мини-словарь:\n"
            "• go fishing [ˈfɪʃɪŋ] — ходить на рыбалку\n"
            "• go for a picnic [ˈpɪknɪk] — пойти на пикник\n"
            "• stay in town — остаться в городе"
        ),
        "example": (
            "Did Mike go to the zoo? — Yes, he did.\n"
            "Liz didn't ride a pony. — Лиз не каталась на пони.\n"
            "Where did Elfin find the pearl? — Где Elfin нашёл жемчужину?"
        ),
        "questions": [
            ch("Elfin ___ yesterday. (ходил на рыбалку)", ["went fishing", "went for fishing", "went to fishing"], 0,
               "После go с занятием просто -ing, без for и to: go fishing. Предлог for нужен только в go for a walk.",
               ("Liz ___ last Sunday. (ходила купаться)", ["went swimming", "went swim", "went for swimming"], 0)),
            ch("We went for a ___ in the park. (пикник)", ["picnic", "fishing", "swimming"], 0,
               "Go for a + существительное: picnic, walk, swim.",
               ("Mike went for a ___ along the river. (прогулка)", ["walk", "walking", "swimming"], 0)),
            ch("___ you go to the country last summer?", ["Did", "Do", "Were"], 0,
               "Вопрос о прошлом: Did. Were ставят перед местом или описанием, а не перед глаголом действия.",
               ("___ your parents visit the museum in June?", ["Did", "Do", "Were"], 0)),
            ch("Did Mike ___ the dinosaur museum?", ["visit", "visited", "visits"], 0,
               "Магнит! Did уже забрал прошедшее время, поэтому visit остаётся в начальной форме, без -ed.",
               ("Did Mum ___ a cake for Nikita?", ["make", "made", "makes"], 0)),
            ty("Did Elfin find the pearl? — Yes, he ___.", forms("did", end="."),
               "В кратком ответе повторяем did. Главный глагол не нужен.",
               ("Did Liz ride a pony? — Yes, she ___.", forms("did", end="."))),
            ch("Mike ___ go to the circus yesterday. (отрицание)", ["didn't", "doesn't", "wasn't"], 0,
               "Doesn't — настоящее время, wasn't — только для to be. Для действий в прошлом: didn't.",
               ("The children ___ swim in the lake. It was too cold.", ["didn't", "don't", "weren't"], 0)),
            ty("Liz played tennis. → Liz ___ tennis.", forms("didn't play", "did not play"),
               "Не didn't played! Магнит уже забрал -ed: didn't play.",
               ("Mike watched TV. → Mike ___ TV.", forms("didn't watch", "did not watch"))),
            ch("Выберите верный вопрос:", ["Did she go home?", "Did she went home?", "Does she went home?"], 0,
               "Did + начальная форма. Самая частая ошибка пятиклассников — оставить went после Did.",
               ("Выберите верный вопрос:", ["Did they eat lunch?", "Did they ate lunch?", "Were they eat lunch?"], 0)),
            ty("Дневник Rotty и Moldy: «Yesterday we didn't found the pearl.» Перепишите предложение без ошибки.",
               forms("Yesterday we didn't find the pearl", "Yesterday we did not find the pearl", end="."),
               "Монстры снова забыли про магнит. После didn't нужна начальная форма find.",
               ("Дневник Rotty и Moldy: «Moldy didn't ate the cake.» Перепишите предложение без ошибки.",
                forms("Moldy didn't eat the cake", "Moldy did not eat the cake", end="."))),
            ch("___ did Elfin go yesterday? — To the amusement park.", ["Where", "Who", "Why"], 0,
               "Ответ «в парк» — это место, значит вопрос с Where.",
               ("___ did they eat at the café? — Pizza.", ["What", "Where", "Why"], 0)),
            ty("Составьте вопрос из слов: you / did / where / go", forms("Where did you go", end="?"),
               "Порядок: вопросительное слово → did → кто → глагол. Where did you go?",
               ("Составьте вопрос из слов: what / did / eat / Liz", forms("What did Liz eat", end="?"))),
            ch("Повторение (Unit 1): Last summer my parents ___ at the seaside.", ["were", "was", "did"], 0,
               "Did тут не нужен: у to be свои формы. Parents — они, значит were.",
               ("Повторение (Unit 1): Yesterday Nikita and I ___ at the zoo.", ["were", "was", "did"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "2.5", "slug": "past-simple-wh-questions",
        "title": "What / Where / Why did…? Дневник монстров",
        "rule": (
            "Грамматический секрет: вопросительное слово идёт первым, дальше всё как обычно — магнит did, "
            "кто делал и глагол в начальной форме: Where did you go? What did Mike eat? Why did Liz run?\n"
            "Исключение: если спрашиваем о том, КТО сделал, did не нужен: Who found the pearl? — Elfin did.\n"
            "Мини-словарь:\n"
            "• where — где, куда • when — когда • why — почему • because — потому что • what — что • who — кто"
        ),
        "example": (
            "Where did Elfin go yesterday? — He went to the museum.\n"
            "Why did the Tree Monsters run? — Because they were hungry. — Потому что они были голодны.\n"
            "Who found the pearl? — Elfin found it."
        ),
        "questions": [
            ch("___ did Mike go yesterday? — To the zoo.", ["Where", "When", "Why"], 0,
               "«В зоопарк» — место, значит Where.",
               ("___ did Liz swim? — In the lake.", ["Where", "When", "Why"], 0)),
            ch("___ did you come home? — At five o'clock.", ["When", "Where", "Why"], 0,
               "Ответ про время, значит When.",
               ("___ did Nikita visit his granny? — Last July.", ["When", "Where", "Why"], 0)),
            ch("___ did the monsters run away? — Because they were afraid.", ["Why", "When", "What"], 0,
               "Because — это ответ на Why, «почему».",
               ("___ did Mum cook dinner? — Because we were hungry.", ["Why", "Who", "Where"], 0)),
            ch("Why did Mike go home? — ___", ["Because he was tired.", "To the zoo.", "On Monday."], 0,
               "На Why отвечаем причиной, начиная с because.",
               ("Why did Liz wear a hat? — ___", ["Because it was sunny.", "In the garden.", "Last week."], 0)),
            ch("What ___ Liz eat at the café?", ["did", "does", "was"], 0,
               "Вопрос о прошлом с действием — помощник did.",
               ("What ___ the children see at the zoo?", ["did", "does", "were"], 0)),
            ty("Where ___ Elfin find the pearl? (одно слово)", ["did"],
               "Where + did + кто + глагол в начальной форме.",
               ("When ___ Nikita come home? (одно слово)", ["did"])),
            ch("Выберите правильный вопрос:", ["Where did you go?", "Where did you went?", "Where you went?"], 0,
               "Магнит did забрал прошедшее время, а порядок слов вопросительный: Where did you go?",
               ("Выберите правильный вопрос:", ["What did Liz eat?", "What did Liz ate?", "What Liz ate?"], 0)),
            ty("Составьте вопрос: did / what / Mike / see / at the zoo", forms("What did Mike see at the zoo", end="?"),
               "Вопросительное слово → did → Mike → see → at the zoo.",
               ("Составьте вопрос: did / where / Nikita / swim / yesterday", forms("Where did Nikita swim yesterday", end="?"))),
            ch("Выберите вопрос: «Elfin found the pearl.» — Who ___?",
               ["found the pearl", "did find the pearl", "did found the pearl"], 0,
               "Когда Who — подлежащее (кто сделал?), did не нужен: Who found the pearl?",
               ("Выберите вопрос: «Liz saw a ghost in the castle.» — Who ___?",
                ["saw a ghost in the castle", "did see a ghost in the castle", "did saw a ghost in the castle"], 0)),
            ch("Elfin: «I went to the cinema yesterday.» Вопрос к слову yesterday: ___ did Elfin go to the cinema?",
               ["When", "Where", "What"], 0,
               "Yesterday отвечает на вопрос «когда», значит When.",
               ("Elfin: «I went to the cinema yesterday.» Вопрос к словам to the cinema: ___ did Elfin go?",
                ["Where", "When", "Why"], 0)),
            ty("Дневник Rotty и Moldy: «Why did Rotty ate the soap?» Перепишите вопрос без ошибки.",
               forms("Why did Rotty eat the soap", end="?"),
               "Опять забыли магнит: после did глагол в начальной форме — eat, а не ate.",
               ("Дневник Rotty и Moldy: «What did Moldy found in the box?» Перепишите вопрос без ошибки.",
                forms("What did Moldy find in the box", end="?"))),
            ch("Повторение (Unit 1): ___ you at home yesterday? — No, I wasn't.", ["Were", "Did", "Was"], 0,
               "С you в прошлом — were. Did не нужен.",
               ("Повторение (Unit 1): ___ Liz at the lake last Friday? — Yes, she was.", ["Was", "Were", "Did"], 0)),
        ],
    },
]
