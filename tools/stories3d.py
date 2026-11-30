"""QHA Stories (3D look): short gentle picture stories with Qasim, Huda and Aisha.

Pictures are made for free on this computer with the open SD-Turbo model (tools/gen_images.py),
then tools/make_story3d.py adds slow camera moves, voices, captions and music.
Each scene: prompt (what the picture shows) + lines [(who, text)], who = 'q' | 'h' | 'a' | 'all'.
"""

CREDIT = 'Pictures: made with AI (SD-Turbo). Voices: Piper TTS (synthetic voices)'

STYLE = ('3d pixar style cartoon render, cute, big expressive eyes, bright cheerful kindergarten '
         'classroom, soft warm lighting, high detail')
CHAR = {
    'q': 'cute little boy with short black hair, light brown skin, orange and white striped t-shirt',
    'h': 'cute little girl wearing a teal hijab and a yellow dress',
    'a': 'cute little girl with dark brown skin and two curly hair puffs, teal t-shirt',
}

STORIES = [
    {
        'slug': 'story-lost-teddy',
        'title': 'QHA Stories: The Lost Teddy',
        'topic': 'The Lost Teddy',
        'scenes': [
            {'who': 'h', 'prompt': '{h}, sad face, empty hands, looking around',
             'lines': [('h', "I brought my teddy bear to school today."),
                       ('h', "But now... oh no! Where is my teddy? I can't find it!")]},
            {'who': 'q', 'prompt': '{q}, kind gentle smile, reaching out a hand',
             'lines': [('q', "Don't worry, Huda. We will help you look!"),
                       ('q', "Aisha, let's look everywhere!")]},
            {'who': 'a', 'prompt': '{a}, crouching and looking under a wooden table, curious face',
             'lines': [('a', "Is it under the table? Hmm..."),
                       ('a', "No, not here. Only crayons and paper.")]},
            {'who': 'q', 'prompt': '{q}, looking inside a colorful toy box, curious face',
             'lines': [('q', "Is it in the toy box? Let me see..."),
                       ('q', "No, only blocks and cars.")]},
            {'who': 'a', 'prompt': '{a}, happy, holding up a small brown teddy bear, bookshelf behind',
             'lines': [('a', "Wait! What is that behind the books?"),
                       ('a', "Look! I found it! Here is your teddy, Huda!")]},
            {'who': 'h', 'prompt': '{h}, very happy, hugging a small brown teddy bear',
             'lines': [('h', "My teddy! Thank you, Aisha! Thank you, Qasim!"),
                       ('h', "Alhamdulillah! You are the best friends!")]},
            {'who': 'q', 'prompt': '{q}, big happy smile, waving',
             'lines': [('q', "Helping friends makes everyone happy!"),
                       ('a', "When a friend needs help, we help!"),
                       ('all', "Bye bye! See you next time!")]},
        ],
        'moral': 'We help our friends!',
        'caption': "Huda lost her teddy bear! 🧸 Can Qasim and Aisha help her find it? A little story about helping friends. 💛",
        'tags': ['#kidsstories', '#helping', '#kindness', '#storytime', '#QHAWorld'],
    },
]


def prompt(scene):
    return f"{STYLE}, " + scene['prompt'].format(**CHAR)


def story_episode(k):
    ep = dict(STORIES[k % len(STORIES)])
    tags = ' '.join(ep['tags'])
    ep['yt_title'] = f"{ep['title']} 🌍 QHA World #shorts"
    ep['yt_description'] = (f"{ep['caption']}\n\nNew videos every day on QHA World!\n\n"
                            f"{CREDIT}\n\n{tags} #shorts")
    return ep
