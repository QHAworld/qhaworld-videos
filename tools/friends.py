"""QHA Friends episodes: three kids (Qasim, Huda, Aisha) learning from each other.

Each line: (who, text, prop, wait)
  who  : 'q' Qasim, 'h' Huda, 'a' Aisha, 'all' everyone
  prop : Twemoji code shown big above the kids (None keeps the previous one, '' hides it)
  wait : extra pause after the line in seconds (used after questions so kids can answer)
"""

CREDIT = 'Graphics: Twemoji by Twitter/X, CC-BY 4.0'

FRIENDS = [
    {
        'slug': 'friends-fruit-colors',
        'title': 'QHA Friends: Fruit Colors',
        'topic': 'Fruit colors',
        'lines': [
            ('h', "Hi friends! I'm Huda.", '', 0.1),
            ('q', "I'm Qasim!", None, 0.1),
            ('a', "And I'm Aisha! Let's play a color game!", None, 0.3),
            ('q', "Aisha, what color is this apple?", '1f34e', 1.6),
            ('a', "Red! The apple is red!", None, 0.3),
            ('a', "Huda, what color is the banana?", '1f34c', 1.6),
            ('h', "Yellow! Bananas are yellow.", None, 0.3),
            ('h', "Qasim, what color are the grapes?", '1f347', 1.6),
            ('q', "Hmm... purple!", None, 0.1),
            ('h', "Yes! Purple grapes!", None, 0.3),
            ('a', "Learning with friends is fun!", '', 0.1),
            ('all', "Bye bye! See you next time!", None, 0.6),
        ],
        'caption': ("Qasim, Huda and Aisha play a fruit color game! 🍎🍌🍇 "
                    "Can you answer before they do?"),
        'tags': ['#colors', '#learncolors', '#kidslearning', '#toddlers', '#QHAWorld'],
    },
]


def friends_episode(k):
    ep = dict(FRIENDS[k % len(FRIENDS)])
    tags = ' '.join(ep['tags'])
    ep['yt_title'] = f"{ep['title']} 🌍 QHA World #shorts"
    ep['yt_description'] = (f"{ep['caption']}\n\nNew learning videos every few days on QHA World!\n\n"
                            f"{CREDIT}\nVoices: Piper TTS (synthetic voices)\n\n{tags} #shorts")
    return ep
