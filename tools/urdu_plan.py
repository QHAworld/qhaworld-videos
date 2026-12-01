"""Plan of 720 Urdu QHA Friends episodes (owner request 2026-12-01: one Urdu video every hour = 720 a month).

Each entry: (category, topic in English). Runs take the next unused entry (state.json `ur_plan_next`) and write
the episode in natural, simple Urdu (tools/friends.py FRIENDS_UR). Categories are interleaved so that
neighbouring episodes are different kinds of video. Never repeat a topic already done in English or Urdu.
"""

ALPHABET = ['ا', 'ب', 'پ', 'ت', 'ٹ', 'ث', 'ج', 'چ', 'ح', 'خ', 'د', 'ڈ', 'ذ', 'ر', 'ڑ', 'ز', 'ژ', 'س', 'ش', 'ص',
            'ض', 'ط', 'ظ', 'ع', 'غ', 'ف', 'ق', 'ک', 'گ', 'ل', 'م', 'ن', 'و', 'ہ', 'ی', 'ے']

C = {
    'alphabet': [f'Urdu letter {x}: three words that start with it' for x in ALPHABET],
    'numbers': [f'The number {n} in Urdu: counting {n} things' for n in range(1, 21)]
               + [f'Counting {a} to {a + 9} in Urdu' for a in range(1, 100, 10)]
               + ['Counting by twos', 'Counting by fives', 'Counting by tens', 'More and less', 'Biggest number game',
                  'Number before and after', 'Adding one more', 'Taking one away', 'Zero means nothing', 'Half and whole'],
    'animals': ['lion', 'elephant', 'cat', 'dog', 'cow', 'goat', 'sheep', 'horse', 'donkey', 'camel', 'rabbit', 'monkey',
                'tiger', 'bear', 'giraffe', 'zebra', 'deer', 'fox', 'wolf', 'squirrel', 'mouse', 'hen', 'duck', 'parrot',
                'peacock', 'crow', 'sparrow', 'pigeon', 'owl', 'eagle', 'fish', 'turtle', 'frog', 'snail', 'butterfly',
                'bee', 'ant', 'ladybird', 'spider', 'crab', 'dolphin', 'whale', 'penguin', 'kangaroo', 'panda',
                'hippo', 'crocodile', 'buffalo', 'markhor (national animal of Pakistan)', 'snow leopard', 'koala',
                'ostrich', 'flamingo', 'octopus', 'starfish', 'seal', 'polar bear', 'hedgehog', 'bat', 'chameleon'],
    'animal themes': ['animal babies', 'animal homes', 'what animals eat', 'animal sounds', 'farm animals',
                      'jungle animals', 'animals that fly', 'animals that swim', 'animals with stripes',
                      'animals with spots', 'big and small animals', 'fast and slow animals', 'animals at night',
                      'animals in the desert', 'animals in the snow', 'pets and how to care for them',
                      'kindness to animals', 'animal tails', 'animal legs counting', 'animals that hop'],
    'fruits': ['apple', 'banana', 'mango', 'orange', 'grapes', 'watermelon', 'guava', 'pomegranate', 'strawberry',
               'pineapple', 'papaya', 'peach', 'pear', 'plum', 'cherry', 'apricot', 'dates', 'figs', 'lychee',
               'coconut', 'lemon', 'melon', 'kiwi', 'jamun', 'chikoo'],
    'vegetables': ['carrot', 'potato', 'tomato', 'onion', 'cucumber', 'spinach', 'peas', 'cauliflower', 'cabbage',
                   'okra', 'pumpkin', 'eggplant', 'corn', 'radish', 'turnip', 'beans', 'capsicum', 'garlic', 'ginger',
                   'bitter gourd', 'bottle gourd', 'mushroom', 'lettuce', 'beetroot', 'sweet potato'],
    'colors and shapes': ['red things', 'blue things', 'yellow things', 'green things', 'orange things',
                          'purple things', 'pink things', 'white things', 'black things', 'brown things',
                          'mixing colors', 'colors of the rainbow', 'circle', 'square', 'triangle', 'rectangle',
                          'star shape', 'heart shape', 'oval', 'diamond shape', 'shapes in our home', 'shapes outside'],
    'body': ['eyes', 'ears', 'nose', 'mouth and teeth', 'hands and fingers', 'feet and toes', 'hair', 'head and face',
             'arms and legs', 'heart', 'tummy', 'our five senses', 'left and right hand', 'growing taller',
             'keeping our body clean'],
    'family': ['mother', 'father', 'brother', 'sister', 'grandfather (dada/nana)', 'grandmother (dadi/nani)',
               'uncle and aunt', 'cousins', 'baby in the family', 'family dinner', 'helping at home', 'family picture'],
    'good manners': ['saying Assalamu alaikum', 'saying thank you (shukriya)', 'saying sorry', 'saying please',
                     'sharing toys', 'taking turns', 'waiting in line', 'listening to elders', 'respecting teachers',
                     'Bismillah before eating', 'Alhamdulillah after eating', 'eating with the right hand',
                     'not wasting food', 'speaking softly', 'telling the truth', 'keeping promises',
                     'helping a friend', 'being patient', 'saying Insha Allah', 'saying Masha Allah',
                     'visiting a sick friend', 'welcoming guests', 'knocking before entering', 'cleaning up toys',
                     'being kind to neighbours', 'smiling is kindness', 'forgiving friends', 'not making fun of others',
                     'saying good words', 'thanking Allah for food', 'caring for plants', 'keeping the mosque clean',
                     'respecting parents', 'helping grandparents', 'gentle hands', 'asking before taking',
                     'returning what we borrow', 'saying excuse me', 'being brave', 'helping the new child in class'],
    'habits': ['brushing teeth', 'washing hands', 'taking a bath', 'combing hair', 'cutting nails', 'drinking water',
               'eating breakfast', 'sleeping early', 'waking up early', 'making the bed', 'packing the school bag',
               'putting shoes in place', 'wearing clean clothes', 'eating vegetables', 'exercising',
               'playing outside', 'reading a book', 'tidying the room', 'covering mouth when sneezing',
               'wearing a jacket in winter', 'sun cap in summer', 'washing fruit before eating', 'chewing food well',
               'sitting straight', 'less screen time', 'helping set the table', 'watering plants',
               'feeding the bird', 'saying the bedtime dua', 'getting ready for school'],
    'vehicles': ['car', 'bus', 'train', 'aeroplane', 'bicycle', 'motorbike', 'rickshaw', 'boat', 'ship', 'truck',
                 'fire engine', 'ambulance', 'police car', 'helicopter', 'tractor', 'school van', 'taxi',
                 'horse cart (tanga)', 'rocket', 'submarine'],
    'jobs': ['doctor', 'nurse', 'teacher', 'farmer', 'baker', 'police officer', 'firefighter', 'pilot', 'driver',
             'tailor', 'carpenter', 'shopkeeper', 'cook', 'postman', 'gardener', 'dentist', 'painter', 'builder',
             'scientist', 'fisherman', 'barber', 'electrician', 'plumber', 'vet', 'librarian', 'cleaner',
             'cricketer', 'astronaut', 'engineer', 'potter'],
    'places': ['home', 'school', 'mosque', 'park', 'hospital', 'market', 'zoo', 'farm', 'beach', 'library',
               'bakery', 'post office', 'airport', 'railway station', 'playground', 'garden', 'kitchen', 'bedroom',
               'bathroom', 'village', 'city', 'mountains', 'river side', 'desert', 'forest'],
    'home things': ['chair', 'table', 'bed', 'cup', 'plate', 'spoon', 'clock', 'lamp', 'fan', 'door', 'window',
                    'pillow', 'blanket', 'mirror', 'broom', 'bucket', 'fridge', 'oven', 'television', 'telephone',
                    'carpet', 'curtains', 'cupboard', 'key and lock', 'umbrella', 'basket', 'jug and glass',
                    'tea pot', 'soap and towel', 'toothbrush'],
    'school things': ['book', 'pencil', 'eraser', 'sharpener', 'ruler', 'crayons', 'notebook', 'school bag',
                      'lunch box', 'water bottle', 'blackboard', 'scissors', 'glue', 'globe', 'paint brush',
                      'teacher desk', 'school bell', 'uniform', 'library card', 'colouring book'],
    'clothes': ['shirt', 'shalwar kameez', 'trousers', 'frock', 'cap', 'socks', 'shoes', 'sandals', 'sweater',
                'jacket', 'scarf', 'gloves', 'raincoat', 'pyjamas', 'school uniform', 'Eid clothes', 'dupatta',
                'waistcoat', 'boots', 'clothes for hot and cold weather'],
    'weather and seasons': ['sunny day', 'rainy day', 'cloudy day', 'windy day', 'snowy day', 'thunder and lightning',
                            'rainbow', 'fog', 'summer', 'winter', 'spring', 'autumn', 'monsoon', 'hot and cold',
                            'what to wear in each weather'],
    'time': ['days of the week', 'months of the year', 'morning', 'afternoon', 'evening', 'night', 'yesterday today tomorrow',
             'reading a clock', 'birthdays', 'calendar', 'Friday (Jumma) day', 'weekend', 'early and late',
             'long time and short time', 'minutes and hours'],
    'nature': ['sun', 'moon', 'stars', 'sky', 'clouds', 'rain drops', 'river', 'sea', 'mountain', 'tree', 'flower',
               'leaf', 'seed to plant', 'grass', 'rocks and stones', 'sand', 'water', 'fire safety', 'wind',
               'earth our home', 'rose', 'sunflower', 'jasmine (national flower of Pakistan)', 'cactus', 'forest',
               'waterfall', 'island', 'volcano', 'cave', 'lake'],
    'space': ['planets', 'the earth spins', 'the moon shapes', 'astronauts', 'rocket to the moon', 'sun is a star',
              'mars the red planet', 'saturn rings', 'shooting star', 'telescope', 'day and night', 'gravity'],
    'sea life': ['shark', 'jellyfish', 'sea horse', 'clownfish', 'coral reef', 'shells', 'lobster', 'squid',
                 'sea turtle', 'walrus', 'stingray', 'eel', 'shrimp', 'pearl oyster', 'sea birds',
                 'keeping the sea clean', 'fishing boats', 'waves', 'deep sea', 'tide pools'],
    'birds': ['hoopoe', 'kingfisher', 'woodpecker', 'swan', 'goose', 'hummingbird', 'myna', 'cuckoo (koel)',
              'chukar (national bird of Pakistan)', 'vulture', 'falcon', 'stork', 'heron', 'nightingale (bulbul)',
              'turkey', 'bird nests', 'eggs that hatch', 'feathers', 'birds migrate', 'feeding birds in winter'],
    'insects': ['firefly', 'grasshopper', 'dragonfly', 'caterpillar', 'mosquito', 'housefly', 'cricket insect',
                'beetle', 'moth', 'termite', 'honey from bees', 'ant colony', 'silkworm', 'earthworm', 'insects help plants'],
    'opposites': ['big and small', 'hot and cold', 'up and down', 'in and out', 'open and close', 'day and night',
                  'happy and sad', 'fast and slow', 'tall and short', 'full and empty', 'wet and dry', 'clean and dirty',
                  'loud and quiet', 'heavy and light', 'old and new', 'near and far', 'soft and hard',
                  'push and pull', 'thick and thin', 'first and last'],
    'feelings': ['happy', 'sad', 'angry and calming down', 'scared', 'surprised', 'excited', 'tired', 'shy', 'proud',
                 'worried', 'missing someone', 'feeling grateful', 'feeling bored', 'feeling sorry', 'feeling loved'],
    'games and sports': ['cricket', 'football', 'hockey (national game of Pakistan)', 'kabaddi', 'hide and seek',
                         'kite flying', 'swimming', 'running race', 'skipping rope', 'ludo', 'puzzles', 'building blocks',
                         'marbles (kanche)', 'badminton', 'cycling', 'gilli danda', 'musical chairs',
                         'tag (pakran pakrai)', 'playing fair', 'winning and losing nicely'],
    'food': ['roti', 'rice', 'daal', 'milk', 'eggs', 'yogurt (dahi)', 'honey', 'bread and butter', 'paratha', 'halwa',
             'kheer', 'samosa', 'pakora', 'lassi', 'fruit chaat', 'biryani', 'soup', 'sandwich', 'healthy snacks',
             'sweet things in small amounts'],
    'positions and sizes': ['on and under', 'in front and behind', 'next to', 'between', 'inside and outside',
                            'above and below', 'left and right', 'long and short', 'wide and narrow', 'more and fewer'],
    'safety': ['crossing the road', 'traffic lights', 'seat belt', 'hot stove', 'sharp things', 'holding hands outside',
               'not talking to strangers', 'staying near parents in the market', 'water safety', 'helmet on the bike',
               'calling for help', 'electric plugs', 'medicine only from parents', 'fire drill', 'playground safety'],
    'Pakistan and culture': ['Pakistan flag', 'Independence Day (14 August)', 'Eid ul Fitr', 'Eid ul Adha', 'Ramadan',
                             'Quaid-e-Azam', 'Allama Iqbal', 'national anthem respect', 'Lahore', 'Karachi', 'Islamabad',
                             'Peshawar', 'Quetta', 'K2 mountain', 'Indus river', 'truck art colors', 'Pakistani food',
                             'visiting the village', 'wedding (shaadi) colors', 'Urdu our language'],
    "Allah's creation": ['Allah made the sun and moon', 'Allah made the animals', 'Allah made the flowers',
                         'Allah made the rain', 'Allah made us', 'thank Allah for water', 'thank Allah for food',
                         'thank Allah for family', 'the beautiful sky', 'the oceans', 'the mountains', 'the seasons',
                         'our eyes to see', 'our ears to hear', 'everything has a pair'],
}


# topics already made in English (no Urdu versions of English episodes – owner request)
EXCLUDE = {'animal sounds', 'saying sorry', 'sharing toys', 'big and small', 'big and small animals',
           'helping a friend', 'animals that fly', 'farm animals'}


def build():
    seen = set()
    cats = []
    for k, items in C.items():
        keep = []
        for t in items:
            if t in EXCLUDE or t in seen:
                continue
            seen.add(t); keep.append(t)
        cats.append((k, keep))
    idx = {k: 0 for k, _ in cats}
    plan = []
    while True:
        added = False
        for k, items in cats:
            if idx[k] < len(items):
                plan.append((k, items[idx[k]])); idx[k] += 1; added = True
        if not added:
            break
    # fill to 720 with quiz / review episodes over the categories
    q = 1
    while len(plan) < 720:
        for k, _ in cats:
            if len(plan) >= 720:
                break
            plan.append(('quiz', f'Quiz game {q}: guess the {k}'))
        q += 1
    return plan[:720]


PLAN = build()

if __name__ == '__main__':
    from collections import Counter
    print(len(PLAN), len(set(t for _, t in PLAN)))
    print(Counter(c for c, _ in PLAN).most_common())
    for i in range(0, 720, 90):
        print(i, PLAN[i])
