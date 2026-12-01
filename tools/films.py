"""Short family films for an older audience (not "made for kids").

Each film: a fixed cast of cut-out 3D-style characters (films/<slug>/<id>.png), background pictures
(films/<slug>/bg_<name>.png) and scenes. Rendered by tools/make_film.py.
Cast entry: img, voice speaker id (Piper libritts_r), semitone shift, speed (length_scale), height on screen.
"""

FILMS = [
    {
        'slug': 'the-bench',
        'title': 'The Bench',
        'tagline': 'One bench. One lifetime.',
        'cast': {
            'grandpa': dict(spk=564, semi=-0.5, speed=1.12, h=1180),
            'child':   dict(spk=828, semi=6.0, speed=0.98, h=760),
            'teen':    dict(spk=636, semi=1.0, speed=0.98, h=1070),
            'adult':   dict(spk=288, semi=0.0, speed=1.02, h=1160),
            'old':     dict(spk=132, semi=-0.5, speed=1.12, h=1150),
            'grandson': dict(img='child', spk=828, semi=7.0, speed=0.98, h=760),
        },
        'scenes': [
            {'bg': 'spring', 'label': 'Age 6', 'chars': {'grandpa': 360, 'child': 760}, 'lines': [
                ('grandpa', "Ali, come sit with me. Do you know why I love this bench?"),
                ('child', "Because it's next to the ice cream shop?"),
                ('grandpa', "Ha! No... because every minute here, I spend with you.")]},
            {'bg': 'summer', 'label': 'Age 16', 'chars': {'grandpa': 340, 'teen': 760}, 'lines': [
                ('teen', "Grandpa, I can't stay today. My friends are waiting."),
                ('grandpa', "Go, my son. The bench will wait for you.")]},
            {'bg': 'autumn', 'label': 'Age 30', 'chars': {'adult': 560}, 'lines': [
                ('adult', "The bench waited, Grandpa. I was always too busy."),
                ('adult', "Now I understand what you meant.")]},
            {'bg': 'spring', 'label': 'Age 70', 'chars': {'old': 360, 'grandson': 760}, 'lines': [
                ('grandson', "Grandpa, why do you love this bench so much?"),
                ('old', "Come sit with me, little one... and I'll tell you.")]},
        ],
        'ending': ['Time is the best gift', 'you can give.'],
        'caption': ("One bench. One lifetime. 🪑🍂 Sit with the people you love while you still can. ❤️ "
                    "Who would you sit with today?"),
        'tags': ['#family', '#grandpa', '#lifelessons', '#shortfilm', '#animation'],
    },
]


# Realistic films (tools/make_realfilm.py): scenes made of shots, close-up on whoever speaks.
REAL_FILMS = [
    {
        'slug': 'the-bench-real',
        'title': 'The Bench',
        'tagline': 'One bench. One lifetime.',
        'cast': {
            'grandpa': dict(spk=564, semi=-0.5, speed=1.08),
            'child': dict(spk=828, semi=6.0, speed=0.98),
            'teen': dict(spk=636, semi=1.0, speed=0.98),
            'adult': dict(spk=288, semi=0.0, speed=1.0),
            'old': dict(spk=132, semi=-0.5, speed=1.08),
            'grandson': dict(spk=828, semi=7.0, speed=0.98),
        },
        'scenes': [
            {'shots': [
                {'img': 's1_2', 'card': 'Age 6', 'zoom': 'in'},
                {'img': 'c_grandpa1_2', 'lines': [('grandpa', "Ali, come sit with me. Do you know why I love this bench?")]},
                {'img': 'c_boy_1', 'lines': [('child', "Because it's next to the ice cream shop?")]},
                {'img': 'c_grandpa1_2', 'zoom': 'out', 'lines': [('grandpa', "Ha! No... because every minute here, I spend with you.")]},
            ]},
            {'shots': [
                {'img': 'c_teen_2', 'card': 'Age 16', 'lines': [('teen', "Grandpa, I can't stay today. My friends are waiting.")]},
                {'img': 'c_grandpa2_2', 'lines': [('grandpa', "Go, my son. The bench will wait for you.")]},
            ]},
            {'shots': [
                {'img': 's3_0', 'card': 'Age 30', 'voiceover': True, 'lines': [('adult', "The bench waited, Grandpa. I was always too busy.")]},
                {'img': 's3_2', 'lines': [('adult', "Now I understand what you meant.")]},
            ]},
            {'shots': [
                {'img': 's4_2', 'card': 'Age 70', 'zoom': 'in'},
                {'img': 'c_boy_1', 'lines': [('grandson', "Grandpa, why do you love this bench so much?")]},
                {'img': 'c_old_0', 'lines': [('old', "Come sit with me, little one... and I'll tell you.")]},
            ]},
        ],
        'ending': ['Time is the best gift', 'you can give.'],
        'caption': ("One bench. One lifetime. 🪑🍂 Sit with the people you love while you still can. ❤️ "
                    "Who would you sit with today?"),
        'tags': ['#family', '#grandpa', '#lifelessons', '#shortfilm', '#ai'],
    },
]

