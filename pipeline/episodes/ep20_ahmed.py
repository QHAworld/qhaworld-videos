import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
def k1():
    c = office(); put(c, "partner", 860, 1880, 820, pose="open", look=-8); desk(c); files_stack(c, 1080, 1600, 4)
    put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", mood="wonder", look=8, bag=(150, 90, 50)); return c
def k2():
    c = office(); put(c, "partner", 860, 1880, 820, pose="point", look=-8); desk(c); files_stack(c, 700, 1600, 7)
    put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", mood="wonder", look=8); return c
def k3():
    c = office(); put(c, "ahmed", 860, 1880, 820, wear="ahmed_casual", mood="wonder", look=-6); desk(c)
    files_stack(c, 680, 1600, 8); files_stack(c, 1110, 1600, 5); return c
def k4():
    c = textile_mill("day"); put(c, "clerk", 830, 1900, 820, pose="open", look=-8)
    u = put(c, "ahmed", 360, 1900, 820, wear="ahmed_casual", pose="hold", mood="smile", look=8); paper(c, 360, 1900 - 5.0 * u, u); return c
def k5():
    c = hostel("night"); put(c, "ahmed", 520, 1900, 820, wear="ahmed_casual", mood="sad", pose="hold"); return c
def k6():
    c = office(); put(c, "partner", 860, 1880, 820, pose="open", mood="smile", look=-8); desk(c)
    u = put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", pose="hold", mood="smile", look=8); paper(c, 330, 1900 - 5.0 * u, u); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=20,
  next_ur="ٹیکسٹائل مل... ایک نیا سفر!", next_en="A textile mill... a new journey!", follow="Follow for Part 21",
  end_line="اگلی قسط میں دیکھیے، ٹیکسٹائل مل میں احمد کے تین سال۔",
  caption="احمد کی کہانی — قسط ۲۰ 📊 \"تجربہ کتابوں سے نہیں، فائلوں سے آتا ہے!\"\nAhmed ki Kahani — Qist 20: Audit firm ❤️\nAhmed's Story, Episode 20: one year of audit training, long hours, piles of files, and real experience.\nPart 21: Textile mill 👇" + TAGS,
  scenes=[
  (k1, 1, [("narrator", "وہ کال ایک آڈٹ فرم سے تھی۔ انٹرویو کے بعد، احمد کو ٹریننگ کی جگہ مل گئی۔", None, "That call was from an audit firm. After the interview, Ahmed got a training place."),
           ("partner", "یہاں ایک سال کی ٹریننگ ہے۔ کام سخت ہے، مگر جو سیکھے گا، وہ آگے جائے گا۔", None, "Training here is one year. The work is hard, but whoever learns will go far."),
           ("ahmed", "سر، محنت سے میں کبھی نہیں ڈرا۔ آپ آزما کر دیکھیں۔", None, "Sir, I have never been afraid of hard work. Try me.")]),
  (k2, -1, [("partner", "یہ ایک کمپنی کا پورا سال ہے۔ ہر رسید، ہر بل چیک کرنا ہے۔", None, "This is one company's whole year. Every receipt, every bill must be checked."),
            ("ahmed", "اتنی ساری فائلیں؟ سر، یہ کب تک چاہیے؟", None, "So many files? Sir, by when do you need this?"),
            ("partner", "پرسوں تک! آڈٹ میں وقت سب سے قیمتی چیز ہے۔", None, "By the day after tomorrow! In audit, time is the most precious thing.")]),
  (k3, 1, [("narrator", "صبح سے رات تک، احمد فائلوں میں ڈوبا رہتا۔", None, "From morning till night, Ahmed stayed buried in files."),
           ("ahmed", "اے سی سی اے میں جو پڑھا تھا، آج سمجھ آ رہا ہے کہ وہ کیوں ضروری تھا۔", None, "What I studied in ACCA, today I understand why it mattered."),
           ("narrator", "کئی راتیں دفتر میں ہی گزر گئیں۔ چائے، کیلکولیٹر، اور نیند سے بھری آنکھیں۔", None, "Many nights passed in the office itself. Tea, a calculator, and sleepy eyes.")]),
  (k4, -1, [("narrator", "ایک دن ٹیم ایک بڑی ٹیکسٹائل مل کا آڈٹ کرنے گئی۔", None, "One day the team went to audit a big textile mill."),
            ("clerk", "یہ ہمارا سٹاک رجسٹر ہے۔ روئی سے کپڑے تک، سب حساب یہاں ہے۔", None, "This is our stock register. From cotton to cloth, every account is here."),
            ("ahmed", "واہ! مشینوں کی آواز میں بھی ایک حساب چھپا ہے۔", None, "Wow! Even in the noise of the machines, there is an account hidden.")]),
  (k5, 1, [("narrator", "گھر سے دور، بیوی بچوں کی یاد آتی، مگر احمد ہمت نہ ہارتا۔", None, "Far from home, he missed his wife and children, but Ahmed never lost heart."),
           ("ahmed", "یا اللہ، یہ محنت میرے بچوں کا مستقبل بنا دے۔", None, "O Allah, let this hard work build my children's future.")]),
  (k6, 1, [("narrator", "اور پھر، ایک سال پورا ہو گیا۔", None, "And then, the one year was complete."),
           ("partner", "احمد، تم نے ایک سال میں وہ سیکھا جو لوگ تین سال میں سیکھتے ہیں۔ شاباش!", None, "Ahmed, in one year you learned what people learn in three. Well done!"),
           ("ahmed", "سر، یہ آپ کی رہنمائی ہے۔ یہ سال میں کبھی نہیں بھولوں گا۔", None, "Sir, this is your guidance. I will never forget this year."),
           ("narrator", "اور اسی ٹیکسٹائل مل سے، احمد کو نوکری کی پیشکش آ گئی...", "اور اسی ٹیکسٹائل مل سے، احمد کو نوکری کی پیشکش آ گئی۔", "And from that same textile mill, Ahmed got a job offer...")]),
  ])
