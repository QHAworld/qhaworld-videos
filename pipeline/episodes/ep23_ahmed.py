import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
def r1():
    c = riyadh("day"); put(c, "ahmed", 360, 1900, 820, wear="ahmed_casual", mood="wonder", look=8, bag=(150, 90, 50))
    put(c, "friend", 830, 1900, 820, pose="open", mood="smile", look=-8); return c
def r2():
    c = hostel("night"); put(c, "friend", 830, 1900, 820, pose="point", mood="smile", look=-8)
    put(c, "ahmed", 360, 1900, 820, wear="ahmed_casual", mood="smile", look=8); return c
def r3():
    c = mosque_night(); put(c, "ahmed", 594, 1920, 840, wear="ahmed_ihram", pose="hold", mood="wonder"); return c
def r4():
    c = mosque_night(); put(c, "ahmed", 594, 1920, 840, wear="ahmed_ihram", pose="cheer", mood="sad"); return c
def r5():
    c = mosque_night(green_dome=True); put(c, "ahmed", 860, 1920, 840, wear="ahmed_kameez", pose="hold", mood="smile"); return c
def r6():
    c = riyadh("night"); put(c, "ahmed", 594, 1900, 820, wear="ahmed_casual", mood="smile", bag=(150, 90, 50)); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=23,
  next_ur="انتظار... پھر پہلا موقع!", next_en="The waiting... then the first chance!", follow="Follow for Part 24",
  end_line="اگلی قسط میں دیکھیے، نوکری کی تلاش اور پہلا موقع۔",
  caption="احمد کی کہانی — قسط ۲۳ 🕋 \"جس در پر سب جھکتے ہیں، وہاں میں بھی پہنچ گیا!\"\nAhmed ki Kahani — Qist 23: Umrah aur Madinah ❤️\nAhmed's Story, Episode 23: a new land, his first Umrah, and a visit to Madinah, full of gratitude.\nPart 24: Intezar, phir pehla mauqa 👇" + TAGS,
  scenes=[
  (r1, 1, [("narrator", "سعودی عرب! تیز دھوپ، اونچی عمارتیں، اور ہر طرف نئی زبان۔", None, "Saudi Arabia! Strong sunshine, tall buildings, and a new language all around."),
           ("friend", "احمد! خوش آمدید۔ یہاں گرمی بہت ہے، مگر لوگ دل کے اچھے ہیں۔", None, "Ahmed! Welcome. It's very hot here, but people have good hearts."),
           ("ahmed", "یار، تم نے ہی ہمت دی تھی۔ اب یہاں سب کچھ نئے سرے سے شروع ہوگا۔", None, "My friend, you gave me the courage. Now everything here starts from zero.")]),
  (r2, -1, [("friend", "نوکری کی فکر بعد میں۔ پہلے وہ کام کرو جس کا خواب ساری زندگی دیکھا۔", None, "Worry about the job later. First do what you dreamed of your whole life."),
            ("ahmed", "عمرہ؟ ہاں! جب اللہ نے اتنے قریب بلایا ہے، تو پہلے اسی کے گھر جاؤں گا۔", None, "Umrah? Yes! When Allah has called me this close, I will go to His House first.")]),
  (r3, 1, [("narrator", "سفید احرام، لبوں پر لبیک، اور آنکھوں میں آنسو۔", None, "A white ihram, labbaik on his lips, and tears in his eyes."),
           ("ahmed", "لبیک اللہم لبیک۔ گاؤں کا وہ لڑکا آج تیرے در پر حاضر ہے۔", None, "Labbaik, Allahumma labbaik. That village boy is here at Your door today.")]),
  (r4, -1, [("narrator", "اس نے سب کے لیے دعا کی۔ ابو، امی، بیوی، بچے، اور ہر وہ استاد جس نے اسے پڑھایا۔", None, "He prayed for everyone. Abu, Ammi, his wife, his children, and every teacher who taught him."),
            ("ahmed", "یا اللہ، ایک دن میرے امی ابو کو بھی یہاں لانا۔ یہ میری سب سے بڑی خواہش ہے۔", None, "O Allah, one day bring my Ammi and Abu here too. This is my greatest wish.")]),
  (r5, 1, [("narrator", "پھر مدینہ منورہ۔ سبز گنبد کے سائے میں، دل کو عجیب سکون ملا۔", None, "Then Madinah. In the shade of the Green Dome, his heart found a strange peace."),
           ("ahmed", "الصلاۃ والسلام علیک یا رسول اللہ۔", None, "Peace and blessings be upon you, O Messenger of Allah."),
           ("narrator", "یہاں نہ کوئی امیر تھا، نہ غریب۔ سب ایک ہی صف میں۔", None, "Here no one was rich, no one was poor. Everyone stood in the same row.")]),
  (r6, 1, [("ahmed", "اب واپس محنت کی طرف۔ اللہ نے یہاں تک پہنچایا ہے، تو آگے بھی وہی راستہ دکھائے گا۔", None, "Now back to hard work. Allah brought me this far, He will show the way ahead too."),
           ("narrator", "مگر احمد کو نہیں پتا تھا، کہ اصل امتحان تو اب شروع ہونے والا ہے...", "مگر احمد کو نہیں پتا تھا، کہ اصل امتحان تو اب شروع ہونے والا ہے۔", "But Ahmed didn't know that the real test was only about to begin...")]),
  ])
