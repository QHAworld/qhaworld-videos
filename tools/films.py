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
