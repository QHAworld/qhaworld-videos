# Content plan — QHA World TikTok (@qhaworld1)

**From 2026-12-14: ONE Ahmed video every day at 9:00 am Asia/Riyadh** (13:00 and 21:00 belong to the Lion Boss task). Always TikTok only, always `isAiGenerated: true`.
`progress.json` says which series and episode is next. Work through the queue below in order.

## Series 1 — احمد کی کہانی (Ahmed's Story) — slug `ahmed`, episodes 1–25
Based on the channel owner's real life, told through the character "Ahmed". Keep it warm, respectful, motivating.
Parts 1–25 are done — SERIES COMPLETE (ep25 finale scheduled 2026-12-19 09:00; ends with a teaser for Series 2 'Do Dost'). Earlier summary: Parts 1–24 (village childhood → schools → matric 2012 → Lahore, FSc → ACCA admission → Ammi's call about the wedding → simple village wedding → husband + student → son born → daughter born ~3 years later → ACCA finished; part 17 ends with Ahmed ready to look for his first job; 18 = construction internship; 19 = asks for a raise, refused, leaves with dignity, part 19 ends with a call from an audit firm; 20 = one year of audit training, ends with a job offer from the textile mill the team audited; 21 = ~3 years at the mill, raise, family happy, but dreams bigger; ends with Abu advising istikhara and Ahmed making 'the biggest decision of his life'; 22 = after istikhara tells parents, wife supports, visa, village goodbye, airport, plane takes off; 23 = arrives in Riyadh (friend welcomes him), first Umrah in ihram, dua to bring Ammi/Abu one day, Madinah green dome; ends with 'the real test is about to begin' (job search); 24 = 100+ applications no reply, friend + Abu's phone call encourage him, a company gives a 3-month finance consultant assignment, extended 4 months; ends 'seven months later the manager had even bigger news...' (part 25 = hired as financial analyst → manager → parents' Umrah, finale). New in scenes.py: airport(tod), riyadh(tod), mosque_night(green_dome) (distant, no people), WEAR ahmed_ihram). A silent toddler son can be drawn with put(c, "kid", x, y, ~440, name="son"). scenes.py now has wedding_courtyard(), hospital(), baby(c, x, y, u) (use with pose="hold", y = feet_y - 5.0*u) and WEAR presets groom / bride / wife (bride and wife are silent, narrator speaks for them). Also construction_site(tod) background, WEAR ahmed_site (hard hat), and speakers engineer (site engineer) and boss (Manager) with voices in renderd.py. New: textile_mill(tod) background, files_stack(c, x, desk_y, n) for audit file piles, speaker/WEAR partner (Audit Partner).
Real facts to respect: FSc at a private college in Lahore (2012–2014); ACCA at a private college in Lahore;
about 3 months into ACCA his mother phoned and said she had fixed his wedding date; married a religious girl;
a son, then a daughter about 3 years later; finished ACCA; 3-month internship at a construction company, they
wanted to extend 3 more months, he asked for a salary increase, they refused, he left; one year of training at an
audit firm; about 3 years at a textile mill; moved to Saudi Arabia for better opportunities; did Umrah and visited
Madinah; applied to many companies with no response; got a 3-month finance-consultant assignment, extended by 4 more
months; hired by that company as financial analyst; promoted to manager after ~1 year; his parents and family then
came for Umrah. "Now we are happy."

| # | Title | Beat |
|---|---|---|
| 8 | لاہور میں پہلا دن | Big city, traffic, hostel room, misses Ammi's food; first night call home |
| 9 | ایف ایس سی کی محنت | Tough classes, city boys are ahead; he studies late; small win in a test |
| 10 | ۲۰۱۴ — آگے کیا؟ | FSc done (2014). Confused about future; a teacher/senior tells him about ACCA |
| 11 | اے سی سی اے کا فیصلہ | Admission to ACCA in Lahore; fees worry; Abu supports again |
| 12 | ماں کا فون | ~3 months into ACCA, Ammi calls: "I have fixed your wedding date" — shock, respect |
| 13 | شادی | Simple village wedding; a good, religious life partner; duas |
| 14 | پڑھائی اور ذمہ داری | Husband + student: exams, travel, money; wife's support |
| 15 | بیٹے کی پیدائش | Son is born; Ahmed becomes a father; new motivation |
| 16 | بیٹی کی پیدائش | ~3 years later a daughter (rahmat); ACCA papers continue |
| 17 | اے سی سی اے مکمل | Final result — ACCA finished; parents' pride |
| 18 | پہلی انٹرنشپ | 3-month internship at a construction company; site visits, learning |
| 19 | تنخواہ کا سوال | They want 3 more months; he asks for a raise; refused; he leaves with self-respect |
| 20 | آڈٹ فرم | One year of audit training; long hours, real experience |
| 21 | ٹیکسٹائل مل | ~3 years at a textile mill; growing; but dreams bigger |
| 22 | سعودی عرب کا فیصلہ | Decides to move to Saudi Arabia for better opportunities; family goodbye |
| 23 | عمرہ اور مدینہ | Umrah and visiting Madinah; gratitude (show respectfully: silhouettes, no faces of holy places' crowds needed) |
| 24 | انتظار، پھر پہلا موقع | Many applications, no reply; then a 3-month consultant assignment, extended 4 months |
| 25 | الحمدللہ | Hired as financial analyst → manager after a year; parents & family come for Umrah; "Now we are happy." Series finale (no "next part" teaser — tease Series 2 instead) |

## Series 2 — دو دوست (Two Friends) — slug `dost`, episodes 1–20  ← NEXT (from 2026-12-20 09:00). First run: write the 20 beats below, then make ep1. scenes.py has WEAR father_ihram, mother_umrah, daughter (added in ahmed ep25).
Owner's own idea (saved in Buffer Ideas): two friends born in the same village, go through school, college and
university, then become professionals. Give them names (e.g. Bilal and Usman), different personalities and different
paths that meet again; each episode ends with a hook. Plan all 20 beats in this file when the series starts.

## Series 3 — سبق آموز کہانیاں (Short lessons) — slug `sabaq`, ongoing
Standalone 30–45 s moral stories (honesty, patience, respect for parents, hard work, kindness, saving money,
not judging people by clothes...). Each one complete in itself; end with the lesson line in Urdu + English.
Keep a running list of used lessons below so none repeats.

Used lessons:
