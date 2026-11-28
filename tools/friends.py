"""QHA Friends episodes: three kids (Qasim, Huda, Aisha) learning from each other.

Each line: (who, text, prop, wait)
  who  : 'q' Qasim, 'h' Huda, 'a' Aisha, 'all' everyone
  prop : Twemoji code shown big above the kids (None keeps the previous one, '' hides it)
  wait : extra pause after the line in seconds (used after questions so kids can answer)
"""

CREDIT = 'Graphics: Twemoji by Twitter/X, CC-BY 4.0'

FRIENDS = [
    {
        'slug': 'friends-animal-sounds',
        'title': 'QHA Friends: Animal Sounds',
        'topic': 'Animal Sounds',
        'lines': [
            ('h', "Good morning, friends! Welcome to our class!", '', 0.1, None),
            ('q', "Today we are learning animal sounds!", None, 0.1, None),
            ('a', "Yay! I love animals! Let's start!", None, 0.3, None),
            ('q', "Aisha, what does the cat say?", '1f431', 1.6, None),
            ('a', "The cat says meow! Meow, meow!", None, 0.3, 'Cat: Meow!'),
            ('a', "Huda, what does the dog say?", '1f436', 1.6, None),
            ('h', "Woof, woof! The dog says woof!", None, 0.3, 'Dog: Woof!'),
            ('h', "Qasim, what does the duck say?", '1f986', 1.6, None),
            ('q', "Quack, quack! The duck says quack!", None, 0.3, 'Duck: Quack!'),
            ('q', "Huda, what does the sheep say?", '1f411', 1.6, None),
            ('h', "Baa, baa! The sheep says baa!", None, 0.3, 'Sheep: Baa!'),
            ('q', "Aisha, what does the frog say?", '1f438', 1.6, None),
            ('a', "Ribbit, ribbit! The frog says ribbit!", None, 0.3, 'Frog: Ribbit!'),
            ('a', "And the lion? Everybody, what does the lion say?", '1f981', 1.4, None),
            ('all', "Roar!", None, 0.4, 'Lion: Roar!'),
            ('q', "Wow! We learned so many animal sounds!", '', 0.1, None),
            ('h', "Which animal do you like best?", None, 1.2, None),
            ('a', "Learning with friends is fun!", None, 0.1, None),
            ('all', "Bye bye! See you next time!", None, 0.6, None),
        ],
        'caption': ("Qasim, Huda and Aisha learn animal sounds in class! 🐱🐶🦆🐑🦁 "
                    "Can you make the sounds with them?"),
        'tags': ['#animalsounds', '#animals', '#kidslearning', '#toddlers', '#QHAWorld'],
    },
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
