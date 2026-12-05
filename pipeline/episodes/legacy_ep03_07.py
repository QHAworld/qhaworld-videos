from scenes import *

A9, A13, A15, A17 = 540, 680, 740, 800  # Ahmed's height by age


# ---------------- Episode 3: the new school ----------------
def e3s1():
    c = classroom()
    put(c, "teacher", 960, 1500, 780, pose="point", mood="smile", look=-10, name="master")
    kids_backs(c, [(180, 1760), (430, 1790), (300, 2000)])
    u = put(c, "ahmed", 700, 2000, A9 + 60, wear="ahmed_uniform", pose="hold", mood="sad")
    book(c, 700, 2000 - 5.0 * u, u)
    return c


def e3s2():
    c = village_path("evening", 3)
    put(c, "ahmed", 600, 1900, A9 + 80, wear="ahmed_uniform", mood="sad", bag=(40, 90, 170))
    return c


def e3s3():
    c = interior("night")
    lantern(c, 594, 1180)
    c.rect(500, 1250, 690, 1280, (90, 60, 40))
    put(c, "mother", 320, 1820, 760, pose="open", mood="smile", look=10)
    put(c, "ahmed", 820, 1880, A9 + 80, wear="ahmed_kameez", mood="sad", look=-8)
    return c


def e3s4():
    c = interior("night")
    lantern(c, 860, 1300)
    c.rect(760, 1370, 960, 1400, (90, 60, 40))
    u = put(c, "ahmed", 520, 1900, A9 + 100, wear="ahmed_kameez", pose="hold", mood="wonder")
    book(c, 520, 1900 - 5.0 * u, u)
    return c


def e3s5():
    c = classroom()
    put(c, "teacher", 900, 1520, 780, pose="cheer", mood="smile", look=-10, name="master")
    kids_backs(c, [(160, 1760), (420, 1790), (260, 2010), (1000, 2000)])
    u = put(c, "ahmed", 640, 1990, A9 + 80, wear="ahmed_uniform", pose="hold", mood="smile")
    paper(c, 640, 1990 - 4.9 * u, u)
    return c


# ---------------- Episode 4: another school ----------------
def e4s1():
    c = brick_school()
    put(c, "father", 340, 1900, 820, pose="open", mood="smile", look=10)
    u = put(c, "ahmed", 760, 1940, A13, wear="ahmed_uniform", pose="hold", mood="smile", look=-8)
    paper(c, 760, 1940 - 4.9 * u, u)
    return c


def e4s2():
    c = brick_school()
    put(c, "father", 340, 1900, 820, mood="sad", look=10)
    put(c, "ahmed", 760, 1940, A13, wear="ahmed_uniform", mood="wonder", look=-8)
    return c


def e4s3():
    c = interior("evening")
    put(c, "mother", 360, 1820, 760, pose="open", mood="smile", look=10)
    put(c, "ahmed", 800, 1900, A13, wear="ahmed_kameez", mood="sad", look=-8)
    return c


def e4s4():
    c = village_path("dawn", 4)
    put(c, "father", 380, 1880, 840, pose="point", mood="smile", look=10)
    put(c, "ahmed", 790, 1930, A13, wear="ahmed_uniform", mood="wonder", bag=(40, 90, 170), look=-8)
    return c


def e4s5():
    c = brick_school(gov=True)
    for x, y, h in [(240, 1480, 330), (380, 1470, 320), (900, 1480, 330)]:
        put(c, "kid", x, y, h, name="bg")
    put(c, "ahmed", 620, 1950, A13 + 20, wear="ahmed_uniform", mood="smile", bag=(40, 90, 170))
    return c


# ---------------- Episode 5: the long road ----------------
def e5s1():
    c = village_path("dawn", 5)
    put(c, "ahmed", 600, 1900, A15, wear="ahmed_uniform", mood="smile", bag=(40, 90, 170))
    return c


