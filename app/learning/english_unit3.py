"""English 5, Unit 3. Do you like TV?

Правила пересказаны своими словами, примеры и задания составлены самостоятельно.
В конце каждой темы — вопросы на повторение прошлых юнитов.
"""

from .english_helpers import ch, forms, ty

# fmt: off

SECTION = "Unit 3. Do you like TV?"

TOPICS = [
    {
        "section": SECTION, "par": "3.1", "slug": "tv-programmes-films",
        "title": "ТВ-программы и виды фильмов",
        "rule": (
            "Грамматический секрет: слово the news [njuːz] выглядит как множественное число, но это ОДНО целое. "
            "Говорим The news is interesting и заменяем его словом it. И всегда с the!\n"
            "Остальные слова — с a / an: a quiz show, an action film (an — перед гласным звуком).\n"
            "Мини-словарь:\n"
            "• the news — новости\n"
            "• a quiz show [kwɪz] — викторина • a talent show [ˈtælənt] — шоу талантов\n"
            "• a sports / music / nature programme — спортивная / музыкальная / передача о природе\n"
            "• a documentary [ˌdɒkjuˈmentri] — документальный фильм • a cartoon [kɑːˈtuːn] — мультфильм\n"
            "• a comedy [ˈkɒmədi] • a detective film • an action film • an adventure film • a romantic film • a horror film"
        ),
        "example": (
            "Liz watches the news every morning. The news is short. — Новости короткие.\n"
            "Mike loves adventure films. They are exciting. — Они захватывающие.\n"
            "Elfin hates horror films. They are scary. — Они страшные."
        ),
        "questions": [
            ch("Что такое a cartoon?", ["мультфильм", "документальный фильм", "новости"], 0,
               "A cartoon [kɑːˈtuːn] — мультфильм. Документальный фильм — a documentary.",
               ("Nikita watches a cartoon about a mouse. Cartoon — это:", ["мультфильм", "викторина", "спорт"], 0)),
            ch("Что такое a documentary?", ["документальный фильм", "комедия", "викторина"], 0,
               "Documentary — от слова «документ»: фильм о реальных фактах.",
               ("Mike watched a documentary about Africa. Слово documentary значит:", ["документальный фильм", "мультфильм", "шоу талантов"], 0)),
            ch("Фильм про любовь — это:", ["a romantic film", "a horror film", "an action film"], 0,
               "Romantic — романтический, про любовь. Horror — ужасы, action — боевик.",
               ("Фильм, от которого страшно — это:", ["a horror film", "a comedy", "a cartoon"], 0)),
            ch("Передача, где отвечают на вопросы и получают приз:", ["a quiz show", "a talent show", "a nature programme"], 0,
               "Quiz — вопросы-загадки. A quiz show — викторина.",
               ("Передача, где дети поют и танцуют, а жюри их оценивает:", ["a talent show", "a quiz show", "the news"], 0)),
            ch("___ is interesting today. (новости)", ["The news", "A news", "The newses"], 0,
               "The news — всегда с the. Нельзя сказать a news или the newses: это слово-«одиночка».",
               ("___ is short today. (новости)", ["The news", "A news", "The newses"], 0)),
            ch("Mum watches the news every evening. ___ is always short.", ["It", "They", "She"], 0,
               "The news — это одно целое, заменяем словом it, а не they.",
               ("Dad likes the news. ___ is on every morning.", ["It", "They", "He"], 0)),
            ch("Выберите артикль: ___ action film", ["an", "a"], 0,
               "Action начинается с гласного звука [æ], поэтому an.",
               ("Выберите артикль: ___ adventure film", ["an", "a"], 0)),
            ch("Выберите артикль: ___ comedy", ["a", "an"], 0,
               "Comedy начинается с согласного звука [k], поэтому a.",
               ("Выберите артикль: ___ documentary", ["a", "an"], 0)),
            ty("Переведите на английский: мультфильм (одно слово)", ["cartoon", "a cartoon"],
               "Cartoon [kɑːˈtuːn] — мультфильм. Запомни: два o в слове!",
               ("Переведите на английский: комедия (одно слово)", ["comedy", "a comedy"])),
            ty("Дневник Rotty и Moldy: «The news are boring.» Перепишите предложение без ошибки.",
               forms("The news is boring", end="."),
               "Монстры решили, что news — это много. На самом деле the news — одно целое, поэтому is.",
               ("Дневник Rotty и Moldy: «The news are on at six.» Перепишите предложение без ошибки.",
                forms("The news is on at six", end="."))),
            ch("Повторение (Unit 1–2): Yesterday Mike ___ an adventure film. (watch)", ["watched", "watch", "watches"], 0,
               "Yesterday — прошлое, правильный глагол: watch + ed.",
               ("Повторение (Unit 1–2): Last Sunday Liz ___ a quiz show. (watch)", ["watched", "watch", "watches"], 0)),
            ch("Повторение (Unit 1–2): ___ you watch the news yesterday?", ["Did", "Were", "Do"], 0,
               "Вопрос о действии в прошлом — Did. Were не подходит: после него нет места или описания.",
               ("Повторение (Unit 1–2): ___ Elfin see a documentary last week?", ["Did", "Was", "Does"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "3.2", "slug": "like-love-hate-ing",
        "title": "like / love / hate + -ing",
        "rule": (
            "Грамматический секрет: у чувств есть «шкала»: love (обожаю) → like (нравится) → don't mind [maɪnd] (не против) → hate (терпеть не могу).\n"
            "После этих слов ставим существительное (I like cartoons) или глагол с -ing (I love watching cartoons).\n"
            "Как добавить -ing: просто -ing (play → playing); у e на конце она пропадает (dance → dancing); "
            "у короткого глагола удваиваем согласную (swim → swimming, run → running).\n"
            "Вопрос: Do you like quiz shows? — Yes, I do. / No, I don't. С he, she: Does she like…? — Yes, she does."
        ),
        "example": (
            "I love watching cartoons. — Я обожаю смотреть мультфильмы.\n"
            "Liz doesn't mind the news, but she hates horror films.\n"
            "Do you like dancing? — Yes, I do."
        ),
        "questions": [
            ch("Что значит hate?", ["ненавидеть", "любить", "не возражать"], 0,
               "Hate [heɪt] — не просто «не любить», а сильное «терпеть не могу».",
               ("Rotty hates comedies. Hate значит:", ["терпеть не может", "обожает", "не против"], 0)),
            ch("Что значит I don't mind?", ["я не против", "я ненавижу", "я обожаю"], 0,
               "I don't mind — «мне всё равно, я не возражаю». Это нейтральная середина шкалы.",
               ("Mike doesn't mind sitcoms. Это значит:", ["он не против", "он их ненавидит", "он их обожает"], 0)),
            ch("Какой глагол показывает самую сильную симпатию?", ["love", "like", "don't mind"], 0,
               "Love — «обожаю», самая сильная радость. Like — просто нравится.",
               ("Какой глагол показывает самую сильную неприязнь?", ["hate", "don't mind", "like"], 0)),
            ty("swim → ___ (добавьте -ing)", ["swimming"],
               "Короткий глагол с одной гласной и одной согласной: удваиваем m. Swimming.",
               ("run → ___ (добавьте -ing)", ["running"])),
            ty("dance → ___ (добавьте -ing)", ["dancing"],
               "На конце буква e — она пропадает: dance → dancing.",
               ("make → ___ (добавьте -ing)", ["making"])),
            ty("play → ___ (добавьте -ing)", ["playing"],
               "Просто добавляем -ing: playing. Перед -ing y не меняется.",
               ("listen → ___ (добавьте -ing)", ["listening"])),
            ch("I love ___ cartoons.", ["watching", "watch", "watches"], 0,
               "После love / like / hate глагол принимает форму -ing: love watching.",
               ("Liz hates ___ horror films.", ["watching", "watch", "watches"], 0)),
            ch("Does she ___ quiz shows?", ["like", "likes", "liking"], 0,
               "После does глагол в начальной форме, без -s: Does she like…?",
               ("Does Mike ___ nature programmes?", ["like", "likes", "liking"], 0)),
            ch("Выберите верное предложение:", ["Liz likes dancing.", "Liz like dancing.", "Liz likes dance."], 0,
               "С she нужно -s (likes), а после неё — слово с -ing: dancing.",
               ("Выберите верное предложение:", ["Elfin hates swimming.", "Elfin hate swimming.", "Elfin hates swim."], 0)),
            ty("Краткий ответ: Do you like quiz shows? — No, I ___.", forms("don't", "do not"),
               "Отрицательный краткий ответ: No, I don't. Повторяем do.",
               ("Краткий ответ: Does Liz like cartoons? — Yes, she ___.", ["does"])),
            ty("Дневник Rotty и Moldy: «Rotty hates swiming.» Перепишите предложение без ошибки.",
               forms("Rotty hates swimming", end="."),
               "Забыли удвоить m. Swim короткий: гласная i + одна согласная → swimming.",
               ("Дневник Rotty и Moldy: «Moldy loves danceing.» Перепишите предложение без ошибки.",
                forms("Moldy loves dancing", end="."))),
            ch("Повторение (Unit 1–2): Mike ___ to the cinema yesterday. (go)", ["went", "goed", "go"], 0,
               "Go — неправильный глагол: went.",
               ("Повторение (Unit 1–2): Liz ___ a film last night. (see)", ["saw", "seed", "see"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "3.3", "slug": "object-pronouns",
        "title": "Местоимения me / him / them",
        "rule": (
            "Грамматический секрет: местоимение меняет форму, когда оно не делает действие, а принимает его на себя. "
            "I like cartoons (я делаю). Cartoons make me laugh (на меня действуют).\n"
            "Пары: I → me, you → you, he → him, she → her, it → it, we → us, they → them.\n"
            "Ставим после глагола и после предлога: with me, for us, about them.\n"
            "Ловушка: I like they ✘ — they стоит после глагола, нужно them!"
        ),
        "example": (
            "Cartoons are funny. I love them. — Мультики смешные, я их обожаю.\n"
            "My mum likes the news. She watches it every evening.\n"
            "Liz is my friend. I often play with her."
        ),
        "questions": [
            ch("I → ___ (форма после глагола)", ["me", "my", "I"], 0,
               "После глагола вместо I ставим me: Liz likes me.",
               ("we → ___ (форма после глагола)", ["us", "our", "we"], 0)),
            ch("he → ___ (форма после глагола)", ["him", "his", "he"], 0,
               "He → him. His — это «его» (принадлежность), а не «его» как объект.",
               ("she → ___ (форма после глагола)", ["her", "hers", "she"], 0)),
            ch("they → ___ (форма после глагола)", ["them", "their", "they"], 0,
               "They → them: I see them. Their — это «их» (чей?).",
               ("it → ___ (форма после глагола)", ["it", "its", "them"], 0)),
            ch("Cartoons are funny. I love ___.", ["them", "they", "it"], 0,
               "Cartoons — много, поэтому them. It — это одно.",
               ("Quiz shows are exciting. Mike loves ___.", ["them", "they", "it"], 0)),
            ch("Mum likes the news. She watches ___ every evening.", ["it", "them", "they"], 0,
               "The news — одно целое, заменяем it.",
               ("Dad hates this film. He never watches ___.", ["it", "them", "they"], 0)),
            ch("Liz is my friend. I often play with ___.", ["her", "she", "hers"], 0,
               "После with нужна объектная форма: her.",
               ("Mike is my cousin. I often go fishing with ___.", ["him", "he", "his"], 0)),
            ch("Elfin, Mike and I are friends. Mrs Read likes ___.", ["us", "we", "our"], 0,
               "Mrs Read likes (кого?) нас. После глагола нужна объектная форма: us, а не we.",
               ("Rotty and Moldy are noisy. Nobody likes ___.", ["them", "they", "their"], 0)),
            ty("Допишите: Do you like Mike? — Yes, I like ___.", ["him"],
               "Mike — мальчик, he. После глагола нужно him.",
               ("Допишите: Do you like Liz? — Yes, I like ___.", ["her"])),
            ty("Допишите: Give ___ the pearl, please. (мне)", ["me"],
               "После глагола give — me: give me the pearl.",
               ("Допишите: Give ___ the pearl, please. (нам)", ["us"])),
            ch("Выберите верное предложение:", ["Liz likes him.", "Liz likes he.", "Liz likes his."], 0,
               "После глагола нужна объектная форма: him.",
               ("Выберите верное предложение:", ["Nikita sees them.", "Nikita sees they.", "Nikita sees their."], 0)),
            ty("Дневник Rotty и Moldy: «I like they.» Перепишите предложение без ошибки.",
               forms("I like them", end="."),
               "Они — they, но после глагола — them. Монстры любят путать падежи!",
               ("Дневник Rotty и Moldy: «Liz gave he a cracker.» Перепишите предложение без ошибки.",
                forms("Liz gave him a cracker", end="."))),
            ch("Повторение (Unit 1–2): Did Liz see ___ at the zoo yesterday?", ["us", "we", "our"], 0,
               "Did Liz see… — после see нужна объектная форма: us.",
               ("Повторение (Unit 1–2): Did Mike call ___ last night?", ["me", "I", "my"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "3.4", "slug": "adverbs-of-frequency",
        "title": "always, often, sometimes, rarely, never",
        "rule": (
            "Грамматический секрет: наречия частоты — это «ползунок»: always (всегда) → often (часто) → sometimes (иногда) → "
            "rarely (редко) → never (никогда).\n"
            "Место: ПЕРЕД обычным глаголом (I always watch cartoons), но ПОСЛЕ глагола to be (He is never late).\n"
            "С never второе отрицание не нужно: I never watch horror films, а не I don't never.\n"
            "Вопрос: How often do you watch TV? — Every day. / Once a week. / Twice a week. / Three times a week.\n"
            "Мини-словарь:\n"
            "• always [ˈɔːlweɪz] — всегда • often [ˈɒf(ə)n] — часто • sometimes [ˈsʌmtaɪmz] — иногда\n"
            "• rarely [ˈreəli] — редко • never [ˈnevə] — никогда"
        ),
        "example": (
            "Mrs Read always watches the news. — Миссис Рид всегда смотрит новости.\n"
            "Liz is often at the cinema on Sunday. — Лиз часто бывает в кино по воскресеньям.\n"
            "How often do you watch TV? — Twice a week. — Дважды в неделю."
        ),
        "questions": [
            ch("Что значит never?", ["никогда", "всегда", "иногда"], 0,
               "Never [ˈnevə] — «никогда». Это нулевая отметка на шкале частоты.",
               ("Rotty never watches comedies. Never значит:", ["никогда", "часто", "редко"], 0)),
            ch("Какое слово значит «редко»?", ["rarely", "often", "always"], 0,
               "Rarely [ˈreəli] — редко. Often — часто, always — всегда.",
               ("Какое слово значит «иногда»?", ["sometimes", "rarely", "never"], 0)),
            ch("twice a week значит:", ["два раза в неделю", "раз в неделю", "каждый день"], 0,
               "Twice — два раза. Раз в неделю — once a week.",
               ("three times a week значит:", ["три раза в неделю", "три недели подряд", "раз в три недели"], 0)),
            ch("Выберите верное предложение:", ["I always watch cartoons.", "I watch always cartoons.", "Always I watch cartoons."], 0,
               "С обычным глаголом наречие стоит перед ним: always watch.",
               ("Выберите верное предложение:", ["Liz often watches the news.", "Liz watches often the news.", "Often Liz watches the news."], 0)),
            ch("Выберите верное предложение:", ["He is never late.", "He never is late.", "He is late never."], 0,
               "После глагола to be (is, am, are) наречие ставим после него: is never.",
               ("Выберите верное предложение:", ["Mike is always at home on Sunday.", "Mike always is at home on Sunday.", "Mike is at home always on Sunday."], 0)),
            ty("Составьте предложение: sometimes / Mike / watches / quiz shows", forms("Mike sometimes watches quiz shows", end="."),
               "Кто → наречие → глагол → что. Sometimes стоит перед watches.",
               ("Составьте предложение: never / Liz / horror films / watches", forms("Liz never watches horror films", end="."))),
            ty("Составьте предложение: is / Nikita / often / at the cinema", forms("Nikita is often at the cinema", end="."),
               "Тут глагол to be (is), значит наречие после него: is often.",
               ("Составьте предложение: Rotty / rarely / is / happy", forms("Rotty is rarely happy", end="."))),
            ch("How often do you watch TV? — ___", ["Twice a week.", "Yesterday.", "At six o'clock."], 0,
               "How often? — «как часто». Отвечаем частотой: twice a week, every day.",
               ("How often does Liz swim? — ___", ["Once a week.", "In the pool.", "With Mike."], 0)),
            ch("Выберите верное предложение:", ["She never watches horror films.", "She doesn't never watch horror films.", "She never doesn't watch horror films."], 0,
               "Never уже несёт отрицание. Второе (doesn't) не нужно.",
               ("Выберите верное предложение:", ["Mike never eats pizza.", "Mike doesn't never eat pizza.", "Mike never doesn't eat pizza."], 0)),
            ty("Допишите: He ___ watches the news. (всегда, одно слово)", ["always"],
               "Always [ˈɔːlweɪz] — всегда. Слово пишется как «all + ways».",
               ("Допишите: She ___ goes to the cinema. (часто, одно слово)", ["often"])),
            ty("Дневник Rotty и Moldy: «Moldy watches always cartoons.» Перепишите предложение без ошибки.",
               forms("Moldy always watches cartoons", end="."),
               "Always стоит перед глаголом watches, а не после него.",
               ("Дневник Rotty и Moldy: «Rotty watches never the news.» Перепишите предложение без ошибки.",
                forms("Rotty never watches the news", end="."))),
            ch("Повторение (3.2): I love ___ quiz shows. (watch)", ["watching", "watch", "watched"], 0,
               "После love глагол принимает -ing: love watching.",
               ("Повторение (3.2): Liz hates ___ in the lake. (swim)", ["swimming", "swim", "swims"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "3.5", "slug": "articles-a-an-the",
        "title": "a / an / the и дневник монстров",
        "rule": (
            "Грамматический секрет: a / an — «первое знакомство». Когда мы рассказываем о предмете впервые, ставим a (перед согласным звуком) "
            "или an (перед гласным). Когда говорим о нём второй раз — он уже «знакомый» и получает the.\n"
            "Yesterday I watched a film. The film was boring. — Вчера я посмотрел фильм. Фильм был скучный.\n"
            "Особый случай: the news — всегда с the.\n"
            "Мини-словарь: a reporter [rɪˈpɔːtə] — репортёр • a policeman [pəˈliːsmən] — полицейский • a camera [ˈkæmrə] — фотоаппарат"
        ),
        "example": (
            "Liz saw a monster in the park. The monster was ugly. — Монстр был уродливый.\n"
            "Mike watched an adventure film. The film was exciting.\n"
            "I always watch the news."
        ),
        "questions": [
            ch("Yesterday I saw ___ dog. ___ dog was big.", ["a – The", "the – A", "a – A"], 0,
               "Первый раз — a, второй раз (о той же собаке) — The.",
               ("Mike found ___ box. ___ box was empty.", ["a – The", "the – A", "a – A"], 0)),
            ch("Liz watched ___ action film.", ["an", "a", "the"], 0,
               "Action начинается с гласного звука, и это фильм впервые: an.",
               ("Nikita read ___ interesting book.", ["an", "a", "the"], 0)),
            ch("I always watch ___ news in the morning.", ["the", "a", "an"], 0,
               "The news — всегда с the, как устойчивое слово: the news.",
               ("My dad listens to ___ news on the radio.", ["the", "a", "an"], 0)),
            ch("Почему в предложении «The film was boring» стоит the?",
               ["Мы уже говорили об этом фильме", "Слово film начинается с f", "Фильм был длинный"], 0,
               "The ставим, когда собеседник уже знает, о каком именно предмете речь.",
               ("Почему в предложении «Liz saw a monster» стоит a?",
                ["Мы говорим о монстре в первый раз", "Монстр был страшный", "Слово monster длинное"], 0)),
            ch("Выберите артикль: ___ detective film", ["a", "an"], 0,
               "Detective начинается с согласного звука [d]: a.",
               ("Выберите артикль: ___ adventure film", ["an", "a"], 0)),
            ty("Допишите артикль (a / an / the): I love watching ___ news.", ["the"],
               "The news — всегда с the: у этого слова нет a и нет множественного числа.",
               ("Допишите артикль (a / an): Mike saw ___ elephant.", ["an"])),
            ty("Допишите артикль: Rotty took a camera. ___ camera was expensive.", ["The"],
               "Камера уже упоминалась, поэтому The.",
               ("Допишите артикль: Moldy found a pearl. ___ pearl was shiny.", ["The"])),
            ch("Rotty saw ___ policeman. ___ policeman ran after the monsters.", ["a – The", "the – a", "an – The"], 0,
               "Первый раз — a, дальше уже The. Policeman начинается с согласного — a.",
               ("Elfin met ___ girl. ___ girl was Liz.", ["a – The", "the – a", "an – The"], 0)),
            ch("Выберите верный рассказ:", ["Mike watched a film. The film was great.", "Mike watched the film. A film was great.", "Mike watched a film. A film was great."], 0,
               "Первое упоминание — a film, второе — the film.",
               ("Выберите верный рассказ:", ["Liz bought an apple. The apple was sweet.", "Liz bought the apple. An apple was sweet.", "Liz bought an apple. An apple was sweet."], 0)),
            ty("Дневник Rotty и Moldy: «Yesterday Rotty found a box. A box was empty.» Перепишите без ошибки.",
               forms("Yesterday Rotty found a box. The box was empty", end="."),
               "Про коробку уже сказали, поэтому второй раз — The box.",
               ("Дневник Rotty и Moldy: «Moldy took an cake. The cake was big.» Перепишите без ошибки.",
                forms("Moldy took a cake. The cake was big", end="."))),
            ch("Повторение (Unit 2): ___ you see the monsters yesterday?", ["Did", "Were", "Do"], 0,
               "Вопрос о действии в прошлом: Did.",
               ("Повторение (Unit 2): Where ___ Elfin find the pearl?", ["did", "was", "does"], 0)),
            ch("Повторение (Unit 1): Last year my parents ___ in the mountains.", ["were", "was", "did"], 0,
               "Parents — они, прошлое время: were.",
               ("Повторение (Unit 1): Two days ago Rotty and Moldy ___ in the cinema.", ["were", "was", "did"], 0)),
        ],
    },
]
