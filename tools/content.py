"""Episode list for QHA World learning videos.

Each episode is a dict with: id, series, title, items, and post text.
episode(n) returns episode number n (0-based); the list repeats after the end
with a new run number so titles stay unique.
"""

ABC = [
    ('A', 'Apple', '1f34e'), ('B', 'Banana', '1f34c'), ('C', 'Cat', '1f431'),
    ('D', 'Dog', '1f436'), ('E', 'Elephant', '1f418'), ('F', 'Fish', '1f41f'),
    ('G', 'Grapes', '1f347'), ('H', 'House', '1f3e0'), ('I', 'Ice cream', '1f366'),
    ('J', 'Juice', '1f9c3'), ('K', 'Kite', '1fa81'), ('L', 'Lion', '1f981'),
    ('M', 'Moon', '1f319'), ('N', 'Nest', '1faba'), ('O', 'Orange', '1f34a'),
    ('P', 'Penguin', '1f427'), ('Q', 'Queen', '1f478'), ('R', 'Rainbow', '1f308'),
    ('S', 'Sun', '2600'), ('T', 'Tree', '1f333'), ('U', 'Umbrella', '2602'),
    ('V', 'Violin', '1f3bb'), ('W', 'Watermelon', '1f349'), ('X', 'X-ray', '1fa7b'),
    ('Y', 'Yo-yo', '1fa80'), ('Z', 'Zebra', '1f993'),
]

ARABIC = [
    ('أ', 'ألف', 'أرنب', 'Rabbit', '1f407'), ('ب', 'باء', 'بطة', 'Duck', '1f986'),
    ('ت', 'تاء', 'تفاحة', 'Apple', '1f34e'), ('ث', 'ثاء', 'ثعلب', 'Fox', '1f98a'),
    ('ج', 'جيم', 'جمل', 'Camel', '1f42b'), ('ح', 'حاء', 'حصان', 'Horse', '1f40e'),
    ('خ', 'خاء', 'خروف', 'Sheep', '1f411'), ('د', 'دال', 'دب', 'Bear', '1f43b'),
    ('ذ', 'ذال', 'ذرة', 'Corn', '1f33d'), ('ر', 'راء', 'ريشة', 'Feather', '1fab6'),
    ('ز', 'زاي', 'زرافة', 'Giraffe', '1f992'), ('س', 'سين', 'سمكة', 'Fish', '1f41f'),
    ('ش', 'شين', 'شمس', 'Sun', '2600'), ('ص', 'صاد', 'صاروخ', 'Rocket', '1f680'),
    ('ض', 'ضاد', 'ضفدع', 'Frog', '1f438'), ('ط', 'طاء', 'طائرة', 'Airplane', '2708'),
    ('ظ', 'ظاء', 'ظرف', 'Envelope', '2709'), ('ع', 'عين', 'عنب', 'Grapes', '1f347'),
    ('غ', 'غين', 'غيمة', 'Cloud', '2601'), ('ف', 'فاء', 'فيل', 'Elephant', '1f418'),
    ('ق', 'قاف', 'قمر', 'Moon', '1f319'), ('ك', 'كاف', 'كتاب', 'Book', '1f4d6'),
    ('ل', 'لام', 'ليمون', 'Lemon', '1f34b'), ('م', 'ميم', 'موز', 'Banana', '1f34c'),
    ('ن', 'نون', 'نحلة', 'Bee', '1f41d'), ('ه', 'هاء', 'هدية', 'Gift', '1f381'),
    ('و', 'واو', 'وردة', 'Rose', '1f339'), ('ي', 'ياء', 'يد', 'Hand', '270b'),
]

COLORS = [
    [('Red', '#E53935', '1f34e'), ('Yellow', '#F9A825', '1f34c'), ('Green', '#43A047', '1f438'),
     ('Blue', '#1E88E5', '1f433'), ('Orange', '#FB8C00', '1f34a')],
    [('Purple', '#8E24AA', '1f347'), ('Pink', '#EC407A', '1f338'), ('Brown', '#6D4C41', '1f43b'),
     ('Black', '#212121', '1f3b1'), ('Red', '#E53935', '1f353')],
]

SHAPES = [
    [('Circle', 'circle', '#E53935'), ('Square', 'square', '#1E88E5'),
     ('Triangle', 'triangle', '#43A047'), ('Star', 'star', '#F9A825')],
    [('Heart', 'heart', '#EC407A'), ('Rectangle', 'rectangle', '#8E24AA'),
     ('Diamond', 'diamond', '#FB8C00'), ('Oval', 'oval', '#00897B')],
]

NUM_WORDS = ['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten']
NUM_AR = ['صفر', 'واحد', 'اثنان', 'ثلاثة', 'أربعة', 'خمسة', 'ستة', 'سبعة', 'ثمانية', 'تسعة', 'عشرة']
NUMBERS = [
    (1, 5, '2b50', 'stars'), (6, 10, '1f388', 'balloons'),
    (1, 5, '1f424', 'chicks'), (6, 10, '1f98b', 'butterflies'),
]


def chunks(xs, n):
    return [xs[i:i + n] for i in range(0, len(xs), n)]


def build():
    eps = []
    abc = chunks(ABC, 3)
    ar = chunks(ARABIC, 3)
    rot = ['colors', 'abc', 'numbers', 'arabic', 'shapes', 'abc', 'numbers', 'arabic']
    ci = si = ni = ai = bi = 0
    k = 0
    while bi < len(abc) or ai < len(ar):
        s = rot[k % len(rot)]
        k += 1
        if s == 'abc' and bi < len(abc):
            g = abc[bi]; bi += 1
            eps.append(dict(series='abc', items=g,
                            title=f"ABC with QHA: {g[0][0]} to {g[-1][0]}"))
        elif s == 'arabic' and ai < len(ar):
            g = ar[ai]; ai += 1
            eps.append(dict(series='arabic', items=g,
                            title="Arabic letters: " + " ".join(x[0] for x in g)))
        elif s == 'colors':
            g = COLORS[ci % len(COLORS)]; ci += 1
            eps.append(dict(series='colors', items=g, title=f"What color is this? Colors quiz #{ci}"))
        elif s == 'shapes':
            g = SHAPES[si % len(SHAPES)]; si += 1
            eps.append(dict(series='shapes', items=g, title=f"Learn shapes with QHA #{si}"))
        elif s == 'numbers':
            a, b, icon, noun = NUMBERS[ni % len(NUMBERS)]; ni += 1
            eps.append(dict(series='numbers', items=list(range(a, b + 1)), icon=icon, noun=noun,
                            title=f"Count {a} to {b} with {noun} #{ni}"))
    return eps


EPISODES = build()

HASHTAGS = {
    'abc': '#abc #alphabet #learnenglish #kidslearning #QHAWorld',
    'arabic': '#arabicletters #learnarabic #حروف_عربية #kidslearning #QHAWorld',
    'colors': '#colors #learncolors #kidslearning #toddlers #QHAWorld',
    'shapes': '#shapes #learnshapes #kidslearning #toddlers #QHAWorld',
    'numbers': '#numbers #counting #123 #kidslearning #QHAWorld',
}
INTRO = {
    'abc': "Let's learn the ABC! 🔤 Say each letter out loud with us!",
    'arabic': "هيا نتعلم الحروف العربية! Let's learn Arabic letters together 🌙",
    'colors': "Can you guess the color before we say it? 🎨 Tell us your score!",
    'shapes': "Let's learn shapes! 🔺 Point at each shape and say its name!",
    'numbers': "Let's count together! 🔢 Count out loud with us!",
}
CREDIT = "Graphics: Twemoji by Twitter/X, CC-BY 4.0"


def episode(n):
    base = EPISODES[n % len(EPISODES)]
    run = n // len(EPISODES)
    ep = dict(base)
    ep['number'] = n + 1
    if run:
        ep['title'] = base['title'] + f" (part {run + 1})"
    ep['caption'] = f"{INTRO[ep['series']]}\n\n{HASHTAGS[ep['series']]}"
    ep['yt_title'] = f"{ep['title']} 🌍 QHA World #shorts"[:95]
    ep['yt_description'] = f"{INTRO[ep['series']]}\n\nNew learning videos every few days on QHA World!\n\n{CREDIT}\n\n{HASHTAGS[ep['series']]} #shorts"
    return ep


if __name__ == '__main__':
    for i, e in enumerate(EPISODES):
        print(i, e['series'], e['title'])
    print(len(EPISODES), 'episodes')