def e5s2():
    c = village_path("noon", 6)
    put(c, "ahmed", 600, 1900, A15, wear="ahmed_uniform", mood="sad", bag=(40, 90, 170))
    for dx in (-60, 70):
        c.ell(600 + dx, 1900 - A15 - 20, 9, 14, (170, 210, 250))
    return c


def e5s3():
    c = village_path("day", 7)
    put(c, "friend", 360, 1900, A15, mood="smile", look=10)
    put(c, "ahmed", 800, 1920, A15, wear="ahmed_uniform", mood="smile", bag=(40, 90, 170), look=-8)
    return c


def e5s4():
    c = interior("night")
    lantern(c, 600, 1300)
    c.rect(500, 1370, 700, 1400, (90, 60, 40))
    put(c, "mother", 300, 1820, 760, pose="hold", mood="smile", look=10)
    c.rect(270, 1820 - 520, 330, 1820 - 440, (245, 245, 240), r=6)  # glass of milk
    u = put(c, "ahmed", 860, 1900, A15, wear="ahmed_kameez", pose="hold", mood="smile", look=-8)
    book(c, 860, 1900 - 5.0 * u, u)
    return c


def e5s5():
    c = classroom(exam=True)
    u = put(c, "ahmed", 650, 2020, A15, wear="ahmed_uniform", pose="hold", mood="wonder")
    paper(c, 650, 2020 - 4.9 * u, u)
    return c


# ---------------- Episode 6: matric result 2012 ----------------
def e6s1():
    c = interior("day")
    put(c, "mother", 560, 1880, 800, pose="cheer", mood="smile")
    return c


def e6s2():
    c = village_path("day", 8)
    u = put(c, "ahmed", 600, 1920, A15, wear="ahmed_kameez", pose="cheer", mood="smile")
    paper(c, 600 + 2.0 * u, 1920 - A15 + 2.6 * u, u)
    return c


def e6s3():
    c = interior("day")
    put(c, "father", 380, 1880, 840, pose="open", mood="smile", look=10)
    put(c, "mother", 1000, 1850, 760, mood="smile", look=-10)
    put(c, "ahmed", 700, 1920, A15, wear="ahmed_kameez", mood="smile", look=-8)
    return c


def e6s4():
    c = courtyard_night()
    put(c, "father", 380, 1900, 840, mood="smile", look=10)
    put(c, "ahmed", 780, 1930, A15, wear="ahmed_kameez", pose="point", mood="wonder", look=-8)
    return c


def e6s5():
    c = courtyard_night()
    put(c, "ahmed", 600, 1950, A15 + 40, wear="ahmed_kameez", mood="smile")
    return c


# ---------------- Episode 7: dream of Lahore ----------------
def e7s1():
    c = interior("evening")
    put(c, "mother", 360, 1840, 780, pose="open", mood="sad", look=10)
    put(c, "ahmed", 820, 1920, A17, wear="ahmed_kameez", mood="wonder", look=-8)
    return c


def e7s2():
    c = interior("evening")
    put(c, "mother", 360, 1840, 780, mood="sad", look=10)
    put(c, "ahmed", 820, 1920, A17, wear="ahmed_kameez", pose="open", mood="smile", look=-8)
    return c


def e7s3():
    c = interior("evening")
    put(c, "father", 600, 1900, 860, pose="open", mood="smile")
    put(c, "mother", 230, 1850, 740, mood="smile", look=10)
    put(c, "ahmed", 970, 1930, A17 - 40, wear="ahmed_kameez", mood="smile", look=-8)
    return c


def e7s4():
    c = bus_stop()
    u = put(c, "mother", 300, 1900, 780, pose="hold", mood="smile", look=10)
    c.ell(300, 1900 - 5.0 * u, 1.1 * u, .7 * u, (240, 200, 120))
    put(c, "ahmed", 720, 1940, A17, wear="ahmed_casual", mood="smile", bag=(40, 90, 170), look=-8)
    return c


def e7s5():
    c = lahore()
    put(c, "ahmed", 600, 1980, A17, wear="ahmed_casual", mood="wonder", bag=(40, 90, 170))
    return c


