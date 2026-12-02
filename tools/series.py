"""Four Urdu life-journey story series (owner request 2026-12-01): one episode every hour, rotating
ali → kisan → hamza → zainab → ali ... Each series is planned for up to 720 episodes.

Each run writes the NEXT episode of the series whose turn it is, continuing from the series log
(series_logs/<key>.md: one line per episode), following the current STAGE (stages are spread evenly over
720 episodes: stage = (episode-1) * len(stages) // 720). Characters always keep the same look (the `look`
text is pasted into every picture prompt) and voice.
Episode files: films/<key>-epNNN/episode.json + shot pictures; video made with tools/make_realfilm.py.
"""

V_M = 'ur_PK-fasih-medium.onnx'          # Urdu male voice (MIT)
V_F = 'ur_PK-aegis_female-medium.onnx'   # Urdu female voice (MIT)

SERIES = {
    'ali': {
        'title': 'علی کا سفر', 'english': "Ali's Journey",
        'tags': ['#urdu', '#hindi', '#AliKaSafar', '#pakistan', '#india', '#hindistory', '#urdustory', '#QHAWorld'],
        'premise': 'A poor farmer\'s son from a Punjab village becomes a doctor and gives back to his village.',
        'characters': {
            'narrator': dict(voice=(V_M, -1.5, 1.08)),
            'ali_child': dict(voice=(V_M, 5.5, 0.98), look='an 8 year old Pakistani boy with short black hair, white shalwar kameez'),
            'ali': dict(voice=(V_M, 0.5, 1.0), look='Ali, a slim young Pakistani man with short black hair and a light beard, white shirt'),
            'bilal_child': dict(voice=(V_M, 4.5, 0.95), look='a chubby cheerful 8 year old Pakistani boy with curly hair, blue shalwar kameez'),
            'usman_child': dict(voice=(V_M, 6.8, 1.02), look='a thin shy 8 year old Pakistani boy with round glasses, grey shalwar kameez'),
            'bilal': dict(voice=(V_M, -0.5, 0.97), look='Bilal, a cheerful stocky young Pakistani man with curly hair, blue kurta'),
            'usman': dict(voice=(V_M, 1.5, 1.03), look='Usman, a thin young Pakistani man with round glasses, grey shirt'),
            'father': dict(voice=(V_M, -3.0, 1.05), look='a Pakistani farmer father in his forties with a short black beard and a white turban'),
            'mother': dict(voice=(V_F, -0.5, 1.02), look='a Pakistani Muslim village mother in her thirties, plain cream dupatta over her hair, no jewellery'),
            'teacher': dict(voice=(V_F, -1.5, 1.02), look='a kind Pakistani school teacher in her thirties, white dupatta, glasses'),
        },
        'stages': [
            'village childhood and the dream of becoming a doctor', 'primary school with Bilal and Usman',
            'hard times at home, father\'s sacrifices', 'exams, cricket and friendship', 'matric and the village celebrates',
            'college in the city, hostel life', 'the strict teacher who believed in him', 'entry test and waiting',
            'medical university, first year struggles', 'part-time work and studies', 'helping other village students',
            'house job in a big hospital', 'graduation and the father in the front row', 'first job as a doctor',
            'first salary and gifts for parents', 'free clinic days in the village', 'marriage and family life',
            'building a school and clinic in the village', 'mother\'s dua comes true', 'Ali teaches the next village child to dream',
        ],
    },
    'kisan': {
        'title': 'محنتی کسان', 'english': 'The Hardworking Farmer',
        'tags': ['#urdu', '#hindi', '#MehntiKisan', '#pakistan', '#india', '#hindistory', '#urdustory', '#QHAWorld'],
        'premise': 'Rashid, a small farmer with debt and a dry field, turns his land into a model farm by hard work, '
                   'learning and honesty, and lifts his whole village.',
        'characters': {
            'narrator': dict(voice=(V_M, -1.5, 1.08)),
            'rashid': dict(voice=(V_M, -2.0, 1.03), look='Rashid, a strong Pakistani farmer in his late thirties with a black beard, brown turban, white kurta, sun-tanned face'),
            'saima': dict(voice=(V_F, -0.5, 1.02), look='Saima, a Pakistani Muslim farmer\'s wife in her thirties, green dupatta over her hair, simple clothes, no jewellery'),
            'kamran': dict(voice=(V_M, 5.0, 0.98), look='Kamran, Rashid\'s 10 year old son, short hair, brown shalwar kameez'),
            'noor': dict(voice=(V_F, 4.0, 1.0), look='Noor, Rashid\'s 8 year old daughter, two braids, yellow dress and small white scarf'),
            'chacha': dict(voice=(V_M, -3.5, 1.1), look='Chacha Fazal, an old Pakistani farmer with a long white beard and a white turban'),
            'officer': dict(voice=(V_M, 0.0, 1.02), look='a young Pakistani agriculture officer with glasses, light blue shirt, notebook'),
        },
        'stages': [
            'drought, debt and a dry field', 'borrowing seeds and the first small crop', 'learning from the agriculture officer',
            'drip irrigation and saving water', 'the first good wheat harvest', 'selling directly at the market, no middleman',
            'the children help after school', 'a storm destroys the crop – starting again', 'growing vegetables and a kitchen garden',
            'the tractor bought with savings', 'teaching neighbours new farming', 'the farmers\' cooperative',
            'organic fertiliser and healthy soil', 'mango orchard and patience', 'the first truck of mangoes to the city',
            'cold storage built by the village', 'Kamran studies agriculture', 'Noor\'s school and dreams',
            'award for the best farmer', 'Rashid shares his success with the whole village',
        ],
    },
    'hamza': {
        'title': 'حمزہ کی کمپنی', 'english': "Hamza's Company",
        'tags': ['#urdu', '#hindi', '#HamzaKiCompany', '#pakistan', '#india', '#hindistory', '#urdustory', '#QHAWorld'],
        'premise': 'Hamza, a boy from a small flat in Karachi who sells tea after school, learns computers, works '
                   'honestly and hard, fails and tries again, and builds a company that gives hundreds of people jobs.',
        'characters': {
            'narrator': dict(voice=(V_M, -1.5, 1.08)),
            'hamza_child': dict(voice=(V_M, 5.0, 1.0), look='a 12 year old Pakistani city boy with neat short hair, blue school uniform shirt'),
            'hamza': dict(voice=(V_M, 0.0, 1.0), look='Hamza, a young Pakistani man with neat short hair and clean-shaven face, white shirt and dark trousers'),
            'ammi': dict(voice=(V_F, -1.0, 1.02), look='Hamza\'s mother, a Pakistani Muslim woman in her forties, light blue dupatta over her hair, simple clothes'),
            'abbu': dict(voice=(V_M, -2.5, 1.05), look='Hamza\'s father, a Pakistani man in his fifties with grey moustache, small tea stall, white kurta'),
            'sana': dict(voice=(V_F, 3.0, 1.0), look='Sana, Hamza\'s 10 year old sister, pink dress and white scarf'),
            'raza': dict(voice=(V_M, -0.5, 0.97), look='Raza, Hamza\'s loyal friend, tall young Pakistani man with a beard, checked shirt'),
            'bashir': dict(voice=(V_M, -1.5, 1.0), look='Bashir Chacha, the internet cafe owner, a plump friendly Pakistani man in his forties with a short black beard, grey shalwar kameez'),
            'boss': dict(voice=(V_M, -2.0, 1.05), look='Mr. Siddiqui, an old Pakistani businessman with white hair, grey suit, kind eyes'),
            'khala': dict(voice=(V_F, -2.0, 0.95), look='Rehmat Khala, an elderly Pakistani Muslim woman in her sixties with a white dupatta over her hair, round glasses, simple grey clothes, no jewellery'),
        },
        'stages': [
            'school by day, father\'s tea stall by evening', 'first look at a computer in the internet cafe',
            'saving coins for a second-hand laptop', 'learning online at night', 'matric and the first small earnings',
            'repairing phones in a tiny shop', 'honesty: returning a lost wallet', 'college and freelancing',
            'the first big client and the first big mistake', 'failure: the shop closes', 'starting again with Raza',
            'a small office above a bakery', 'the first employees', 'the mentor Mr. Siddiqui',
            'a big contract and long nights', 'investors say no – then yes', 'the company grows',
            'helping father retire, a new home for the family', 'jobs for young people from the neighbourhood',
            'Hamza speaks at his old school',
        ],
    },
    'zainab': {
        'title': 'زینب — گاؤں سے چیمپئن تک', 'english': 'Zainab: From Village to Champion',
        'tags': ['#urdu', '#hindi', '#ZainabChampion', '#pakistan', '#india', '#hindistory', '#urdustory', '#QHAWorld'],
        'premise': 'Zainab, a village girl who runs faster than everyone, trains with courage and her family\'s '
                   'support, faces doubts and injuries, and becomes a national and international athletics champion.',
        'characters': {
            'narrator': dict(voice=(V_M, -1.5, 1.08)),
            'zainab_child': dict(voice=(V_F, 4.0, 1.0), look='a 10 year old Pakistani village girl with a long braid, simple red shalwar kameez and white scarf, running shoes'),
            'zainab': dict(voice=(V_F, 1.0, 1.0), look='Zainab, a strong young Pakistani woman athlete, modest full-sleeve green sports top and track trousers, white sports headscarf'),
            'abba': dict(voice=(V_M, -2.5, 1.05), look='Zainab\'s father, a Pakistani village shopkeeper in his forties with a short beard and a brown waistcoat'),
            'amma': dict(voice=(V_F, -1.0, 1.02), look='Zainab\'s mother, a Pakistani Muslim village woman, purple dupatta over her hair, no jewellery'),
            'coach': dict(voice=(V_M, -1.0, 1.03), look='Coach Akhtar, a fit Pakistani man in his fifties with grey hair, tracksuit and whistle'),
            'hina': dict(voice=(V_F, 2.5, 1.0), look='Hina, Zainab\'s best friend and training partner, cheerful, blue sports top and headscarf'),
        },
        'stages': [
            'running barefoot in the fields', 'the school race and the first win', 'people say girls should not run',
            'father decides to support her', 'Coach Akhtar notices her', 'training at dawn on the village road',
            'district championship', 'first defeat and learning', 'provincial championship gold',
            'leaving home for the sports academy', 'friendship with Hina', 'national championship',
            'injury and the long comeback', 'mother\'s letters and dua', 'national record',
            'South Asian Games', 'gold medal and the flag of Pakistan', 'the village welcomes its champion',
            'Zainab opens a sports ground for village girls', 'the next girl starts to run',
        ],
    },
}

ORDER = ['ali', 'kisan', 'hamza', 'zainab']
EPISODES_PER_SERIES = 720


def stage(key, episode):
    st = SERIES[key]['stages']
    return st[min(len(st) - 1, (episode - 1) * len(st) // EPISODES_PER_SERIES)]


def cast(key):
    """Voices for make_realfilm: {name: {model, semi, speed}}."""
    return {n: dict(model=c['voice'][0], semi=c['voice'][1], speed=c['voice'][2])
            for n, c in SERIES[key]['characters'].items()}
