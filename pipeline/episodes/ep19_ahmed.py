import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS, phone_scene
def dad_phone(mood="smile"):
    c = courtyard_night(); x, y, h = 594, 1860, 820; u = h / 10.; sh = y - h + u * .95 + u * 1.6
    put(c, "father", x, y, h, mood=mood, pose=[(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.15 * u, sh - 1.2 * u))]); phone_at_ear(c, x, y, h); return c
def j1():
    c = office(); put(c, "boss", 860, 1880, 820, look=-8); desk(c)
    put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", pose="open", mood="wonder", look=8); return c
def j2():
    c = office(); put(c, "boss", 860, 1880, 820, pose="open", mood="sad", look=-8); desk(c)
    put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", mood="sad", look=8); return c
def j3():
    c = construction_site("evening"); put(c, "engineer", 820, 1900, 820, pose="open", look=-8)
    put(c, "ahmed", 360, 1900, 820, wear="ahmed_casual", mood="sad", look=8, bag=(150, 90, 50)); return c
def j4(): return phone_scene(mood="sad")
def j5(): return dad_phone()
def j6():
    c = lahore(); put(c, "ahmed", 594, 1900, 820, wear="ahmed_casual", pose="open", mood="smile", bag=(150, 90, 50)); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=19,
  next_ur="آڈٹ فرم... ایک سال کی سخت ٹریننگ!", next_en="An audit firm... one year of tough training!", follow="Follow for Part 20",
  end_line="اگلی قسط میں دیکھیے، آڈٹ فرم میں احمد کا نیا سفر۔",
  caption="احمد کی کہانی — قسط ۱۹ 💼 \"اپنی محنت کی قدر خود کرنی پڑتی ہے!\"\nAhmed ki Kahani — Qist 19: Tankhwah ka sawal ❤️\nAhmed's Story, Episode 19: they want three more months, he asks for a fair raise, they say no, and he leaves with his head held high.\nPart 20: Audit firm 👇" + TAGS,
  scenes=[
  (j1, 1, [("narrator", "اگلی صبح، احمد ہمت کر کے مینیجر کے کمرے میں گیا۔", None, "The next morning, Ahmed gathered his courage and went to the manager's room."),
           ("ahmed", "سر، میں تین مہینے اور رکنے کو تیار ہوں، مگر میری ایک درخواست ہے۔", None, "Sir, I am ready to stay three more months, but I have one request."),
           ("ahmed", "میرے بیوی بچے ہیں۔ اگر وظیفہ تھوڑا بڑھا دیں تو گزارا ہو جائے گا۔", None, "I have a wife and children. If you raise the stipend a little, I can manage.")]),
  (j2, -1, [("boss", "دیکھو احمد، انٹرن کی تنخواہ نہیں بڑھتی۔ یہ کمپنی کی پالیسی ہے۔", None, "Look Ahmed, an intern's pay does not go up. That is company policy."),
            ("boss", "تجربہ ملے گا، یہی کافی ہے۔ رکنا ہے تو اسی وظیفے پر رکو۔", None, "You're getting experience, that's enough. If you stay, it's on the same stipend."),
            ("narrator", "احمد کچھ دیر خاموش رہا۔ دل میں ایک طوفان تھا۔", None, "Ahmed was silent for a while. There was a storm in his heart.")]),
  (j3, 1, [("ahmed", "سر، میں نے فیصلہ کر لیا ہے۔ میں کمپنی چھوڑ رہا ہوں۔", None, "Sir, I have made my decision. I am leaving the company."),
           ("engineer", "تم ایک محنتی لڑکے ہو۔ جہاں جاؤ گے، نام کماؤ گے۔", None, "You are a hard-working boy. Wherever you go, you will make a name."),
           ("ahmed", "آپ نے جو سکھایا، وہ ہمیشہ یاد رکھوں گا۔ شکریہ سر۔", None, "I will always remember what you taught me. Thank you, sir.")]),
  (j4, -1, [("narrator", "اس رات احمد نے گھر فون کیا۔ آواز میں تھوڑی سی فکر تھی۔", None, "That night Ahmed called home. There was a little worry in his voice."),
            ("ahmed", "ابو، میں نے انٹرنشپ چھوڑ دی... پتا نہیں صحیح کیا یا غلط۔", "ابو، میں نے انٹرنشپ چھوڑ دی، پتا نہیں صحیح کیا یا غلط۔", "Abu, I left the internship... I don't know if I did right or wrong.")]),
  (j5, 1, [("father", "بیٹا، عزت سے مانگنا غلط نہیں، اور عزت سے جانا بھی غلط نہیں۔", None, "Son, asking with dignity is not wrong, and leaving with dignity is not wrong either."),
           ("father", "رزق اللہ دیتا ہے۔ تم اپنی محنت جاری رکھو، دروازے کھلیں گے۔", None, "Allah gives provision. Keep working hard and doors will open."),
           ("narrator", "ابو کی بات نے، احمد کے دل کا بوجھ ہلکا کر دیا۔", None, "Abu's words lifted the weight off Ahmed's heart.")]),
  (j6, 1, [("narrator", "اگلے دن سے احمد نے نئی جگہوں پر درخواستیں دینا شروع کر دیں۔", None, "From the next day, Ahmed started applying to new places."),
           ("ahmed", "اپنی محنت کی قدر خود کرنی پڑتی ہے۔ اللہ پر بھروسہ ہے!", None, "You have to value your own hard work yourself. I trust in Allah!"),
           ("narrator", "اور پھر، ایک آڈٹ فرم سے کال آئی...", "اور پھر، ایک آڈٹ فرم سے کال آئی۔", "And then, a call came from an audit firm...")]),
  ])