EPISODES = {
    3: dict(title="نیا اسکول", next_ur="مڈل کے بعد احمد کو اسکول کیوں بدلنا پڑا؟",
            next_en="Why did Ahmed have to change school after middle?",
            caption="احمد کی کہانی — قسط ۳ 📖 \"جو بچے کل ہنستے تھے، آج تالیاں بجا رہے تھے!\"\nAhmed ki Kahani — Qist 3: Naya school ❤️\nAhmed's Story, Episode 3: laughed at in a new class, he studies by lantern light every night... until the day his name is called first.\nPart 4: Middle ke baad school kyun badalna para? 👇",
            scenes=[
        (e3s1, 1, [("master", "احمد، کتاب سے پڑھ کر سناؤ۔", None, "Ahmed, read aloud from the book."),
                   ("ahmed", "ج... جی... م... میں...", "جی۔ میں۔", "Y... yes... I... I..."),
                   ("narrator", "احمد ٹھیک سے پڑھ نہ سکا... اور کلاس کے بچے ہنس پڑے۔", "احمد ٹھیک سے پڑھ نہ سکا، اور کلاس کے بچے ہنس پڑے۔",
                    "Ahmed couldn't read properly... and the class burst out laughing.")]),
        (e3s2, -1, [("ahmed", "سب مجھ سے آگے ہیں... شاید میں پڑھ ہی نہیں سکتا۔", "سب مجھ سے آگے ہیں۔ شاید میں پڑھ ہی نہیں سکتا۔",
                     "Everyone is ahead of me... maybe I just can't study.")]),
        (e3s3, 1, [("mother", "بیٹا، ہار ماننا ہمارا کام نہیں۔ روز تھوڑا تھوڑا پڑھو، اللہ آسانی کرے گا۔", None,
                    "Son, giving up is not our way. Study a little every day — Allah will make it easy."),
                   ("ahmed", "ٹھیک ہے امی... میں محنت کروں گا۔", "ٹھیک ہے امی۔ میں محنت کروں گا۔", "Okay, Ammi... I will work hard.")]),
        (e3s4, -1, [("narrator", "احمد نے دن رات ایک کر دیا... ہر رات لالٹین کی روشنی میں پڑھائی۔", "احمد نے دن رات ایک کر دیا۔ ہر رات لالٹین کی روشنی میں پڑھائی۔",
                     "Ahmed worked day and night... studying every night by lantern light.")]),
        (e3s5, 1, [("master", "شاباش احمد! اس بار تم کلاس میں پہلے نمبر پر آئے ہو!", None,
                    "Well done, Ahmed! This time you came first in the class!"),
                   ("narrator", "جو بچے کل ہنستے تھے... آج تالیاں بجا رہے تھے۔", "جو بچے کل ہنستے تھے، آج تالیاں بجا رہے تھے۔",
                    "The children who laughed yesterday... were clapping today.")]),
    ]),
    4: dict(title="ایک اور اسکول", next_ur="روز کا لمبا سفر... کیا احمد ہمت ہار دے گا؟",
            next_en="A long road every day... will Ahmed give up?",
            caption="احمد کی کہانی — قسط ۴ 🎒 \"راستہ لمبا ہے، لیکن منزل بڑی ہے!\"\nAhmed ki Kahani — Qist 4: Ek aur school ❤️\nAhmed's Story, Episode 4: middle school passed — but his school ends at class 8. Will his studies stop here?\nPart 5: Roz ka lamba safar 👇",
            scenes=[
        (e4s1, 1, [("narrator", "وقت گزرا... اور احمد نے مڈل اچھے نمبروں سے پاس کر لیا۔", "وقت گزرا، اور احمد نے مڈل اچھے نمبروں سے پاس کر لیا۔",
                    "Time passed... and Ahmed passed middle school with good marks."),
                   ("ahmed", "ابو! میں نے مڈل پاس کر لیا!", None, "Abu! I passed middle school!")]),
        (e4s2, -1, [("father", "شاباش بیٹا! لیکن یہ اسکول تو آٹھویں تک ہی ہے...", "شاباش بیٹا! لیکن یہ اسکول تو آٹھویں تک ہی ہے۔",
                     "Well done, son! But this school only goes up to class 8...")]),
        (e4s3, 1, [("ahmed", "امی... تو کیا میری پڑھائی یہیں رک جائے گی؟", "امی، تو کیا میری پڑھائی یہیں رک جائے گی؟",
                    "Ammi... so will my studies stop here?"),
                   ("mother", "نہیں بیٹا! پڑھائی کبھی نہیں رکے گی۔", None, "No, son! Your studies will never stop.")]),
        (e4s4, -1, [("father", "ایک اور گاؤں میں ہائی اسکول ہے۔ راستہ لمبا ہے... لیکن منزل بڑی ہے۔", "ایک اور گاؤں میں ہائی اسکول ہے۔ راستہ لمبا ہے، لیکن منزل بڑی ہے۔",
                     "There's a high school in another village. The road is long... but the goal is big.")]),
        (e4s5, 1, [("ahmed", "نیا اسکول... نیا سفر۔ بسم اللہ!", "نیا اسکول۔ نیا سفر۔ بسم اللہ!", "A new school... a new journey. Bismillah!"),
                   ("narrator", "لیکن یہ سفر... روز کئی میل لمبا تھا۔", "لیکن یہ سفر، روز کئی میل لمبا تھا۔", "But this journey... was miles long, every single day.")]),
    ]),
    5: dict(title="روز کا لمبا سفر", next_ur="۲۰۱۲... میٹرک کا نتیجہ کیا ہوگا؟",
            next_en="2012... what will the matric result be?",
            caption="احمد کی کہانی — قسط ۵ 🌄 \"میں نے ابو سے وعدہ کیا ہے!\"\nAhmed ki Kahani — Qist 5: Roz ka lamba safar ❤️\nAhmed's Story, Episode 5: miles on foot every day, through heat and dust, for 9th and 10th class.\nPart 6: Matric ka result 👇",
            scenes=[
        (e5s1, 1, [("narrator", "نویں اور دسویں کے لیے... احمد کو روز کئی میل پیدل چلنا پڑتا تھا۔", "نویں اور دسویں کے لیے، احمد کو روز کئی میل پیدل چلنا پڑتا تھا۔",
                    "For 9th and 10th class... Ahmed had to walk miles every day.")]),
        (e5s2, -1, [("ahmed", "اُف... یہ دھوپ... لیکن رکنا نہیں ہے۔", "اف، یہ دھوپ۔ لیکن رکنا نہیں ہے۔", "Oof... this heat... but I can't stop.")]),
        (e5s3, 1, [("friend", "احمد، اتنی محنت کیوں؟ چھوڑ دے پڑھائی، کھیتوں میں کام کر لے۔", None,
                    "Ahmed, why so much effort? Leave studies, just work in the fields."),
                   ("ahmed", "نہیں یار... میں نے ابو سے وعدہ کیا ہے۔", "نہیں یار۔ میں نے ابو سے وعدہ کیا ہے۔", "No, friend... I made a promise to Abu.")]),
        (e5s4, -1, [("mother", "بیٹا، تھوڑا آرام بھی کر لو۔ یہ دودھ پی لو۔", None, "Son, rest a little too. Drink this milk."),
                    ("ahmed", "بس امی، امتحان قریب ہیں۔", None, "Just a little more, Ammi — exams are near.")]),
        (e5s5, 1, [("narrator", "اور پھر... میٹرک کے امتحان کا دن آ گیا۔", "اور پھر، میٹرک کے امتحان کا دن آ گیا۔", "And then... the day of the matric exams arrived.")]),
    ]),
    6: dict(title="میٹرک کا نتیجہ", next_ur="کیا احمد کے گھر والے اسے لاہور جانے دیں گے؟",
            next_en="Will Ahmed's family let him go to Lahore?",
            caption="احمد کی کہانی — قسط ۶ 🎉 \"امی! ابو! میں پاس ہو گیا!\"\nAhmed ki Kahani — Qist 6: Matric ka natija ❤️\nAhmed's Story, Episode 6: 2012, result day — and a new dream: Lahore.\nPart 7: Lahore ka khwab 👇",
            scenes=[
        (e6s1, 1, [("narrator", "۲۰۱۲... آج میٹرک کا نتیجہ آنا تھا۔", "دو ہزار بارہ۔ آج میٹرک کا نتیجہ آنا تھا۔", "2012... today was matric result day."),
                   ("mother", "یا اللہ، میرے بیٹے کی محنت کا پھل دینا۔", None, "O Allah, reward my son's hard work.")]),
        (e6s2, -1, [("ahmed", "امی! ابو! میں پاس ہو گیا! بہت اچھے نمبروں سے!", None, "Ammi! Abu! I passed! With very good marks!")]),
        (e6s3, 1, [("father", "آج میرا سر فخر سے بلند ہو گیا ہے بیٹا!", None, "Today my head is held high with pride, son!"),
                   ("mother", "الحمدللہ! میری دعائیں قبول ہو گئیں۔", None, "Alhamdulillah! My prayers were answered.")]),
        (e6s4, -1, [("ahmed", "ابو... اب میں لاہور جا کر پڑھنا چاہتا ہوں۔", "ابو، اب میں لاہور جا کر پڑھنا چاہتا ہوں۔", "Abu... now I want to go to Lahore to study.")]),
        (e6s5, 1, [("narrator", "گاؤں کا ایک لڑکا... اور لاہور کا خواب۔", "گاؤں کا ایک لڑکا، اور لاہور کا خواب۔", "A village boy... and a dream of Lahore.")]),
    ]),
    7: dict(title="لاہور کا خواب", next_ur="لاہور میں احمد کا پہلا دن کیسا تھا؟",
            next_en="How was Ahmed's first day in Lahore?",
            caption="احمد کی کہانی — قسط ۷ 🚌 \"پرندے کو اڑنے دو!\"\nAhmed ki Kahani — Qist 7: Lahore ka khwab ❤️\nAhmed's Story, Episode 7: a worried mother, a brave father, and a bus to Lahore.\nPart 8: Lahore mein pehla din 👇",
            scenes=[
        (e7s1, 1, [("mother", "لاہور؟ اتنا دور؟ وہاں تمہیں کون سنبھالے گا؟", None, "Lahore? So far away? Who will look after you there?")]),
        (e7s2, -1, [("ahmed", "امی، میں ایف ایس سی کرنا چاہتا ہوں۔ وہاں اچھے کالج ہیں۔", "امی، میں ایف ایس سی کرنا چاہتا ہوں۔ وہاں اچھے کالج ہیں۔",
                     "Ammi, I want to do FSc. There are good colleges there.")]),
        (e7s3, 1, [("father", "احمد کی ماں... پرندے کو اڑنے دو۔ اللہ اس کا محافظ ہے۔", "احمد کی ماں، پرندے کو اڑنے دو۔ اللہ اس کا محافظ ہے۔",
                    "Ahmed's mother... let the bird fly. Allah is his protector.")]),
        (e7s4, -1, [("mother", "یہ پراٹھے رکھ لو... اور روز فون کرنا۔", "یہ پراٹھے رکھ لو، اور روز فون کرنا۔", "Take these parathas... and call every day."),
                    ("ahmed", "جی امی... مجھے دعاؤں میں یاد رکھنا۔", "جی امی۔ مجھے دعاؤں میں یاد رکھنا۔", "Yes, Ammi... remember me in your prayers.")]),
        (e7s5, 1, [("narrator", "بس چل پڑی... اور احمد کی زندگی کا ایک نیا باب شروع ہوا۔", "بس چل پڑی، اور احمد کی زندگی کا ایک نیا باب شروع ہوا۔",
                    "The bus set off... and a new chapter of Ahmed's life began.")]),
    ]),
}
