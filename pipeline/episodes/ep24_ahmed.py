import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
def dad_phone(mood="smile"):
    c = courtyard_night(); x, y, h = 594, 1860, 820; u = h / 10.; sh = y - h + u * .95 + u * 1.6
    put(c, "father", x, y, h, mood=mood, pose=[(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.15 * u, sh - 1.2 * u))]); phone_at_ear(c, x, y, h); return c
def t1():
    c = hostel("night"); u = put(c, "ahmed", 520, 1900, 820, wear="ahmed_casual", pose="hold", mood="sad")
    paper(c, 520, 1900 - 5.0 * u, u); return c
def t2():
    c = hostel("day"); put(c, "friend", 830, 1900, 820, pose="open", mood="smile", look=-8)
    put(c, "ahmed", 360, 1900, 820, wear="ahmed_casual", mood="sad", look=8); return c
def t3(): return dad_phone()
def t4():
    c = office(); put(c, "boss", 860, 1880, 820, pose="open", mood="smile", look=-8); desk(c)
    put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", mood="wonder", look=8); return c
def t5():
    c = office(); put(c, "ahmed", 860, 1880, 820, wear="ahmed_casual", pose="hold", mood="smile", look=-6); desk(c)
    files_stack(c, 680, 1600, 7); files_stack(c, 1110, 1600, 4); return c
def t6():
    c = office(); put(c, "boss", 860, 1880, 820, pose="point", mood="smile", look=-8); desk(c); files_stack(c, 1080, 1600, 3)
    put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", pose="cheer", mood="smile", look=8); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=24,
  next_ur="الحمدللہ... سب سے بڑی خوشی!", next_en="Alhamdulillah... the biggest joy!", follow="Follow for Part 25 (Finale)",
  end_line="اگلی قسط میں دیکھیے، احمد کی کہانی کا آخری حصہ۔",
  caption="احمد کی کہانی — قسط ۲۴ 📩 \"سو دروازے بند ہوں، تو بھی ایک کھلتا ضرور ہے!\"\nAhmed ki Kahani — Qist 24: Intezar, phir pehla mauqa ❤️\nAhmed's Story, Episode 24: months of applications with no reply, then a 3-month consultant job that gets extended by 4 more months.\nPart 25 (Finale): Alhamdulillah 👇" + TAGS,
  scenes=[
  (t1, 1, [("narrator", "ایک مہینہ، دو مہینے... سو سے زیادہ درخواستیں، اور ایک بھی جواب نہیں۔", "ایک مہینہ، دو مہینے۔ سو سے زیادہ درخواستیں، اور ایک بھی جواب نہیں۔", "One month, two months... more than a hundred applications, and not a single reply."),
           ("ahmed", "اتنی ڈگریاں، اتنا تجربہ... پھر بھی کوئی ای میل کا جواب کیوں نہیں دیتا؟", "اتنی ڈگریاں، اتنا تجربہ، پھر بھی کوئی ای میل کا جواب کیوں نہیں دیتا؟", "So many qualifications, so much experience... why does no one reply to my emails?"),
           ("narrator", "جیب کے پیسے کم ہو رہے تھے، اور دل میں ڈر بڑھ رہا تھا۔", None, "The money in his pocket was running out, and the fear in his heart was growing.")]),
  (t2, -1, [("friend", "احمد، یہاں سب کے ساتھ یہی ہوتا ہے۔ پہلا دروازہ کھلنے میں وقت لگتا ہے۔", None, "Ahmed, this happens to everyone here. The first door takes time to open."),
            ("ahmed", "یار، کبھی کبھی سوچتا ہوں، کہیں میں نے غلط فیصلہ تو نہیں کیا؟", None, "Sometimes I wonder, did I make the wrong decision?"),
            ("friend", "ہمت مت ہارو۔ کل سے ہم دونوں مل کر کمپنیوں کے دفتر خود جائیں گے۔", None, "Don't lose heart. From tomorrow, we'll both go to the company offices ourselves.")]),
  (t3, 1, [("narrator", "اس رات اس نے گاؤں فون کیا۔ ابو کی آواز سنتے ہی آنکھیں بھر آئیں۔", None, "That night he called the village. When he heard Abu's voice, his eyes filled with tears."),
           ("father", "بیٹا، رزق اللہ کے ہاتھ میں ہے۔ تم بس دروازہ کھٹکھٹاتے رہو۔", None, "Son, provision is in Allah's hands. You just keep knocking on the door."),
           ("father", "تمہاری ماں ہر نماز کے بعد تمہارے لیے دعا کرتی ہے۔", None, "Your mother prays for you after every prayer.")]),
  (t4, -1, [("narrator", "پھر ایک صبح، ایک کمپنی سے فون آیا۔", None, "Then one morning, a company called."),
            ("boss", "ہمیں تین مہینے کے لیے ایک فنانس کنسلٹنٹ چاہیے۔ کیا تم یہ کام کر سکتے ہو؟", None, "We need a finance consultant for three months. Can you do this job?"),
            ("ahmed", "جی سر، ضرور! آپ کو مایوسی نہیں ہوگی، ان شاء اللہ۔", None, "Yes sir, of course! You won't be disappointed, insha'Allah.")]),
  (t5, 1, [("narrator", "صرف تین مہینے تھے، مگر احمد نے ہر دن ایسے کام کیا، جیسے یہ اس کی اپنی کمپنی ہو۔", None, "It was only three months, but Ahmed worked every day as if it were his own company."),
           ("ahmed", "آڈٹ اور مل کا سارا تجربہ آج کام آ رہا ہے۔ یہ موقع ضائع نہیں ہونے دوں گا۔", None, "All my audit and mill experience is paying off today. I won't waste this chance.")]),
  (t6, -1, [("boss", "احمد، تمہارے تین مہینے پورے ہو گئے۔ ہم یہ کام چار مہینے اور بڑھا رہے ہیں۔", None, "Ahmed, your three months are over. We are extending this work by four more months."),
            ("ahmed", "الحمدللہ! سر، آپ کا بہت شکریہ۔", None, "Alhamdulillah! Sir, thank you so much."),
            ("narrator", "مگر سات مہینے بعد، مینیجر صاحب کے پاس ایک اور بڑی خبر تھی...", "مگر سات مہینے بعد، مینیجر صاحب کے پاس ایک اور بڑی خبر تھی۔", "But seven months later, the manager had even bigger news...")]),
  ])
