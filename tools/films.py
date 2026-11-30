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
