"""English 5 (Part 2), Unit 6. In the city.

Правила пересказаны своими словами, примеры и задания составлены самостоятельно.
В каждой теме — вопрос на повторение прошлых юнитов.
"""

from .english_helpers import ch, forms, ty

# fmt: off

SECTION = "Unit 6. In the city"

TOPICS = [
    {
        "section": SECTION, "par": "6.1", "slug": "city-buildings",
        "title": "Здания в городе",
        "rule": (
            "Грамматический секрет: здание легко запомнить по тому, что в нём делают. "
            "You can send a card at the post office. You can take a book to read at the library. "
            "You can buy books in a bookshop.\n"
            "Мини-словарь:\n"
            "• a supermarket [ˈsuːpəmɑːkɪt] — супермаркет • a hospital [ˈhɒspɪt(ə)l] — больница • a post office [ˈpəʊst ɒfɪs] — почта\n"
            "• a bookshop [ˈbʊkʃɒp] — книжный магазин • a church [tʃɜːtʃ] — церковь • a museum [mjuˈziːəm] — музей\n"
            "• traffic lights [ˈtræfɪk laɪts] — светофор • a library [ˈlaɪbrəri] — библиотека • a school — школа\n"
            "• a swimming pool — бассейн • a bank [bæŋk] — банк • a theatre [ˈθɪətə] — театр • a bridge [brɪdʒ] — мост\n"
            "• a bus stop — автобусная остановка • a bus station — автовокзал • a cinema [ˈsɪnəmə] — кинотеатр • a café [ˈkæfeɪ] — кафе"
        ),
        "example": (
            "You can send a card at the post office. — Открытку можно отправить на почте.\n"
            "You can take a book to read at the library. — В библиотеке можно взять книгу почитать.\n"
            "You can buy books in a bookshop. — Книги можно купить в книжном магазине."
        ),
        "questions": [
            ch("Where can you send a card?", ["at the post office", "at the bank", "at the hospital"], 0,
               "Открытки и письма отправляют на почте: at the post office.",
               ("Where can you send a postcard to your granny?", ["at the post office", "at the church", "at the museum"], 0)),
            ch("Where can you take a book to read?", ["at the library", "at the bookshop", "at the bank"], 0,
               "В библиотеке (library) книги берут почитать, а в bookshop их покупают.",
               ("Where can you borrow a book for two weeks?", ["at the library", "at the bookshop", "at the supermarket"], 0)),
            ch("Where can you buy books?", ["in a bookshop", "in a library", "in a museum"], 0,
               "Buy — «купить», а книги продают в a bookshop (book + shop).",
               ("Where can you buy a new book for your friend's birthday?", ["in a bookshop", "in a hospital", "in a bank"], 0)),
            ch("Where can you take money from your account?", ["at the bank", "at the church", "at the theatre"], 0,
               "Деньгами занимается a bank.",
               ("Mum needs money. She goes to the ___.", ["bank", "library", "cinema"], 0)),
            ch("Where do doctors help ill people?", ["in a hospital", "in a museum", "in a supermarket"], 0,
               "Больных лечат в a hospital.",
               ("Where do doctors and nurses work?", ["in a hospital", "in a school", "in a post office"], 0)),
            ch("Where can you see old things and pictures?", ["in a museum", "in a bank", "on a bridge"], 0,
               "В a museum [mjuˈziːəm] смотрят картины и старинные вещи.",
               ("Where can you see old things and dinosaurs?", ["in a museum", "in a supermarket", "at a bus stop"], 0)),
            ch("traffic lights — это:", ["светофор", "остановка", "мост"], 0,
               "Traffic lights — «огни движения», то есть светофор. Слово lights во множественном числе!",
               ("bridge — это:", ["мост", "дорога", "светофор"], 0)),
            ch("Where do we wait for a bus?", ["at the bus stop", "in the bus stop", "on the bus stop"], 0,
               "Остановка — «точка», значит at the bus stop.",
               ("Where do buses start and finish their route?", ["at the bus station", "in the bus station", "on the bus station"], 0)),
            ty("Допишите блок: a swimming ___ (бассейн)", ["pool"],
               "Swimming pool — бассейн: «место для плавания».",
               ("Допишите блок: a bus ___ (остановка)", ["stop"])),
            ty("Переведите на английский: театр (одно слово)", ["theatre", "theater"],
               "Theatre [ˈθɪətə] — театр. Первый звук [θ]: язык между зубами.",
               ("Переведите на английский: библиотека (одно слово)", ["library"])),
            ty("Дневник Rotty и Moldy: «Rotty wants to buy bread. He goes to the post office.» Исправьте второе предложение (хлеб покупают в магазине).",
               forms("He goes to the supermarket", end="."),
               "Хлеб покупают в supermarket, а на почте отправляют письма.",
               ("Дневник Rotty и Moldy: «Moldy wants to take a book to read. He goes to the bank.» Исправьте второе предложение.",
                forms("He goes to the library", "He goes to the bookshop", end="."))),
            ch("Повторение (Unit 4): Mike goes to the cinema ___ Sunday.", ["on", "in", "at"], 0,
               "День недели — on: on Sunday.",
               ("Повторение (Unit 4): Liz goes to the library ___ the morning.", ["in", "on", "at"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "6.2", "slug": "prepositions-of-place",
        "title": "Предлоги места",
        "rule": (
            "Грамматический секрет: представь, что показываешь рукой на улице. "
            "next to — рядом (бок о бок), opposite — напротив (через дорогу), between — между двумя, "
            "behind — позади, in front of — перед (спереди).\n"
            "Between всегда про ДВА предмета: between the bank and the café.\n"
            "Мини-словарь:\n"
            "• next to [nekst tuː] — рядом с • opposite [ˈɒpəzɪt] — напротив • between [bɪˈtwiːn] — между\n"
            "• behind [bɪˈhaɪnd] — позади • in front of [ɪn ˈfrʌnt əv] — перед"
        ),
        "example": (
            "The library is next to the museum. — Библиотека рядом с музеем.\n"
            "The bank is opposite the post office. — Банк напротив почты.\n"
            "The café is between the cinema and the bank. — Кафе между кинотеатром и банком."
        ),
        "questions": [
            ch("next to значит:", ["рядом с", "напротив", "между"], 0,
               "Next to — «рядом, бок о бок». Напротив — opposite.",
               ("The bank is next to the museum. Next to значит:", ["рядом с", "позади", "перед"], 0)),
            ch("opposite значит:", ["напротив", "позади", "перед"], 0,
               "Opposite — по другую сторону улицы, прямо напротив.",
               ("The school is opposite the park. Opposite значит:", ["напротив", "рядом", "между"], 0)),
            ch("between значит:", ["между", "рядом", "позади"], 0,
               "Between — между двумя предметами.",
               ("Liz sits between Mike and Elfin. Between значит:", ["между", "перед", "напротив"], 0)),
            ch("Подряд стоят: bank, café, cinema. Where is the café?", ["between the bank and the cinema", "opposite the bank", "behind the cinema"], 0,
               "Кафе стоит посередине, значит между двумя соседями: between … and ….",
               ("Подряд стоят: library, school, museum. Where is the school?", ["between the library and the museum", "opposite the library", "behind the museum"], 0)),
            ch("The post office is on one side of the street. The bank is on the other side. The bank is ___ the post office.", ["opposite", "next to", "between"], 0,
               "Банк и почта на разных сторонах улицы друг против друга — opposite.",
               ("The cinema is on the other side of the road from the café. The cinema is ___ the café.", ["opposite", "next to", "behind"], 0)),
            ch("The bank and the library stand side by side. The bank is ___ the library.", ["next to", "opposite", "between"], 0,
               "Стоят бок о бок на одной стороне — next to.",
               ("The café and the cinema stand side by side. The café is ___ the cinema.", ["next to", "opposite", "between"], 0)),
            ch("The park is at the back of the school. The park is ___ the school.", ["behind", "in front of", "between"], 0,
               "Если предмет за спиной здания, то он позади — behind.",
               ("The garden is at the back of the museum. The garden is ___ the museum.", ["behind", "in front of", "opposite"], 0)),
            ch("The bus stop is at the front of the cinema. The bus stop is ___ the cinema.", ["in front of", "behind", "between"], 0,
               "Спереди здания — in front of. Не забудь of в конце.",
               ("A car stands at the front of the bank. The car is ___ the bank.", ["in front of", "behind", "between"], 0)),
            ch("Выберите верное предложение:", ["The café is between the bank and the cinema.", "The café is between the bank.", "The café is between the bank, the cinema."], 0,
               "Between требует двух предметов, связанных словом and.",
               ("Выберите верное предложение:", ["The park is between the school and the library.", "The park is between the school.", "The park is between the school or the library."], 0)),
            ty("Допишите: The post office is ___ to the bank. (рядом)", ["next"],
               "Next to — рядом. Не забудь to!",
               ("Допишите: The school is ___ the park. (напротив)", ["opposite"])),
            ty("Дневник Rotty и Moldy: «The library is in front the museum.» Перепишите предложение без ошибки.",
               forms("The library is in front of the museum", end="."),
               "Монстры потеряли слово of: in front OF.",
               ("Дневник Rotty и Moldy: «The park is next the bank.» Перепишите предложение без ошибки.",
                forms("The park is next to the bank", end="."))),
            ch("Повторение (Unit 4): The museum is open ___ Monday.", ["on", "in", "at"], 0,
               "День недели — on: on Monday.",
               ("Повторение (Unit 4): The library opens ___ 9 o'clock.", ["at", "on", "in"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "6.3", "slug": "directions",
        "title": "Как пройти? Маршруты по городу",
        "rule": (
            "Грамматический секрет: маршрут — это цепочка команд. Глагол в начальной форме, без to и без -s: "
            "Go straight ahead. Turn left. Cross the street.\n"
            "go past — мимо, go along — вдоль, go over — через (мост).\n"
            "Вежливо спросить дорогу: Excuse me, how do I get to the nearest bank? / Can you tell me the way to the library? "
            "— Thank you! — You're welcome!\n"
            "Мини-словарь: straight ahead [streɪt əˈhed] — прямо • turn left / right — повернуть налево / направо • "
            "cross [krɒs] the street — перейти улицу • go past [pɑːst] — пройти мимо • go along [əˈlɒŋ] — идти вдоль • "
            "go over [ˈəʊvə] — перейти (мост) • the nearest [ˈnɪərɪst] — ближайший"
        ),
        "example": (
            "Excuse me, how do I get to the bank? — Go straight ahead, turn left and cross the street.\n"
            "Go past the park and go over the bridge.\n"
            "Thank you! — You're welcome!"
        ),
        "questions": [
            ch("turn left значит:", ["повернуть налево", "повернуть направо", "идти прямо"], 0,
               "Left — налево, right — направо.",
               ("turn right значит:", ["повернуть направо", "повернуть налево", "остановиться"], 0)),
            ch("go straight ahead значит:", ["идти прямо", "вернуться", "остановиться"], 0,
               "Straight ahead — «прямо вперёд».",
               ("Go straight ahead for two minutes. Go straight ahead значит:", ["идти прямо", "повернуть", "бежать"], 0)),
            ch("cross the street значит:", ["перейти улицу", "идти вдоль улицы", "идти мимо улицы"], 0,
               "Cross — пересечь, перейти.",
               ("Cross the street at the traffic lights. Cross значит:", ["перейти", "идти вдоль", "обойти"], 0)),
            ch("go past the park значит:", ["пройти мимо парка", "пройти через парк", "войти в парк"], 0,
               "Past — «мимо»: идём дальше, не заходя.",
               ("go over the bridge значит:", ["перейти мост", "пройти под мостом", "остановиться у моста"], 0)),
            ch("go along the street значит:", ["идти вдоль улицы", "пересечь улицу", "повернуть на улицу"], 0,
               "Along — «вдоль, по»: идём рядом с рекой или по улице, не пересекая её.",
               ("Go along the river. Go along значит:", ["идти вдоль", "перейти", "идти мимо"], 0)),
            ch("Выберите вежливый вопрос:", ["Excuse me, how do I get to the bank?", "Where bank?", "Bank is where, you?"], 0,
               "Вежливо начинаем с Excuse me и задаём полный вопрос.",
               ("Выберите вежливый вопрос:", ["Can you tell me the way to the library?", "Library where is you?", "Tell library!"], 0)),
            ch("___ left at the traffic lights.", ["Turn", "Turns", "Turning"], 0,
               "Команда — глагол в начальной форме: Turn left. Без -s и без -ing.",
               ("___ straight ahead.", ["Go", "Goes", "Going"], 0)),
            ch("Go ___ the bridge to the other side.", ["over", "past", "along"], 0,
               "Через мост — over. Past значит «мимо».",
               ("Go ___ the supermarket and you will see the bank.", ["past", "over", "along"], 0)),
            ch("Walk ___ the river to the lake.", ["along", "over", "past"], 0,
               "Идём вдоль реки, не переходя на другой берег — along.",
               ("Walk ___ this road to the cinema.", ["along", "over", "past"], 0)),
            ty("Допишите: Turn ___ at the bank. (направо)", ["right"],
               "Right [raɪt] — направо (и ещё «правильный»).",
               ("Допишите: Turn ___ at the church. (налево)", ["left"])),
            ty("Дневник Rotty и Moldy: «Goes straight ahead and turns left.» Перепишите команду без ошибки.",
               forms("Go straight ahead and turn left", end="."),
               "Команда — глагол в начальной форме: Go и turn без -s.",
               ("Дневник Rotty и Moldy: «Cross the street and goes past the park.» Перепишите команду без ошибки.",
                forms("Cross the street and go past the park", end="."))),
            ch("Повторение (Unit 2): Where ___ you go yesterday? — To the museum.", ["did", "do", "were"], 0,
               "Вопрос о прошлом с действием: did.",
               ("Повторение (Unit 2): What ___ Mike see in the city?", ["did", "does", "was"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "6.4", "slug": "must-mustnt",
        "title": "must / mustn't: правила на дороге",
        "rule": (
            "Грамматический секрет: must — «обязательно, это правило»: You must stop at the red light. "
            "Mustn't — «строго нельзя»: You mustn't cross the street when the light is red.\n"
            "После must / mustn't глагол БЕЗ to и без -s: He must wait (не must to wait, не must waits).\n"
            "Mustn't — это запрет, а не «не нужно». Сравни: should — совет, must — правило.\n"
            "Мини-словарь: traffic lights — светофор (red — красный, yellow — жёлтый, green — зелёный) • wait [weɪt] — ждать • "
            "look both ways [bəʊθ weɪz] — посмотреть в обе стороны"
        ),
        "example": (
            "You must stop at the traffic lights when they are red. — Ты должен остановиться, когда красный.\n"
            "You mustn't cross the street when the light is red. — Нельзя переходить на красный.\n"
            "You must look left and right before you cross."
        ),
        "questions": [
            ch("must значит:", ["должен (обязательно)", "может", "не хочет"], 0,
               "Must — «обязан, надо». Это правило, а не просьба.",
               ("Cars must stop at the red light. Must значит:", ["должны (обязаны)", "могут", "не хотят"], 0)),
            ch("mustn't значит:", ["нельзя (запрещено)", "не нужно", "можно"], 0,
               "Mustn't — строгий запрет.",
               ("You mustn't run across the road. Mustn't значит:", ["нельзя", "можно", "не любишь"], 0)),
            ch("When the light is red, you ___ cross the street.", ["mustn't", "must", "should"], 0,
               "На красный свет переходить нельзя — запрет: mustn't.",
               ("When the light is red, cars ___ stop.", ["must", "mustn't", "shouldn't"], 0)),
            ch("You ___ stop at the red light.", ["must", "mustn't", "musts"], 0,
               "Это правило: must stop. Формы musts не бывает: must не меняется.",
               ("Pupils ___ wait for the green light.", ["must", "mustn't", "musts"], 0)),
            ch("You must ___ left and right before you cross.", ["look", "looks", "to look"], 0,
               "После must глагол без to и без -s: must look.",
               ("He must ___ for the green light.", ["wait", "waits", "to wait"], 0)),
            ch("Выберите верное предложение:", ["You mustn't run in the street.", "You mustn't to run in the street.", "You don't must run in the street."], 0,
               "После mustn't — глагол без to. Don't must не говорят: у must свои отрицания.",
               ("Выберите верное предложение:", ["Pupils mustn't shout in the library.", "Pupils mustn't to shout in the library.", "Pupils don't must shout in the library."], 0)),
            ch("Какое предложение — запрет?", ["You mustn't cross on red.", "You must cross on red.", "You should cross on red."], 0,
               "Запрет (нельзя!) выражает mustn't. Must — обязанность, should — совет.",
               ("Какое предложение — запрет?", ["You mustn't play on the road.", "You must play on the road.", "You should play on the road."], 0)),
            ch("Какое предложение — обязанность?", ["You must look both ways.", "You mustn't look both ways.", "You mustn't to look."], 0,
               "Обязанность — must без not.",
               ("Какое предложение — обязанность?", ["You must hold your mum's hand.", "You mustn't hold your mum's hand.", "You must to hold your mum's hand."], 0)),
            ch("Чем отличаются should и must?", ["Should — совет, must — правило.", "Они одинаковые.", "Must — совет, should — запрет."], 0,
               "Should — мягкий совет, must — строгое правило.",
               ("Правило или совет? «You should eat fruit.»", ["совет", "строгое правило", "запрет"], 0)),
            ty("Допишите (must / mustn't): You ___ cross the street when the light is red.", forms("mustn't", "must not"),
               "На красный нельзя: mustn't (must not).",
               ("Допишите (must / mustn't): You ___ stop at the red light.", ["must"])),
            ty("Дневник Rotty и Moldy: «You mustn't to run in the street.» Перепишите предложение без ошибки.",
               forms("You mustn't run in the street", "You must not run in the street", end="."),
               "После mustn't предлог to не нужен: mustn't run.",
               ("Дневник Rotty и Moldy: «We must stops at the red light.» Перепишите предложение без ошибки.",
                forms("We must stop at the red light", end="."))),
            ch("Повторение (5.5): You've got a headache. You ___ stay in bed. (совет)", ["should", "mustn't", "shoulds"], 0,
               "Это совет, а не правило: should stay.",
               ("Повторение (5.5): You've got a sore throat. You ___ eat much ice cream. (совет не есть)", ["shouldn't", "should", "must"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "6.5", "slug": "unit-5-6-review",
        "title": "Итог Unit 5–6: город, правила, здоровье",
        "rule": (
            "Грамматический секрет-шпаргалка:\n"
            "• маршрут: go straight ahead, turn left, cross the street, go past / along / over\n"
            "• место: next to, opposite, between, behind, in front of\n"
            "• правила: must / mustn't (без to)\n"
            "• советы: should / shouldn't\n"
            "• еда: some / any, a lot of / many / much\n"
            "• болезни: a headache, a stomach ache, toothache (без артикля)\n"
            "Мини-словарь: a street — улица • a road — дорога • a corner — угол"
        ),
        "example": (
            "Excuse me, how do I get to the bank? — Go straight ahead and turn left. The bank is next to the post office.\n"
            "You mustn't cross the street when the light is red.\n"
            "You shouldn't eat many crisps."
        ),
        "questions": [
            ch("Go ___ the bridge. (через мост)", ["over", "along", "past"], 0,
               "Перейти на другую сторону через мост — это over the bridge.",
               ("Go ___ the church. (мимо церкви)", ["past", "over", "along"], 0)),
            ch("The bank is on the other side of the street from the library. It is ___ the library.", ["opposite", "behind", "between"], 0,
               "На другой стороне улицы — opposite.",
               ("The school is on the other side of the street from the park. It is ___ the park.", ["opposite", "next to", "behind"], 0)),
            ch("The café stands between two buildings. It is ___ the bank and the cinema.", ["between", "opposite", "behind"], 0,
               "Между двумя — between … and ….",
               ("Liz is ___ Mike and Elfin.", ["between", "opposite", "behind"], 0)),
            ch("You ___ eat many crisps. (совет: не стоит)", ["shouldn't", "must", "should"], 0,
               "Совет «не стоит» — shouldn't.",
               ("You ___ eat much ice cream. (совет: не стоит)", ["shouldn't", "must", "should"], 0)),
            ch("How ___ sweets are in the box?", ["many", "much", "a lot of"], 0,
               "Sweets считаются: How many.",
               ("How ___ milk is in the fridge?", ["much", "many", "a lot of"], 0)),
            ch("Is there ___ juice in the glass?", ["any", "some", "a"], 0,
               "В вопросах после Is there… используем any, а не some.",
               ("There aren't ___ biscuits left.", ["any", "some", "a"], 0)),
            ch("I've got ___ headache.", ["a", "an", "the"], 0,
               "Headache — с артиклем a (в отличие от toothache).",
               ("I've got ___ toothache.", ["—", "a", "the"], 0)),
            ch("Выберите верное предложение:", ["You must stop at the red light.", "You must to stop at the red light.", "You musts stop at the red light."], 0,
               "После must глагол без to и без -s.",
               ("Выберите верное предложение:", ["He mustn't run across the road.", "He mustn't to run across the road.", "He mustn't runs across the road."], 0)),
            ty("Составьте команду из слов: straight / Go / ahead", forms("Go straight ahead", end="."),
               "Порядок команды: Go → straight → ahead.",
               ("Составьте команду из слов: left / Turn / at the bank", forms("Turn left at the bank", end="."))),
            ty("Допишите (hurt / hurts): My teeth ___.", ["hurt"],
               "Teeth — много, поэтому hurt без -s.",
               ("Допишите (hurt / hurts): My arm ___.", ["hurts"])),
            ty("Дневник Rotty и Moldy: «Rotty ate much crisps and now his stomach hurt.» Исправьте обе ошибки.",
               forms("Rotty ate a lot of crisps and now his stomach hurts", end="."),
               "Две ловушки: в утверждении вместо much нужно a lot of, а stomach — одна часть тела, поэтому hurts.",
               ("Дневник Rotty и Moldy: «Moldy drank much juice and now his teeth hurts.» Исправьте обе ошибки.",
                forms("Moldy drank a lot of juice and now his teeth hurt", end="."))),
            ch("Повторение (Unit 2–3): Yesterday Liz ___ to the hospital. She had a temperature. (go)", ["went", "goed", "gone"], 0,
               "Go — неправильный глагол: went.",
               ("Повторение (Unit 3): Mike loves cartoons. He watches ___ every day.", ["them", "it", "they"], 0)),
        ],
    },
]
