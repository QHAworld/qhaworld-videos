"""QHA Stories (3D look): short gentle stories with Qasim, Huda and Aisha all on screen together.

The kids are a FIXED cast (tools/cast3d/q.png, h.png, a.png – cut-out 3D-style pictures made once),
so they look the same in every story. Per story only the backgrounds ("places") and small props are
made with the free SD-Turbo model (tools/gen_images.py). tools/make_story3d.py animates the kids
(breathing, swaying, blinking, bouncing and mouth moving with the voice), adds captions and music.

Story shape:
  places: list of background descriptions (no people)
  props : dict name -> description of a small object (shown floating above the kids)
  scenes: {'place': index, 'prop': name or None, 'lines': [(who, text), ...]}, who = 'q' | 'h' | 'a' | 'all'
"""

CREDIT = 'Pictures: made with AI (SD-Turbo). Voices: Piper TTS (synthetic voices)'

STYLE = '3d pixar style cartoon render, bright and cheerful, soft warm lighting, high detail'

STORIES = [
    {
        'slug': 'story-lost-teddy',
        'title': 'QHA Stories: The Lost Teddy',
        'topic': 'The Lost Teddy',
        'places': [
            'empty bright kindergarten classroom with small tables, chairs and big windows, no people',
            'empty cozy classroom reading corner with a bookshelf full of books and a colorful toy box, no people',
        ],
        'props': {'teddy': 'a small cute brown teddy bear, sitting, isolated on a plain white background'},
        'scenes': [
            {'place': 0, 'prop': None, 'lines': [
                ('h', "I brought my teddy bear to school today."),
                ('h', "But now... oh no! Where is my teddy? I can't find it!")]},
            {'place': 0, 'prop': None, 'lines': [
                ('q', "Don't worry, Huda. We will help you look!"),
                ('a', "Yes! Let's look everywhere!")]},
            {'place': 0, 'prop': None, 'lines': [
                ('a', "Is it under the table? Hmm..."),
                ('a', "No, not here. Only crayons and paper.")]},
            {'place': 1, 'prop': None, 'lines': [
                ('q', "Is it in the toy box? Let me see..."),
                ('q', "No, only blocks and cars.")]},
            {'place': 1, 'prop': 'teddy', 'lines': [
                ('a', "Wait! What is that behind the books?"),
                ('a', "Look! I found it! Here is your teddy, Huda!")]},
            {'place': 1, 'prop': 'teddy', 'lines': [
                ('h', "My teddy! Thank you, Aisha! Thank you, Qasim!"),
                ('h', "Alhamdulillah! You are the best friends!")]},
            {'place': 1, 'prop': None, 'lines': [
                ('q', "Helping friends makes everyone happy!"),
                ('a', "When a friend needs help, we help!"),
                ('all', "Bye bye! See you next time!")]},
        ],
        'moral': 'We help our friends!',
        'caption': "Huda lost her teddy bear! 🧸 Can Qasim and Aisha help her find it? A little story about helping friends. 💛",
        'tags': ['#kidsstories', '#helping', '#kindness', '#storytime', '#QHAWorld'],
    },
    {
        'slug': 'story-rainy-day',
        'title': 'QHA Stories: The Rainy Day',
        'topic': 'The Rainy Day',
        'places': [
            'empty school entrance on a rainy day, wet path, puddles, raindrops, green trees, no people',
            'empty cozy kindergarten classroom with big windows showing rain outside, warm lamps, no people',
        ],
        'props': {'umbrella': 'a bright yellow open umbrella, isolated on a plain white background'},
        'scenes': [
            {'place': 0, 'prop': None, 'lines': [
                ('a', "Oh no! It's raining so much!"),
                ('a', "And I forgot my umbrella at home.")]},
            {'place': 0, 'prop': 'umbrella', 'lines': [
                ('q', "Don't worry, Aisha! Come under my umbrella."),
                ('q', "There is room for two!")]},
            {'place': 0, 'prop': 'umbrella', 'lines': [
                ('h', "Wait for me! Can I come too?"),
                ('q', "Yes! Squeeze in, Huda! Now we are three!")]},
            {'place': 0, 'prop': 'umbrella', 'lines': [
                ('a', "Hee hee! Splash, splash in the puddles!"),
                ('h', "Be careful! Let's walk slowly together.")]},
            {'place': 1, 'prop': None, 'lines': [
                ('h', "We made it to class! We are only a little wet."),
                ('a', "Thank you, Qasim! You shared your umbrella.")]},
            {'place': 1, 'prop': None, 'lines': [
                ('q', "Alhamdulillah! Sharing makes the rain fun!"),
                ('a', "Next time, I will share with you!"),
                ('all', "Bye bye! See you next time!")]},
        ],
        'moral': 'Sharing is caring!',
        'caption': "Aisha forgot her umbrella! ☔ Will her friends help? A little story about sharing on a rainy day. 💛",
        'tags': ['#kidsstories', '#sharing', '#rainyday', '#storytime', '#QHAWorld'],
    },
    {
        'slug': 'story-little-seed',
        'title': 'QHA Stories: The Little Seed',
        'topic': 'The Little Seed',
        'places': [
            'empty sunny school vegetable garden with small soil beds, a wooden fence and green bushes, no people',
            'empty sunny school garden with rows of small green plants and colorful flowers, blue sky, no people',
        ],
        'props': {'sprout': 'a small terracotta flower pot with a tiny green sprout with two leaves, isolated on a plain white background'},
        'scenes': [
            {'place': 0, 'prop': None, 'lines': [
                ('h', "Look! I planted a little seed in this pot."),
                ('a', "Bismillah! Let's give it some water."),
            ]},
            {'place': 0, 'prop': None, 'lines': [
                ('q', "Hmm. I don't see a plant yet."),
                ('q', "Why is it not growing, Huda?"),
            ]},
            {'place': 0, 'prop': None, 'lines': [
                ('h', "Seeds need time, Qasim. We have to be patient."),
                ('a', "And sunshine, and a little water every day."),
            ]},
            {'place': 0, 'prop': None, 'lines': [
                ('q', "Every day I will give it a little drink!"),
                ('h', "And we will wait and wait."),
            ]},
            {'place': 1, 'prop': 'sprout', 'lines': [
                ('a', "Wow! Look! Two tiny green leaves!"),
                ('q', "It grew! Our little seed grew!"),
            ]},
            {'place': 1, 'prop': None, 'lines': [
                ('h', "Alhamdulillah! Waiting was worth it."),
                ('q', "Being patient is good, just like the seed!"),
                ('all', "Bye bye! See you next time!"),
            ]},
        ],
        'moral': 'Be patient!',
        'caption': "Qasim, Huda and Aisha plant a little seed 🌱 Why isn't it growing yet? A gentle story about being patient. ☀️💧",
        'tags': ['#kidsstories', '#patience', '#gardening', '#storytime', '#QHAWorld'],
    },
]


def place_prompt(s):
    return f'{STYLE}, {s}'


def prop_prompt(s):
    return f'{STYLE}, {s}'


def story_episode(k):
    ep = dict(STORIES[k % len(STORIES)])
    tags = ' '.join(ep['tags'])
    ep['yt_title'] = f"{ep['title']} 🌍 QHA World #shorts"
    ep['yt_description'] = (f"{ep['caption']}\n\nNew videos every day on QHA World!\n\n"
                            f"{CREDIT}\n\n{tags} #shorts")
    return ep
