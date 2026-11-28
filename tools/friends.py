"""QHA Friends episodes: three kids (Qasim, Huda, Aisha) learning from each other.

Each line: (who, text, prop, wait, board)
  who  : 'q' Qasim, 'h' Huda, 'a' Aisha, 'all' everyone
  prop : Twemoji code shown big above the kids (None keeps the previous one, '' hides it)
  prop may be 'CODExN' to show N copies (counting), e.g. '1f388x3'
  wait : extra pause after the line in seconds (used after questions so kids can answer)
  board: short chalk text written under the picture (None keeps it; a new prop clears it)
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
        'slug': 'friends-weather',
        'title': 'QHA Friends: What Is the Weather?',
        'topic': 'The Weather',
        'lines': [
            ('a', "Good morning, friends! Let's look out of the window!", '', 0.1, None),
            ('h', "Today we are learning about the weather!", None, 0.1, None),
            ('q', "Yay! Weather is so much fun!", None, 0.3, None),
            ('h', "Qasim, what is this? It is hot and bright!", '2600', 1.6, None),
            ('q', "It's the sun! The sun is sunny and warm!", None, 0.3, 'Sunny'),
            ('q', "Aisha, what is this? It is white and fluffy!", '2601', 1.6, None),
            ('a', "It's a cloud! The sky is cloudy!", None, 0.3, 'Cloudy'),
            ('a', "Huda, when it rains, what do we need?", '2602', 1.6, None),
            ('h', "An umbrella! It keeps us dry in the rain!", None, 0.3, 'Rainy'),
            ('q', "And after the rain, what can we see in the sky?", '1f308', 1.6, None),
            ('all', "A rainbow!", None, 0.3, 'Rainbow'),
            ('h', "At night, what shines in the dark sky?", '1f319', 1.6, None),
            ('a', "The moon! Good night, moon!", None, 0.3, 'Night'),
            ('q', "Sunny, cloudy, rainy, rainbow and night!", '', 0.2, None),
            ('h', "What is the weather today where you are?", None, 1.2, None),
            ('all', "Bye bye! See you next time!", None, 0.6, None),
        ],
        'caption': "Sunny, cloudy, rainy or a rainbow? ☀️☁️☂️🌈 Learn the weather with Qasim, Huda and Aisha!",
        'tags': ['#weather', '#learnenglish', '#kidslearning', '#toddlers', '#QHAWorld'],
    },
    {
        'slug': 'friends-counting',
        'title': "QHA Friends: Let's Count to Five!",
        'topic': 'Counting 1 to 5',
        'lines': [
            ('q', "Hello friends! Are you ready to count?", '', 0.1, None),
            ('a', "Yes! Let's count together, one to five!", None, 0.3, None),
            ('h', "Aisha, how many stars do you see?", '2b50x1', 1.6, None),
            ('a', "One! One star!", None, 0.3, '1  one'),
            ('a', "Qasim, how many balloons?", '1f388x2', 1.6, None),
            ('q', "One, two! Two balloons!", None, 0.3, '2  two'),
            ('q', "Huda, how many butterflies?", '1f98bx3', 1.6, None),
            ('h', "One, two, three! Three butterflies!", None, 0.3, '3  three'),
            ('h', "Everybody, how many fish?", '1f41fx4', 1.6, None),
            ('all', "One, two, three, four! Four fish!", None, 0.3, '4  four'),
            ('a', "And how many apples? Let's count!", '1f34ex5', 1.6, None),
            ('all', "One, two, three, four, five! Five apples!", None, 0.3, '5  five'),
            ('q', "Great counting, friends!", '', 0.1, None),
            ('h', "Can you count your fingers? One to five!", None, 1.2, None),
            ('all', "Bye bye! See you next time!", None, 0.6, None),
        ],
        'caption': "Count from 1 to 5 with Qasim, Huda and Aisha! ⭐🎈🦋🐟🍎",
        'tags': ['#counting', '#numbers', '#123', '#kidslearning', '#QHAWorld'],
    },
    {
        'slug': 'friends-kind-words',
        'title': 'QHA Friends: Kind Words',
        'topic': 'Kind Words',
        'lines': [
            ('h', "Hello friends! Today we learn kind words!", '', 0.1, None),
            ('q', "Kind words make everyone happy!", None, 0.1, None),
            ('a', "Qasim, I have a present for you!", '1f381', 0.4, None),
            ('q', "Wow! What do we say when we get a gift?", None, 1.6, None),
            ('all', "Thank you!", None, 0.3, 'Thank you!'),
            ('h', "Aisha, can I have the book, please?", '1f4d6', 0.4, None),
            ('a', "Yes! Here you are, Huda.", None, 0.2, 'Please'),
            ('q', "Oops! I stepped on your foot! What do I say?", '', 1.6, None),
            ('h', "Sorry! We say sorry when we make a mistake.", None, 0.3, 'Sorry'),
            ('a', "And when we meet our friends, what do we say?", '270b', 1.6, None),
            ('all', "Hello! Assalamu alaikum!", None, 0.3, 'Hello!'),
            ('q', "Please, thank you, sorry and hello!", '', 0.2, None),
            ('h', "Which kind word will you use today?", None, 1.2, None),
            ('all', "Bye bye! See you next time!", None, 0.6, None),
        ],
        'caption': "Please, thank you, sorry and hello! 🎁📖👋 Learn kind words with Qasim, Huda and Aisha.",
        'tags': ['#kindwords', '#goodmanners', '#kidslearning', '#preschool', '#QHAWorld'],
    },
    {
        'slug': 'friends-mealtime-manners',
        'title': 'QHA Friends: Mealtime Manners',
        'topic': 'Mealtime Manners',
        'lines': [
            ('q', "Hello friends! Today we learn mealtime manners!", '', 0.1, None),
            ('a', "Yummy! I love snack time!", None, 0.3, None),
            ('a', "First, we wash our hands before we eat!", None, 0.2, 'Wash hands'),
            ('h', "Aisha, what do we say before we eat?", '1f34e', 1.6, None),
            ('all', "Bismillah!", None, 0.3, 'Bismillah'),
            ('h', "Qasim, which hand do we use to eat?", '270b', 1.6, None),
            ('q', "Our right hand!", None, 0.3, 'Right hand'),
            ('q', "Aisha, I have juice. Do you want some?", '1f9c3', 0.3, None),
            ('a', "Yes, please! Thank you, Qasim!", None, 0.3, 'Share'),
            ('a', "We eat slowly and we finish our food.", '1f349', 0.2, 'No waste'),
            ('h', "And when we finish eating, what do we say?", None, 1.6, None),
            ('all', "Al-hamdu-lillah!", None, 0.3, 'Alhamdulillah'),
            ('q', "Bismillah, right hand, share, and Alhamdulillah!", '', 0.2, None),
            ('h', "Good manners make our tummies and hearts happy!", None, 0.1, None),
            ('all', "Bye bye! See you next time!", None, 0.6, None),
        ],
        'caption': "Bismillah before we eat, Alhamdulillah after! 🍎🧃🍉 Learn mealtime manners with Qasim, Huda and Aisha.",
        'tags': ['#goodmanners', '#islamickids', '#bismillah', '#kidslearning', '#QHAWorld'],
    },
    {
        'slug': 'friends-fruit-colors',
        'title': 'QHA Friends: Fruit Colors',
        'topic': 'Fruit Colors',
        'lines': [
            ('h', "Hi friends! I'm Huda.", '', 0.1, None),
            ('q', "I'm Qasim!", None, 0.1, None),
            ('a', "And I'm Aisha! Let's play a fruit color game!", None, 0.3, None),
            ('q', "Aisha, what color is this apple?", '1f34e', 1.6, None),
            ('a', "Red! The apple is red!", None, 0.3, 'Red apple'),
            ('a', "Huda, what color is the banana?", '1f34c', 1.6, None),
            ('h', "Yellow! Bananas are yellow.", None, 0.3, 'Yellow banana'),
            ('h', "Qasim, what color are the grapes?", '1f347', 1.6, None),
            ('q', "Hmm... purple! Purple grapes!", None, 0.3, 'Purple grapes'),
            ('q', "Everybody, what color is the orange?", '1f34a', 1.6, None),
            ('all', "Orange!", None, 0.3, 'Orange orange'),
            ('a', "Huda, what color is the strawberry?", '1f353', 1.6, None),
            ('h', "Red! Red and yummy!", None, 0.3, 'Red strawberry'),
            ('q', "So many colorful fruits!", '', 0.2, None),
            ('a', "Which fruit do you like best?", None, 1.2, None),
            ('all', "Bye bye! See you next time!", None, 0.6, None),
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
