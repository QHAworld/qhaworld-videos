import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ep08_ahmed import *
from ep08_ahmed import TAGS
def i1():
    c = office(); put(c, "boss", 860, 1880, 820, pose="open", look=-8); desk(c)
    put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", mood="wonder", look=8, bag=(150, 90, 50)); return c
def i2():
    c = construction_site("day"); put(c, "engineer", 840, 1900, 820, pose="point", look=-8)
    put(c, "ahmed", 380, 1900, 820, wear="ahmed_site", mood="wonder", look=8); return c
def i3():
    c = construction_site("day"); u = put(c, "ahmed", 594, 1900, 820, wear="ahmed_site", pose="hold", mood="smile"); paper(c, 594, 1900 - 5.0 * u, u); return c
def i4():
    c = construction_site("evening"); put(c, "engineer", 820, 1900, 820, pose="open", mood="smile", look=-8)
    put(c, "ahmed", 360, 1900, 820, wear="ahmed_site", mood="smile", look=8); return c
def i5():
    c = office(); put(c, "boss", 860, 1880, 820, mood="smile", look=-8); desk(c)
    u = put(c, "ahmed", 330, 1900, 820, wear="ahmed_casual", pose="hold", mood="smile", look=8); paper(c, 330, 1900 - 5.0 * u, u); return c
def i6():
    c = hostel("night"); put(c, "ahmed", 520, 1900, 820, wear="ahmed_casual", pose="open", mood="wonder"); return c
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=18,
  next_ur="تین مہینے اور... مگر تنخواہ؟", next_en="Three more months... but what about the pay?", follow="Follow for Part 19",
  end_line="اگلی قسط میں دیکھیے، تنخواہ کا سوال، اور احمد کا بڑا فیصلہ۔",
  caption="احمد کی کہانی — قسط ۱۸ 👷 \"کتابوں سے آگے، اصل دنیا!\"\nAhmed ki Kahani — Qist 18: Pehli internship ❤️\nAhmed's Story, Episode 18: a 3-month internship at a construction company, dusty site visits, and real learning beyond the books.\nPart 19: Tankhwah ka sawal 👇" + TAGS,
  scenes=[
  (i1, 1, [("narrator", "اے سی سی اے کے بعد، پہلی بار، احمد کسی کمپنی کے دفتر میں بیٹھا تھا۔", None, "After ACCA, for the first time, Ahmed sat in a company's office."),
           ("boss", "ہم کنسٹرکشن کا کام کرتے ہیں۔ تین مہینے کی انٹرنشپ ہے، سیکھنے کو بہت ملے گا۔", None, "We are a construction company. It's a three-month internship, and you'll learn a lot."),
           ("ahmed", "جی سر، میں پوری محنت سے کام کروں گا۔", None, "Yes sir, I will work with full dedication.")]),
  (i2, -1, [("narrator", "پہلے ہی ہفتے، اسے سائٹ پر بھیج دیا گیا۔ دھول، شور، اور سیمنٹ کی بوریاں۔", None, "In the very first week he was sent to the site. Dust, noise, and sacks of cement."),
            ("engineer", "یہ ہیلمٹ کبھی مت اتارنا! اور ہر بوری، ہر اینٹ کا حساب رکھنا۔", None, "Never take this helmet off! And keep count of every sack and every brick."),
            ("ahmed", "سر، کتابوں میں تو بس نمبر تھے... یہاں تو ہر نمبر کے پیچھے مزدور کا پسینہ ہے۔", "سر، کتابوں میں تو بس نمبر تھے، یہاں تو ہر نمبر کے پیچھے مزدور کا پسینہ ہے۔", "Sir, in books there were only numbers... here every number has a worker's sweat behind it.")]),
  (i3, 1, [("narrator", "احمد روز سائٹ کے بل، رسیدیں اور سٹاک کا حساب ملاتا۔", None, "Every day Ahmed matched the site's bills, receipts and stock."),
           ("ahmed", "یہ بل دو بار لگ گیا ہے! سیمنٹ کی پچاس بوریاں زیادہ لکھی ہیں۔", None, "This bill has been entered twice! Fifty extra sacks of cement are written down."),
           ("narrator", "ایک چھوٹی سی غلطی، جو کمپنی کے ہزاروں روپے بچا گئی۔", None, "A small mistake that saved the company thousands of rupees.")]),
  (i4, -1, [("engineer", "شاباش لڑکے! تمہاری نظر بہت تیز ہے۔", None, "Well done, boy! You have a very sharp eye."),
            ("ahmed", "شکریہ سر، آپ سے ہی تو سیکھ رہا ہوں۔", None, "Thank you sir, I am learning it all from you."),
            ("narrator", "شام کو تھکا ہارا ہاسٹل لوٹتا، مگر دل خوش ہوتا۔", None, "In the evening he came back to the hostel exhausted, but his heart was happy.")]),
  (i5, 1, [("narrator", "دیکھتے ہی دیکھتے، تین مہینے پورے ہو گئے۔", None, "Before he knew it, the three months were over."),
           ("boss", "احمد، تمہارا کام بہت اچھا رہا۔ ہم چاہتے ہیں تم تین مہینے اور رکو۔", None, "Ahmed, your work has been very good. We want you to stay three more months."),
           ("ahmed", "سر، یہ میرے لیے عزت کی بات ہے... مجھے سوچنے کا وقت دیں۔", "سر، یہ میرے لیے عزت کی بات ہے، مجھے سوچنے کا وقت دیں۔", "Sir, that is an honour for me... please give me time to think.")]),
  (i6, 1, [("narrator", "رات کو احمد نے حساب لگایا: گھر کا خرچ، بچوں کی ضرورتیں، اور ایک چھوٹا سا وظیفہ۔", None, "At night Ahmed did the maths: household costs, the children's needs, and one small stipend."),
           ("ahmed", "تجربہ ضروری ہے... مگر کیا میری محنت کی کوئی قیمت نہیں؟", "تجربہ ضروری ہے، مگر کیا میری محنت کی کوئی قیمت نہیں؟", "Experience matters... but is my hard work worth nothing?"),
           ("narrator", "کل وہ ایک ایسا سوال پوچھنے والا تھا، جو آسان نہیں تھا۔", None, "Tomorrow he was going to ask a question that was not easy.")]),
  ])