# ---------- "Ali ka Safar" – Urdu life-journey series (owner request 2026-12-01) ----------
# From the village to school, college, university, a job and beyond. One episode per video, realistic film
# style (tools/make_realfilm.py). Pictures: films/<slug>/<shot>.jpg (SD-Turbo, chosen by looking at candidates).
UR_CAST = {
    'narrator': dict(model='ur_PK-fasih-medium.onnx', semi=-1.5, speed=1.08),
    'father': dict(model='ur_PK-fasih-medium.onnx', semi=-3.0, speed=1.05),
    'mother': dict(model='ur_PK-aegis_female-medium.onnx', semi=-0.5, speed=1.02),
    'ali_child': dict(model='ur_PK-fasih-medium.onnx', semi=5.5, speed=0.98),
    'bilal_child': dict(model='ur_PK-fasih-medium.onnx', semi=4.5, speed=0.95),
    'usman_child': dict(model='ur_PK-fasih-medium.onnx', semi=6.8, speed=1.02),
    'teacher': dict(model='ur_PK-aegis_female-medium.onnx', semi=-1.5, speed=1.02),
    # grown-up voices for later episodes
    'ali': dict(model='ur_PK-fasih-medium.onnx', semi=0.5, speed=1.0),
    'bilal': dict(model='ur_PK-fasih-medium.onnx', semi=-0.5, speed=0.97),
    'usman': dict(model='ur_PK-fasih-medium.onnx', semi=1.5, speed=1.03),
}
ALI_SERIES = [   # episode outline (the run writes each episode's shots and lines from this)
    # Friends from episode 2 on (owner request 2026-12-01): BILAL – cheerful, funny, loves cricket;
    # USMAN – quiet, clever, shy, wears glasses. They meet Ali at school and stay friends for life.
    'Village: Ali, a farmer\'s son, dreams of becoming a doctor',
    'First day at school: a long walk, a kind teacher, and Ali meets Bilal and Usman',
    'No shoes, no problem: Ali, Bilal and Usman study under the big tree',
    'Bilal makes everyone laugh; Usman is too shy to answer – Ali helps him',
    'Exam day: the three friends study together; Ali comes first, Usman second',
    'Father sells his bicycle to buy Ali\'s books; Bilal shares his pencils',
    'Cricket in the fields: Bilal\'s big six, and a broken window – the friends say sorry together',
    'Matric result: the whole village celebrates the three friends',
    'Leaving the village for college in the city – Ali and Usman together, Bilal stays to help his father',
    'Hostel nights: missing mother\'s food; a letter from Bilal',
    'The hard teacher who believed in him',
    'Entry test: the hardest day; Usman gets in, Ali waits',
    'University: the village boy in a big hall; Usman saves him a seat',
    'Part-time job at night, studies by day',
    'Bilal visits the city with mangoes from the village',
    'Friend in need: Ali helps another village student, like Usman once helped him',
    'Graduation: father in the front row, Bilal cheering loudest',
    'First interview: rejected, but not broken – friends on the phone',
    'First job: the white coat',
    'First salary: gifts for mother and father',
    'Ali, Usman and Bilal build a school in their village',
    'Mother\'s dua comes true',
    'Ali teaches a new village boy to dream',
]
REAL_FILMS.append({
    'slug': 'ali-ep01',
    'lang': 'ur',
    'title': 'علی کا سفر',
    'tagline': 'قسط ۱ — گاؤں',
    'cast': UR_CAST,
    'scenes': [
        {'shots': [
            {'img': 'village', 'card': 'گاؤں', 'card_en': 'The Village', 'voiceover': True, 'lines': [
                ('narrator', "یہ کہانی ہے علی کی۔ ایک چھوٹے سے گاؤں کا بچہ، جس کے خواب بہت بڑے تھے۔", "", "This is the story of Ali. A boy from a small village, with very big dreams."),
                ('narrator', "گاؤں میں نہ بجلی تھی، نہ پکی سڑک۔ مگر علی کی آنکھوں میں روشنی تھی۔", "", "The village had no electricity and no paved road. But there was light in Ali's eyes.")]},
            {'img': 'boy', 'lines': [
                ('ali_child', "ابو، میں بڑا ہو کر ڈاکٹر بنوں گا!", "", "Abbu, when I grow up, I will be a doctor!"),
                ('ali_child', "پھر گاؤں کے ہر بیمار کا مفت علاج کروں گا!", "", "Then I'll treat every sick person in the village for free!")]},
            {'img': 'father', 'lines': [
                ('father', "ضرور بنو گے بیٹا۔ مگر اس کے لیے بہت پڑھنا پڑے گا۔", "", "You surely will, son. But for that you'll have to study a lot."),
                ('father', "میں نہیں پڑھ سکا، مگر تم ضرور پڑھو گے۔ وعدہ؟", "", "I couldn't study, but you will. Promise?")]},
            {'img': 'boy', 'zoom': 'out', 'lines': [('ali_child', "وعدہ ابو!", "", "I promise, Abbu!")]},
        ]},
        {'shots': [
            {'img': 'path', 'voiceover': True, 'lines': [
                ('narrator', "اسکول گاؤں سے بہت دور تھا۔ علی روز پیدل جاتا تھا۔", "", "The school was far from the village. Ali walked there every day."),
                ('narrator', "دھوپ ہو یا بارش، وہ ایک دن بھی نہیں چھوڑتا تھا۔", "", "Sun or rain, he never missed a single day.")]},
            {'img': 'mother', 'lines': [('mother', "علی بیٹا، تھک گئے ہو۔ کھانا کھا لو، پھر پڑھائی کرنا۔", "", "Ali, son, you're tired. Eat first, then study.")]},
            {'img': 'lantern', 'lines': [('ali_child', "امی، بس یہ سبق ختم کر لوں! ابو سے وعدہ کیا ہے۔", "", "Ammi, let me just finish this lesson! I made Abbu a promise.")]},
            {'img': 'mother', 'zoom': 'out', 'lines': [('mother', "اللہ تمہیں کامیاب کرے، میرے بیٹے۔", "", "May Allah grant you success, my son.")]},
        ]},
    ],
    'ending': ['اور یہیں سے شروع ہوا', 'علی کا سفر'],
    'subs': 'en', 'tagline_en': 'Episode 1 — The Village',
    'ending_en': ['And this is where it began', "Ali's Journey"],
    'caption': ("علی کا سفر — قسط ۱: گاؤں 🌾 ایک گاؤں کے بچے کا بڑا خواب۔ Ali's Journey, episode 1: "
                "a village boy with a big dream."),
    'tags': ['#urdu', '#urdustory', '#AliKaSafar', '#pakistan', '#QHAWorld'],
})
