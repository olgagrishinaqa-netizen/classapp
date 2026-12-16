"""English 5 (Part 2), Unit 5. Be healthy!

Правила пересказаны своими словами, примеры и задания составлены самостоятельно.
В каждой теме — вопрос на повторение прошлых юнитов.
"""

from .english_helpers import ch, forms, ty

# fmt: off

SECTION = "Unit 5. Be healthy!"

TOPICS = [
    {
        "section": SECTION, "par": "5.1", "slug": "food-meals",
        "title": "Еда и приёмы пищи",
        "rule": (
            "Грамматический секрет: еду учим блоками — a roll with butter, bacon and eggs, cereal with milk. "
            "Приёмы пищи — БЕЗ артикля: have breakfast, have lunch, have dinner.\n"
            "Вежливое предложение: Would you like some cereal? — Yes, please. / No, thank you. "
            "(Would you like — вежливее, чем Do you want.)\n"
            "Мини-словарь:\n"
            "• cereal [ˈsɪəriəl] — хлопья • toast [təʊst] — тост • honey [ˈhʌni] — мёд • a roll [rəʊl] — булочка\n"
            "• bacon and eggs [ˈbeɪkən] — яичница с беконом • sugar [ˈʃʊɡə] — сахар • a biscuit [ˈbɪskɪt] — печенье\n"
            "• pasta [ˈpæstə] — макароны • butter [ˈbʌtə] — масло • crisps — чипсы • rice [raɪs] — рис\n"
            "• vegetables [ˈvedʒtəb(ə)lz] — овощи • fruit [fruːt] — фрукты\n"
            "• tasty [ˈteɪsti] — вкусный • delicious [dɪˈlɪʃəs] — очень вкусный • healthy [ˈhelθi] — полезный"
        ),
        "example": (
            "Liz has cereal with milk for breakfast. — На завтрак Лиз ест хлопья с молоком.\n"
            "Would you like some toast? — Yes, please. — Хотите тост? — Да, пожалуйста.\n"
            "Vegetables are healthy. Crisps are tasty, but not healthy."
        ),
        "questions": [
            ch("cereal значит:", ["хлопья", "сахар", "мёд"], 0,
               "Cereal [ˈsɪəriəl] — хлопья для завтрака. Сахар — sugar, мёд — honey.",
               ("Mike eats cereal with milk. Слово cereal значит:", ["хлопья", "рис", "масло"], 0)),
            ch("a roll — это:", ["булочка", "рис", "масло"], 0,
               "A roll [rəʊl] — булочка. Рис — rice, масло — butter.",
               ("Nikita buys a roll in the bakery. Слово roll значит:", ["булочка", "печенье", "тост"], 0)),
            ch("Какая еда полезная?", ["vegetables", "crisps", "sugar"], 0,
               "Vegetables — овощи, они healthy. Crisps и sugar вкусные, но не самые полезные.",
               ("Какая еда полезная?", ["fruit", "biscuits", "crisps"], 0)),
            ch("delicious значит:", ["очень вкусный", "полезный", "сладкий"], 0,
               "Delicious [dɪˈlɪʃəs] — «объедение», вкуснее, чем tasty. Полезный — healthy.",
               ("The pizza is delicious! Слово delicious значит:", ["очень вкусный", "горячий", "дорогой"], 0)),
            ch("Would you like some cereal? Вежливый отказ:", ["No, thank you.", "No, I don't.", "I don't like."], 0,
               "Вежливо отказываем так: No, thank you. Фраза No, I don't — это ответ на Do you…?, а не на Would you like…?",
               ("Would you like a roll? Вежливое согласие:", ["Yes, please.", "Yes, I do.", "Give me."], 0)),
            ch("Выберите вежливый вопрос:", ["Would you like some honey?", "Give me honey!", "Honey you want?"], 0,
               "Would you like…? — вежливое предложение. Порядок слов: Would → you → like → some.",
               ("Выберите вежливый вопрос:", ["Would you like a biscuit?", "Biscuit you want?", "I give biscuit."], 0)),
            ch("We have ___ at eight o'clock. (завтрак)", ["breakfast", "a breakfast", "the breakfast"], 0,
               "Приёмы пищи — без артикля: have breakfast, have lunch, have dinner.",
               ("Elfin has ___ at one o'clock. (обед)", ["lunch", "a lunch", "the lunch"], 0)),
            ty("Переведите на английский: мёд (одно слово)", ["honey"],
               "Honey [ˈhʌni] — мёд. Пишется не «hunny».",
               ("Переведите на английский: масло (сливочное, одно слово)", ["butter"])),
            ty("Допишите блок: ___ and eggs (бекон)", ["bacon"],
               "Bacon and eggs — любимый британский завтрак: яичница с беконом.",
               ("Допишите блок: bacon and ___ (яйца)", ["eggs"])),
            ch("Что лишнее?", ["toast", "honey", "hospital", "rice"], 2,
               "Toast, honey, rice — еда. Hospital — больница.",
               ("Что лишнее?", ["pasta", "butter", "bridge", "sugar"], 2)),
            ty("Дневник Rotty и Moldy: «Rotty has a breakfast at eight o'clock.» Перепишите предложение без ошибки.",
               forms("Rotty has breakfast at eight o'clock", "Rotty has breakfast at 8 o'clock", end="."),
               "Монстры поставили лишний артикль. Приёмы пищи (breakfast, lunch, dinner) идут без a и без the.",
               ("Дневник Rotty и Moldy: «Moldy has the dinner at six.» Перепишите предложение без ошибки.",
                forms("Moldy has dinner at six", "Moldy has dinner at 6", end="."))),
            ch("Повторение (Unit 1–4): Yesterday Mike ___ cereal for breakfast. (eat)", ["ate", "eated", "eats"], 0,
               "Eat — неправильный глагол: ate. Yesterday подсказывает прошедшее время.",
               ("Повторение (Unit 1–4): Last Sunday Liz ___ pasta for lunch. (have)", ["had", "haved", "has"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "5.2", "slug": "countable-uncountable",
        "title": "Исчисляемые и неисчисляемые: some / any",
        "rule": (
            "Грамматический секрет: одни продукты считают «штуками» (an apple, two apples) — это исчисляемые. "
            "Другие насыпают или наливают (milk, rice, butter) — неисчисляемые: без a / an и без -s, без чисел.\n"
            "Ловушка: toast и fruit — тоже неисчисляемые! Говорим some fruit, two pieces of toast (а не a toast, fruits).\n"
            "some — в утверждениях: There's some jam. There are some sweets.\n"
            "any — в вопросах и отрицаниях: Is there any milk? There aren't any apples. "
            "Короче: There are no apples (no = not any).\n"
            "Мини-словарь: a piece of toast — кусочек тоста • a glass of milk — стакан молока • jam — джем • sweets — конфеты"
        ),
        "example": (
            "There's some jam on the table. There are some sweets in the box.\n"
            "Is there any milk? — No, there isn't any milk. — Молока нет.\n"
            "There are no apples. = There aren't any apples."
        ),
        "questions": [
            ch("Какое слово НЕисчисляемое (его не считают штуками)?", ["milk", "apple", "sweet"], 0,
               "Milk — молоко, его наливают, а не считают. Apples и sweets можно посчитать: two apples.",
               ("Какое слово НЕисчисляемое?", ["rice", "egg", "roll"], 0)),
            ch("toast — это слово:", ["неисчисляемое: some toast", "исчисляемое: a toast", "исчисляемое: two toasts"], 0,
               "Toast — ловушка! Оно неисчисляемое: some toast. Считаем кусочками: a piece of toast.",
               ("fruit — это слово:", ["неисчисляемое: some fruit", "исчисляемое: a fruit", "исчисляемое: three fruits"], 0)),
            ch("Как сказать «два тоста»?", ["two pieces of toast", "two toasts", "two a toast"], 0,
               "Неисчисляемое слово считаем кусочками: two pieces of toast. Форма toasts в школьном английском не нужна.",
               ("Как сказать «два стакана молока»?", ["two glasses of milk", "two milks", "two milk glass"], 0)),
            ch("Mum buys ___ fruit every day.", ["some", "a", "an"], 0,
               "Fruit неисчисляемое, поэтому a / an нельзя. В утверждении используем some.",
               ("Granny has ___ jam in the cupboard.", ["some", "a", "an"], 0)),
            ch("There are ___ sweets in the box. (утверждение)", ["some", "any", "a"], 0,
               "В утверждении — some: There are some sweets. Any нужен в вопросе и отрицании.",
               ("There is ___ butter on the plate. (утверждение)", ["some", "any", "an"], 0)),
            ch("Is there ___ milk in the fridge? (вопрос)", ["any", "some", "a"], 0,
               "В вопросе — any: Is there any milk? Some здесь не используем.",
               ("Are there ___ apples on the table? (вопрос)", ["any", "some", "a"], 0)),
            ch("There aren't ___ apples in the bag. (отрицание)", ["any", "some", "an"], 0,
               "В отрицании — any: There aren't any apples.",
               ("There isn't ___ juice in the glass. (отрицание)", ["any", "some", "a"], 0)),
            ch("There are no apples. Это то же самое, что:", ["There aren't any apples.", "There aren't no apples.", "There are any apples."], 0,
               "No — это «not any». Две частицы подряд (aren't no) не ставим.",
               ("There is no sugar. Это то же самое, что:", ["There isn't any sugar.", "There isn't no sugar.", "There is any sugar."], 0)),
            ty("Допишите: There's ___ jam on the table. (some / any)", ["some"],
               "Утверждение — some: There's some jam.",
               ("Допишите: Is there ___ cereal? (some / any)", ["any"])),
            ch("Выберите верное предложение:", ["There isn't any bread.", "There isn't some bread.", "There aren't any bread."], 0,
               "Отрицание — any. Bread неисчисляемое, поэтому isn't (а не aren't).",
               ("Выберите верное предложение:", ["Is there any honey?", "Is there some honey?", "Are there any honey?"], 0)),
            ty("Дневник Rotty и Moldy: «Rotty has a toast for breakfast.» Перепишите предложение без ошибки.",
               forms("Rotty has toast for breakfast", "Rotty has some toast for breakfast", "Rotty has a piece of toast for breakfast", end="."),
               "Toast неисчисляемое, поэтому a toast нельзя. Нужно просто toast, some toast или a piece of toast.",
               ("Дневник Rotty и Moldy: «Moldy likes fruits.» Перепишите предложение без ошибки.",
                forms("Moldy likes fruit", end="."))),
            ch("Повторение (Unit 4): Easter is ___ spring.", ["in", "on", "at"], 0,
               "Время года — in: in spring.",
               ("Повторение (Unit 4): Women's Day is ___ 8th March.", ["on", "in", "at"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "5.3", "slug": "a-lot-of-much-many",
        "title": "a lot of / much / many",
        "rule": (
            "Грамматический секрет: «много» бывает трёх видов. В утверждении всегда a lot of: I eat a lot of vegetables.\n"
            "В вопросах и отрицаниях: many — для того, что можно посчитать (How many apples?), "
            "much — для того, что нельзя посчитать (How much juice?).\n"
            "Мы не должны есть много чипсов: We shouldn't eat many crisps or much ice cream. (shouldn't — «не стоит»)\n"
            "Ловушка: much в утверждении почти не используем — вместо I eat much crisps говорим I eat a lot of crisps.\n"
            "Мини-словарь: a lot of [ə lɒt əv] — много • ice cream [ˌaɪs ˈkriːm] — мороженое • juice [dʒuːs] — сок"
        ),
        "example": (
            "I eat a lot of vegetables. — Я ем много овощей.\n"
            "How many apples are there? — Seven. / How much juice is there? — A lot.\n"
            "You shouldn't eat many crisps or much ice cream."
        ),
        "questions": [
            ch("Какое слово можно посчитать?", ["apples", "juice", "rice"], 0,
               "Apples — яблоки, их можно посчитать: one apple, two apples. Juice и rice считать нельзя.",
               ("Какое слово можно посчитать?", ["sweets", "milk", "sugar"], 0)),
            ch("Какое слово НЕЛЬЗЯ посчитать?", ["juice", "apple", "biscuit"], 0,
               "Juice — сок, его наливают. Два сока мы не считаем (только two glasses of juice).",
               ("Какое слово НЕЛЬЗЯ посчитать?", ["ice cream", "roll", "egg"], 0)),
            ch("I eat ___ vegetables every day. (утверждение)", ["a lot of", "much", "many"], 0,
               "В утверждении всегда a lot of. Much и many чаще нужны в вопросах и отрицаниях.",
               ("Liz drinks ___ juice in summer. (утверждение)", ["a lot of", "much", "many"], 0)),
            ch("How ___ apples are there?", ["many", "much", "a lot of"], 0,
               "Apples считаются, поэтому в вопросе How many. A lot of в вопросе не используем.",
               ("How ___ sweets are in the box?", ["many", "much", "a lot of"], 0)),
            ch("How ___ juice is there?", ["much", "many", "a lot of"], 0,
               "Juice не считается, поэтому How much: How much juice?",
               ("How ___ milk do you drink?", ["much", "many", "a lot of"], 0)),
            ch("We shouldn't eat ___ crisps. (посчитать можно)", ["many", "much", "a lot"], 0,
               "Crisps — чипсы (штуками), а в отрицании для исчисляемых нужно many.",
               ("You shouldn't eat ___ biscuits.", ["many", "much", "a lot"], 0)),
            ch("We shouldn't eat ___ ice cream. (посчитать нельзя)", ["much", "many", "a lot"], 0,
               "Ice cream не считается, поэтому much: shouldn't eat much ice cream.",
               ("Mike shouldn't eat ___ sugar.", ["much", "many", "a lot"], 0)),
            ch("Выберите верное предложение:", ["There aren't many apples.", "There aren't much apples.", "There isn't many apples."], 0,
               "Apples — много штук, поэтому many и глагол aren't.",
               ("Выберите верное предложение:", ["There isn't much milk.", "There isn't many milk.", "There aren't much milk."], 0)),
            ty("Допишите (much / many): How ___ eggs do you want?", ["many"],
               "Eggs — яйца, считаются штуками: How many eggs?",
               ("Допишите (much / many): How ___ rice do you want?", ["much"])),
            ty("Допишите блок: a ___ of vegetables (много)", ["lot"],
               "A lot of — готовый блок «много». Запоминай целиком: a lot of.",
               ("Допишите блок: a lot ___ juice (много)", ["of"])),
            ty("Дневник Rotty и Moldy: «Rotty eats much crisps every day.» Перепишите предложение без ошибки.",
               forms("Rotty eats a lot of crisps every day", end="."),
               "В утверждении вместо much нужен блок a lot of. Монстры, видимо, любят чипсы!",
               ("Дневник Rotty и Moldy: «Moldy drinks much juice every day.» Перепишите предложение без ошибки.",
                forms("Moldy drinks a lot of juice every day", end="."))),
            ch("Повторение (Unit 3): These apples are tasty. I like ___.", ["them", "it", "they"], 0,
               "Apples — много, после глагола like нужна форма them.",
               ("Повторение (Unit 3): This pasta is delicious. Mum cooks ___ every Sunday.", ["it", "them", "they"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "5.4", "slug": "body-parts",
        "title": "Части тела, teeth, feet и hurt",
        "rule": (
            "Грамматический секрет: части тела — как карта сверху вниз: head → face → hair, eyes, ears, nose, mouth → neck → shoulder → "
            "back → arm → elbow → hand → finger → stomach → leg → knee → foot → toe.\n"
            "Много — обычно -s (eyes, ears, arms), но есть два «неправильных»: tooth → teeth, foot → feet.\n"
            "Боль: hurt. Одна часть — hurts: My leg hurts. Много частей — hurt без -s: My eyes hurt.\n"
            "Мини-словарь:\n"
            "• head [hed] — голова • face [feɪs] — лицо • hair [heə] — волосы • eye [aɪ] — глаз • ear [ɪə] — ухо\n"
            "• nose [nəʊz] — нос • mouth [maʊθ] — рот • neck [nek] — шея • shoulder [ˈʃəʊldə] — плечо • back [bæk] — спина\n"
            "• arm [ɑːm] — рука • elbow [ˈelbəʊ] — локоть • hand [hænd] — кисть • finger [ˈfɪŋɡə] — палец\n"
            "• stomach [ˈstʌmək] — живот • leg [leg] — нога • knee [niː] — колено • foot [fʊt] — ступня • toe [təʊ] — палец ноги"
        ),
        "example": (
            "My leg hurts. — У меня болит нога.\n"
            "My eyes hurt. — У меня болят глаза.\n"
            "I brush my teeth twice a day. — Я чищу зубы два раза в день."
        ),
        "questions": [
            ch("knee — это:", ["колено", "локоть", "плечо"], 0,
               "Knee [niː] — колено. Буква k не читается. Локоть — elbow.",
               ("elbow — это:", ["локоть", "колено", "палец"], 0)),
            ch("stomach — это:", ["живот, желудок", "спина", "шея"], 0,
               "Stomach [ˈstʌmək] — живот. Читается необычно: ch звучит как [k].",
               ("neck — это:", ["шея", "спина", "плечо"], 0)),
            ch("Что у нас на руке?", ["fingers", "toes", "knees"], 0,
               "Fingers — пальцы на руках, toes — пальцы на ногах.",
               ("Что у нас на ноге?", ["toes", "fingers", "elbows"], 0)),
            ch("tooth во множественном числе:", ["teeth", "tooths", "teeths"], 0,
               "Tooth — исключение: tooth → teeth. Просто -s добавлять нельзя.",
               ("foot во множественном числе:", ["feet", "foots", "feets"], 0)),
            ch("Mike brushes his ___ every morning. (зубы)", ["teeth", "tooths", "tooth"], 0,
               "Зубов много, поэтому teeth. Форма tooth — только для одного зуба.",
               ("Liz has got two small ___. (ступни)", ["feet", "foots", "foot"], 0)),
            ch("My leg ___.", ["hurts", "hurt", "hurting"], 0,
               "Leg — одна нога (it), поэтому hurts с -s.",
               ("Mike's back ___.", ["hurts", "hurt", "hurting"], 0)),
            ch("My eyes ___.", ["hurt", "hurts", "hurting"], 0,
               "Eyes — много (they), поэтому hurt без -s.",
               ("Liz's feet ___.", ["hurt", "hurts", "hurting"], 0)),
            ch("Выберите верное предложение:", ["My ears hurt.", "My ears hurts.", "My ear hurt."], 0,
               "Ears — много, поэтому hurt без -s.",
               ("Выберите верное предложение:", ["My knee hurts.", "My knee hurt.", "My knees hurts."], 0)),
            ty("Допишите: My ___ hurt. (зубы, одно слово)", ["teeth"],
               "Teeth — множественное число от tooth.",
               ("Допишите: His ___ hurt. (ступни, одно слово)", ["feet"])),
            ty("Переведите на английский: плечо (одно слово)", ["shoulder"],
               "Shoulder [ˈʃəʊldə] — плечо. Буква l читается, буква u в середине не пишется.",
               ("Переведите на английский: палец (на руке, одно слово)", ["finger"])),
            ty("Дневник Rotty и Moldy: «Rotty's tooths hurt.» Перепишите предложение без ошибки.",
               forms("Rotty's teeth hurt", end="."),
               "Tooth — исключение: формы tooths не бывает. Правильно teeth.",
               ("Дневник Rotty и Moldy: «Moldy's feets hurt.» Перепишите предложение без ошибки.",
                forms("Moldy's feet hurt", end="."))),
            ch("Повторение (Unit 4): Liz's birthday is ___ 12th May.", ["on", "in", "at"], 0,
               "Конкретная дата — on: on 12th May.",
               ("Повторение (Unit 4): My birthday is ___ June.", ["in", "on", "at"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "5.5", "slug": "illness-should",
        "title": "Болезни и советы: should / shouldn't",
        "rule": (
            "Грамматический секрет: should — «совет доктора»: You should stay in bed. Shouldn't — «лучше не стоит»: "
            "You shouldn't eat many crisps. После should / shouldn't глагол БЕЗ to и без -s: He should drink tea "
            "(не should drinks, не should to drink).\n"
            "Болезни: I've got a headache [ˈhedeɪk], a stomach ache [ˈstʌmək eɪk], toothache [ˈtuːθeɪk] (без артикля!), "
            "a temperature [ˈtemprətʃə], a cough [kɒf], a sore throat [sɔː θrəʊt], a cold [kəʊld], a runny nose [ˈrʌni nəʊz].\n"
            "Советы: stay in bed (остаться в постели), drink warm tea with lemon (пить тёплый чай с лимоном), "
            "go to the dentist [ˈdentɪst] (сходить к стоматологу)."
        ),
        "example": (
            "I've got a headache. You should stay in bed. — У меня болит голова. Тебе стоит остаться в постели.\n"
            "I've got toothache. You should go to the dentist.\n"
            "You shouldn't watch a lot of TV or miss PE lessons."
        ),
        "questions": [
            ch("a cough — это:", ["кашель", "насморк", "температура"], 0,
               "A cough [kɒf] — кашель. Насморк — a runny nose, температура — a temperature.",
               ("Liz has a cough. Слово cough значит:", ["кашель", "горло", "простуда"], 0)),
            ch("a sore throat — это:", ["больное горло", "больной живот", "больные зубы"], 0,
               "Sore — «воспалённый, болит», throat — горло.",
               ("a runny nose — это:", ["насморк", "кашель", "температура"], 0)),
            ch("Выберите верное предложение:", ["I've got toothache.", "I've got the toothache.", "I've got toothaches."], 0,
               "Toothache — без артикля: I've got toothache. А вот a headache и a stomach ache с артиклем.",
               ("Выберите верное предложение:", ["I've got a headache.", "I've got headache.", "I've got the headache."], 0)),
            ch("You ___ stay in bed.", ["should", "shoulds", "should to"], 0,
               "Should не меняется по лицам и не принимает to: You should stay.",
               ("He ___ drink warm tea.", ["should", "shoulds", "should to"], 0)),
            ch("She should ___ warm tea.", ["drink", "drinks", "to drink"], 0,
               "После should глагол в начальной форме: should drink (без -s и без to).",
               ("You should ___ to the dentist.", ["go", "goes", "to go"], 0)),
            ch("You ___ eat many crisps. (не стоит)", ["shouldn't", "should", "don't should"], 0,
               "Совет «лучше не…» — shouldn't. Don't should так не говорят.",
               ("You ___ watch a lot of TV. (не стоит)", ["shouldn't", "should", "don't should"], 0)),
            ch("I've got a temperature. Хороший совет:", ["You should stay in bed.", "You should play football.", "You should eat ice cream."], 0,
               "При температуре надо отдыхать: stay in bed.",
               ("I've got a cold. Хороший совет:", ["You should drink warm tea with lemon.", "You should go swimming in the lake.", "You should eat a lot of ice cream."], 0)),
            ch("I've got toothache. Хороший совет:", ["You should go to the dentist.", "You should go to the library.", "You should go to the cinema."], 0,
               "Зубы лечит dentist (стоматолог).",
               ("I've got a stomach ache. Хороший совет:", ["You shouldn't eat many sweets.", "You should eat a lot of crisps.", "You should drink cold juice."], 0)),
            ty("Допишите (should / shouldn't): Mike has a temperature. He ___ stay in bed.", ["should"],
               "Совет «стоит»: should stay in bed.",
               ("Допишите (should / shouldn't): You've got a sore throat. You ___ eat much ice cream.", ["shouldn't"])),
            ty("Составьте совет из слов: should / You / the dentist / go to", forms("You should go to the dentist", end="."),
               "Кто → should → глагол без to → куда: You should go to the dentist.",
               ("Составьте совет из слов: stay / should / He / in bed", forms("He should stay in bed", end="."))),
            ty("Дневник Rotty и Moldy (они объелись чипсов): «Moldy should to drink warm tea.» Перепишите предложение без ошибки.",
               forms("Moldy should drink warm tea", end="."),
               "После should предлог to не нужен: should drink.",
               ("Дневник Rotty и Moldy (у Rotty болят зубы): «Rotty should goes to the dentist.» Перепишите предложение без ошибки.",
                forms("Rotty should go to the dentist", end="."))),
            ch("Повторение (Unit 2): Yesterday Rotty and Moldy ___ too many crisps. (eat)", ["ate", "eated", "eaten"], 0,
               "Eat — неправильный глагол: ate. Yesterday — прошедшее время.",
               ("Повторение (Unit 2): Last night Moldy ___ a stomach ache because he ate crisps. (have)", ["had", "haved", "has"], 0)),
        ],
    },
]
