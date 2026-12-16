"""English 5 (Part 2), Unit 8. Our wonderful world.

Правила пересказаны своими словами, примеры и задания составлены самостоятельно.
В каждой теме — вопрос на повторение прошлых юнитов.
"""

from .english_helpers import ch, forms, ty

# fmt: off

SECTION = "Unit 8. Our wonderful world"

TOPICS = [
    {
        "section": SECTION, "par": "8.1", "slug": "continents-oceans-nature",
        "title": "Континенты, океаны, природа и артикль the",
        "rule": (
            "Грамматический секрет: континенты — как имена людей, поэтому БЕЗ the: Europe, Asia, Africa. "
            "А океаны, моря и реки — с the: the Pacific Ocean, the Atlantic Ocean, the Dnieper.\n"
            "Мини-словарь:\n"
            "• Europe [ˈjʊərəp] — Европа • Asia [ˈeɪʒə] — Азия • Africa [ˈæfrɪkə] — Африка • North America — Северная Америка\n"
            "• South America — Южная Америка • Australia [ɒˈstreɪliə] — Австралия • Antarctica [ænˈtɑːktɪkə] — Антарктида\n"
            "• the Pacific [pəˈsɪfɪk] / the Atlantic [ətˈlæntɪk] / the Indian [ˈɪndiən] / the Arctic [ˈɑːktɪk] Ocean\n"
            "• a desert [ˈdezət] — пустыня • a jungle [ˈdʒʌŋɡ(ə)l] — джунгли • mountains — горы\n"
            "• an island [ˈaɪlənd] — остров • a forest [ˈfɒrɪst] — лес • a lake — озеро • a river [ˈrɪvə] — река"
        ),
        "example": (
            "Belarus is in Europe. — Беларусь находится в Европе.\n"
            "Elephants live in Africa. They swim in the rivers.\n"
            "The Pacific Ocean is very big."
        ),
        "questions": [
            ch("Europe — это:", ["Европа", "Азия", "Африка"], 0,
               "Europe [ˈjʊərəp] — Европа. Начинается с [j], но читается как «юроп».",
               ("Belarus is in Europe. Слово Europe значит:", ["Европа", "Америка", "Антарктида"], 0)),
            ch("Africa — это:", ["Африка", "Австралия", "Антарктида"], 0,
               "Africa [ˈæfrɪkə] — Африка, континент со слонами и гепардами.",
               ("Elephants live in Africa. Слово Africa значит:", ["Африка", "Азия", "Америка"], 0)),
            ch("an island — это:", ["остров", "озеро", "пустыня"], 0,
               "Island [ˈaɪlənd] — остров. Буква s не читается!",
               ("Mike lives on a small island. Слово island значит:", ["остров", "гора", "лес"], 0)),
            ch("a desert — это:", ["пустыня", "джунгли", "лес"], 0,
               "Desert [ˈdezət] — пустыня, где жарко и сухо.",
               ("Camels live in the desert. Слово desert значит:", ["пустыня", "море", "река"], 0)),
            ch("a jungle — это:", ["джунгли", "пустыня", "болото"], 0,
               "Jungle [ˈdʒʌŋɡ(ə)l] — густой тропический лес.",
               ("Tigers live in the jungle. Слово jungle значит:", ["джунгли", "гора", "озеро"], 0)),
            ch("Какой вариант верный?", ["Asia", "the Asia", "an Asia"], 0,
               "Континенты — без the и без a: Asia, Africa, Europe.",
               ("Какой вариант верный?", ["Africa", "the Africa", "an Africa"], 0)),
            ch("Какой вариант верный?", ["the Pacific Ocean", "Pacific Ocean", "a Pacific Ocean"], 0,
               "Океаны — с the: the Pacific Ocean.",
               ("Какой вариант верный?", ["the Atlantic Ocean", "Atlantic Ocean", "an Atlantic Ocean"], 0)),
            ch("Belarus is in ___.", ["Europe", "the Europe", "a Europe"], 0,
               "Континент — без the: in Europe.",
               ("Kangaroos live in ___.", ["Australia", "the Australia", "an Australia"], 0)),
            ch("Выберите верное предложение:", ["The Dnieper is a river.", "Dnieper is a river.", "A Dnieper is a river."], 0,
               "Реки называем с the: the Dnieper.",
               ("Выберите верное предложение:", ["The Neman is a river in Belarus.", "Neman is a river in Belarus.", "A Neman is a river in Belarus."], 0)),
            ty("Допишите артикль: ___ Indian Ocean (the / a)", ["the"],
               "Океаны всегда с the: the Indian Ocean.",
               ("Допишите артикль: ___ Atlantic Ocean (the / a)", ["the"])),
            ty("Дневник Rotty и Moldy: «Moldy lives in the Africa.» Перепишите предложение без ошибки.",
               forms("Moldy lives in Africa", end="."),
               "Континенты — без the: in Africa. Монстры любят лишние артикли.",
               ("Дневник Rotty и Moldy: «Rotty swims in Pacific Ocean.» Перепишите предложение без ошибки.",
                forms("Rotty swims in the Pacific Ocean", end="."))),
            ch("Повторение (Unit 7): The city is ___ than the village. (noisy)", ["noisier", "more noisy", "noisyer"], 0,
               "Noisy оканчивается на -y, поэтому noisier.",
               ("Повторение (Unit 7): Elephants are ___ than mice. (big)", ["bigger", "more big", "biger"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "8.2", "slug": "superlative-adjectives",
        "title": "Превосходная степень: the -est и the most",
        "rule": (
            "Грамматический секрет: superlative — «чемпион из многих». Короткое слово получает the + -est: "
            "fast → the fastest, long → the longest, high → the highest. Правила письма те же: dry → the driest, noisy → the noisiest, "
            "big → the biggest.\n"
            "Длинные слова: the most + прилагательное: the most dangerous, the most beautiful, the most interesting.\n"
            "Упрямые слова: good → better → the best, bad → worse → the worst.\n"
            "Всегда ставим the! Двое — bigger than, а чемпион из всех — the biggest.\n"
            "Мини-словарь: the world [wɜːld] — мир • the best [best] — самый лучший • the worst [wɜːst] — самый худший"
        ),
        "example": (
            "The cheetah is the fastest animal. — Гепард — самое быстрое животное.\n"
            "The Pacific Ocean is the biggest ocean in the world.\n"
            "This is the most interesting book."
        ),
        "questions": [
            ty("fast → the ___ (самый быстрый)", ["fastest"],
               "Короткое слово: the + fast + est = the fastest.",
               ("long → the ___ (самый длинный)", ["longest"])),
            ty("high → the ___ (самый высокий)", ["highest"],
               "Высокий, короткое слово: the highest.",
               ("small → the ___ (самый маленький)", ["smallest"])),
            ty("big → the ___ (самый большой)", ["biggest"],
               "Одна гласная + одна согласная: g удваиваем. The biggest.",
               ("hot → the ___ (самый жаркий)", ["hottest"])),
            ty("dry → the ___ (самый сухой)", ["driest"],
               "На -y меняем y на i: the driest.",
               ("noisy → the ___ (самый шумный)", ["noisiest"])),
            ch("dangerous → ___", ["the most dangerous", "the dangerousest", "most dangerous"], 0,
               "Длинное слово: the most + dangerous. Не забывай the.",
               ("beautiful → ___", ["the most beautiful", "the beautifulest", "most beautiful"], 0)),
            ch("good → ___", ["the best", "the goodest", "the most good"], 0,
               "Good — упрямое слово: good → better → the best.",
               ("bad → ___", ["the worst", "the baddest", "the most bad"], 0)),
            ch("Выберите верное предложение:", ["The Nile is the longest river.", "The Nile is longest river.", "The Nile is the most long river."], 0,
               "Long — короткое слово: the longest. Нельзя забывать the и ставить most.",
               ("Выберите верное предложение:", ["Everest is the highest mountain.", "Everest is highest mountain.", "Everest is the most high mountain."], 0)),
            ch("The cheetah is the ___ animal. (fast)", ["fastest", "faster", "most fast"], 0,
               "Чемпион из всех животных — the fastest. Faster — для двоих.",
               ("The blue whale is the ___ animal. (big)", ["biggest", "bigger", "most big"], 0)),
            ch("Mike is the tallest boy ___ our class.", ["in", "than", "at"], 0,
               "После superlative место называем с in: the tallest boy in our class. Than — для сравнения двоих.",
               ("Liz is the best pupil ___ the school.", ["in", "than", "on"], 0)),
            ch("Какое предложение сравнивает ДВА предмета?", ["The train is faster than the bus.", "The train is the fastest vehicle.", "The train is the most modern."], 0,
               "Двое — comparative с than. Чемпион из многих — the superlative.",
               ("Какое предложение выбирает чемпиона из многих?", ["Liz is the best pupil in the class.", "Liz is better than Mike.", "Liz is bigger than Mike."], 0)),
            ty("Дневник Rotty и Moldy: «I am the most fast monster.» Перепишите предложение без ошибки.",
               forms("I am the fastest monster", end="."),
               "Fast — короткое слово: the fastest. Most нужен только для длинных слов.",
               ("Дневник Rotty и Moldy: «I am the most big monster.» Перепишите предложение без ошибки.",
                forms("I am the biggest monster", end="."))),
            ch("Повторение (Unit 7): There are five ___ in the field. (sheep)", ["sheep", "sheeps", "sheepes"], 0,
               "Sheep не меняется во множественном числе.",
               ("Повторение (Unit 7): The farmer saw two ___ in the barn. (mouse)", ["mice", "mouses", "mouse"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "8.3", "slug": "animals-of-the-world",
        "title": "Животные разных континентов",
        "rule": (
            "Грамматический секрет: животных учим вместе со «страной проживания» — так история запоминается лучше. "
            "Артикль зависит от первого звука: an elephant, an eagle, an ostrich, но a panda, a tiger.\n"
            "Мини-словарь:\n"
            "• a koala [kəʊˈɑːlə], a kangaroo [ˌkæŋɡəˈruː] — Australia\n"
            "• a panda [ˈpændə], a tiger [ˈtaɪɡə] — Asia\n"
            "• an elephant [ˈelɪfənt], a cheetah [ˈtʃiːtə], an ostrich [ˈɒstrɪtʃ], a camel [ˈkæm(ə)l] — Africa и пустыни\n"
            "• a whale [weɪl], a shark [ʃɑːk] — в океане • an eagle [ˈiːɡ(ə)l] — в небе\n"
            "• a penguin [ˈpeŋɡwɪn], a polar bear [ˈpəʊlə beə] — там, где холодно\n"
            "• a lizard [ˈlɪzəd], a crocodile [ˈkrɒkədaɪl] — рептилии"
        ),
        "example": (
            "Kangaroos live in Australia. — Кенгуру живут в Австралии.\n"
            "Penguins can't fly, but they can swim. — Пингвины не летают, но плавают.\n"
            "The cheetah is the fastest animal."
        ),
        "questions": [
            ch("Koalas и kangaroos живут:", ["in Australia", "in Africa", "in Europe"], 0,
               "Эти животные — символы Австралии: in Australia.",
               ("Cheetahs and ostriches live ___.", ["in Africa", "in Australia", "in Europe"], 0)),
            ch("a whale — это:", ["кит", "акула", "орёл"], 0,
               "Whale [weɪl] — кит, самое большое животное океана.",
               ("a shark — это:", ["акула", "кит", "крокодил"], 0)),
            ch("an eagle — это:", ["орёл", "страус", "пингвин"], 0,
               "Eagle [ˈiːɡ(ə)l] — орёл, он умеет летать. Страус — ostrich.",
               ("an ostrich — это:", ["страус", "орёл", "пингвин"], 0)),
            ch("a crocodile — это:", ["крокодил", "ящерица", "верблюд"], 0,
               "Crocodile [ˈkrɒkədaɪl] — крокодил. Ящерица — a lizard.",
               ("a lizard — это:", ["ящерица", "крокодил", "верблюд"], 0)),
            ch("a camel — это:", ["верблюд", "тигр", "слон"], 0,
               "Camel [ˈkæm(ə)l] — верблюд, житель пустыни.",
               ("an elephant — это:", ["слон", "верблюд", "тигр"], 0)),
            ch("Выберите артикль: ___ elephant", ["an", "a"], 0,
               "Elephant начинается с гласного звука [e], поэтому an.",
               ("Выберите артикль: ___ ostrich", ["an", "a"], 0)),
            ch("Выберите артикль: ___ penguin", ["a", "an"], 0,
               "Penguin начинается с согласного звука [p], поэтому a.",
               ("Выберите артикль: ___ tiger", ["a", "an"], 0)),
            ch("Какое животное живёт там, где холодно?", ["a polar bear", "a camel", "a crocodile"], 0,
               "Polar bear — белый медведь, он живёт на севере.",
               ("Какое животное живёт в жаркой пустыне?", ["a camel", "a penguin", "a polar bear"], 0)),
            ch("Выберите верное предложение:", ["Penguins can't fly.", "Penguins cans fly.", "Penguins can't flies."], 0,
               "Can и can't не меняются, а после них глагол без -s: can't fly.",
               ("Выберите верное предложение:", ["Ostriches can run fast.", "Ostriches can runs fast.", "Ostriches cans run fast."], 0)),
            ty("Переведите на английский: тигр (одно слово)", ["tiger"],
               "Tiger [ˈtaɪɡə] — тигр. Читается «тайгер».",
               ("Переведите на английский: кит (одно слово)", ["whale"])),
            ty("Дневник Rotty и Moldy: «Rotty saw a elephant in the zoo.» Перепишите предложение без ошибки.",
               forms("Rotty saw an elephant in the zoo", end="."),
               "Elephant начинается с гласного звука, поэтому нужен an.",
               ("Дневник Rotty и Moldy: «Moldy saw an panda in the zoo.» Перепишите предложение без ошибки.",
                forms("Moldy saw a panda in the zoo", end="."))),
            ch("Повторение (Unit 7): Two ___ live in the pond. (goose)", ["geese", "gooses", "goose"], 0,
               "Goose — исключение: goose → geese.",
               ("Повторение (Unit 7): The elephant is ___ than the horse. (big)", ["bigger", "more big", "biger"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "8.4", "slug": "belarus-blue-eyed-country",
        "title": "Беларусь — синеокая страна",
        "rule": (
            "Грамматический секрет: Беларусь называют синеокой — из-за множества озёр. В лесах и на болотах живут и растут:\n"
            "• a bison / a zubr [ˈzuːbə] — зубр • a stork [stɔːk] — аист • a beaver [ˈbiːvə] — бобёр • a wild boar [waɪld bɔː] — кабан\n"
            "• a pine tree [paɪn] — сосна • a birch tree [bɜːtʃ] — берёза • a swamp [swɒmp] / a bog [bɒɡ] — болото\n"
            "Правила в природе: must — надо, mustn't — нельзя. После них глагол БЕЗ to и без -s: "
            "You must keep the forest clean. You mustn't pick flowers in the national park.\n"
            "Для рассказа о природе пригодится superlative: the tallest tree, the most beautiful lake."
        ),
        "example": (
            "The bison lives in Belovezhskaya Pushcha. — Зубр живёт в Беловежской пуще.\n"
            "Storks have nests on the roofs.\n"
            "You mustn't make a fire in the forest. — Нельзя разводить костёр в лесу."
        ),
        "questions": [
            ch("a stork — это:", ["аист", "орёл", "утка"], 0,
               "Stork [stɔːk] — аист, символ Беларуси.",
               ("A stork has a nest on the roof. Слово stork значит:", ["аист", "сова", "курица"], 0)),
            ch("a beaver — это:", ["бобёр", "кабан", "зубр"], 0,
               "Beaver [ˈbiːvə] — бобёр, он строит домики у воды.",
               ("Beavers live near the river. Слово beaver значит:", ["бобёр", "крот", "заяц"], 0)),
            ch("a wild boar — это:", ["кабан", "зубр", "аист"], 0,
               "Wild boar — дикий кабан. Wild — дикий, boar — боров.",
               ("A wild boar lives in the forest. Слова wild boar значат:", ["кабан", "дикая кошка", "волк"], 0)),
            ch("a birch tree — это:", ["берёза", "сосна", "дуб"], 0,
               "Birch [bɜːtʃ] — берёза, с белой корой.",
               ("a pine tree — это:", ["сосна", "берёза", "ель"], 0)),
            ch("a swamp — это:", ["болото", "озеро", "пустыня"], 0,
               "Swamp [swɒmp] — болото. Второе слово для того же места — bog.",
               ("A bog is a wet place. Слово bog значит:", ["болото", "гора", "остров"], 0)),
            ch("Belarus is a blue-eyed country because it has many ___.", ["lakes", "deserts", "volcanoes"], 0,
               "Синие «глаза» страны — это озёра (lakes).",
               ("Why is Belarus «blue-eyed»? Because it has a lot of ___.", ["lakes", "mountains", "deserts"], 0)),
            ch("You ___ keep the forest clean.", ["must", "mustn't", "musts"], 0,
               "Это правило: must keep. Must не меняется и без -s.",
               ("Children ___ help to keep the lake clean.", ["must", "mustn't", "musts"], 0)),
            ch("You ___ pick flowers in the national park. (нельзя)", ["mustn't", "must", "should"], 0,
               "Запрет («нельзя!») выражаем словом mustn't, а после него глагол без to.",
               ("You ___ make a fire in the forest. (нельзя)", ["mustn't", "must", "should"], 0)),
            ch("Выберите верное предложение:", ["You mustn't feed wild animals.", "You mustn't to feed wild animals.", "You don't must feed wild animals."], 0,
               "После mustn't глагол без to: mustn't feed.",
               ("Выберите верное предложение:", ["You must leave the forest clean.", "You must to leave the forest clean.", "You musts leave the forest clean."], 0)),
            ty("Допишите (tall → ?): The pine is the ___ tree here. (самое высокое)", ["tallest"],
               "Tall — короткое слово: the tallest.",
               ("Допишите (short → ?): The birch is the ___ tree here. (самое низкое)", ["shortest"])),
            ty("Дневник Rotty и Moldy: «You mustn't to throw rubbish in the forest.» Перепишите предложение без ошибки.",
               forms("You mustn't throw rubbish in the forest", "You must not throw rubbish in the forest", end="."),
               "Предлог to после mustn't не нужен: mustn't throw.",
               ("Дневник Rotty и Moldy: «We must helps the storks.» Перепишите предложение без ошибки.",
                forms("We must help the storks", end="."))),
            ch("Повторение (Unit 6): Go ___ the bridge and turn left.", ["over", "along", "past"], 0,
               "Мост переходят — go over.",
               ("Повторение (Unit 6): Walk ___ the river to the lake.", ["along", "over", "past"], 0)),
        ],
    },
    {
        "section": SECTION, "par": "8.5", "slug": "unit-8-review",
        "title": "Итог Unit 8: мир вокруг нас",
        "rule": (
            "Грамматический секрет-шпаргалка:\n"
            "• континенты — без the (Asia), океаны и реки — с the (the Pacific Ocean, the Dnieper)\n"
            "• чемпион из многих: the + -est (the longest) или the most + длинное слово (the most dangerous)\n"
            "• good → the best, bad → the worst\n"
            "• правила: must / mustn't + глагол без to\n"
            "• артикль an перед гласным звуком: an eagle, an elephant\n"
            "Мини-словарь: the world [wɜːld] — мир • a continent [ˈkɒntɪnənt] — континент"
        ),
        "example": (
            "The Pacific Ocean is the biggest ocean in the world.\n"
            "Koalas live in Australia, and penguins live in Antarctica.\n"
            "You mustn't leave rubbish in the forest."
        ),
        "questions": [
            ch("___ Atlantic Ocean is between Europe and America.", ["The", "A", "—"], 0,
               "Океан — с the: The Atlantic Ocean.",
               ("___ Arctic Ocean is very cold.", ["The", "A", "—"], 0)),
            ch("Pandas live in ___.", ["Asia", "the Asia", "an Asia"], 0,
               "Континент — без the: in Asia.",
               ("Penguins live in ___.", ["Antarctica", "the Antarctica", "an Antarctica"], 0)),
            ch("The Nile is ___ river in Africa. (long)", ["the longest", "the most long", "longer"], 0,
               "Long — короткое слово: the longest.",
               ("Everest is ___ mountain in the world. (high)", ["the highest", "the most high", "higher"], 0)),
            ch("The jungle is ___ place for a tourist. (dangerous)", ["the most dangerous", "the dangerousest", "most dangerous"], 0,
               "Длинное слово: the most dangerous.",
               ("The Amazon is ___ jungle. (beautiful)", ["the most beautiful", "the beautifulest", "most beautiful"], 0)),
            ch("Выберите верное предложение:", ["Whales are bigger than sharks.", "Whales are more big than sharks.", "Whales are biger than sharks."], 0,
               "Big → bigger: удваиваем g и добавляем er.",
               ("Выберите верное предложение:", ["Cheetahs are faster than lions.", "Cheetahs are more fast than lions.", "Cheetahs are fastest than lions."], 0)),
            ch("good — better — ___", ["the best", "the goodest", "the most good"], 0,
               "У good три формы: good — better — the best.",
               ("bad — worse — ___", ["the worst", "the baddest", "the most bad"], 0)),
            ch("Какое животное умеет летать?", ["an eagle", "a penguin", "an ostrich"], 0,
               "Орёл (eagle) летает. Пингвин и страус — нет.",
               ("Какое животное НЕ умеет летать?", ["a penguin", "a stork", "an eagle"], 0)),
            ch("You ___ throw rubbish in the forest. (нельзя)", ["mustn't", "must", "should"], 0,
               "Запрет («нельзя!») выражаем словом mustn't, а надо — must.",
               ("You ___ keep the forest clean. (надо)", ["must", "mustn't", "shoulds"], 0)),
            ty("Допишите: Belarus is in ___. (Europe, одно слово)", ["Europe"],
               "Континент без the: in Europe.",
               ("Допишите: Kangaroos live in ___. (Australia, одно слово)", ["Australia"])),
            ty("Допишите артикль: ___ Indian Ocean (the / a)", ["the"],
               "Океаны, моря и реки всегда идут с the: the Indian Ocean.",
               ("Допишите артикль: ___ Pacific Ocean (the / a)", ["the"])),
            ty("Дневник Rotty и Moldy: «The elephant is the most big animal on land.» Перепишите предложение без ошибки.",
               forms("The elephant is the biggest animal on land", end="."),
               "Big — короткое слово: the biggest. Most — только для длинных слов.",
               ("Дневник Rotty и Moldy: «The Africa is the hottest continent.» Перепишите предложение без ошибки.",
                forms("Africa is the hottest continent", end="."))),
            ch("Повторение (Unit 7): Farmer Jack ___ the cows yesterday. (milk)", ["milked", "milk", "milks"], 0,
               "Yesterday — прошедшее время: milk + ed.",
               ("Повторение (Unit 6): The museum is ___ the park. (напротив)", ["opposite", "behind", "between"], 0)),
        ],
    },
]
