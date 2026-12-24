import json
# Mian Biwi comedy 02: "Lamba Te Mota, Saari Raat!" (Punjabi, double meaning, clean surface: it is carrots for gajrela)
# shot: who (m Mian / g Begum / None), img, hi = Devanagari text for the voice, ur = Shahmukhi subtitle, ro = Roman subtitle
S = [
 dict(id='c01', who=None, img='house', mood='sneaky', n=60),
 dict(id='c02', who='m', mood='sneaky', hi='बेगम! बेगम! अज मैं तेरे लई कुझ लंबा ते मोटा लै के आया हां!',
      ur='بیگم! بیگم! اج میں تیرے لئی کجھ لمبا تے موٹا لے کے آیا ہاں!', ro='Begum! Begum! Ajj main tere layi kujh lamba te mota le ke aaya haan!'),
 dict(id='c03', who='g', mood='shock', hi='हाए हाए! हौली बोलो जी, गुआंढी सुण लैणगे!',
      ur='ہائے ہائے! ہولی بولو جی، گوانڈی سن لین گے!', ro='Haye haye! Hauli bolo ji, gwandhi sun lainge!'),
 dict(id='c04', who='m', mood='punch', hi='सुण लैण दे! पूरे बज़ार विच ऐना वड्डा किसे कोल नहीं सी!',
      ur='سن لین دے! پورے بزار وچ اینا وڈا کسے کول نئیں سی!', ro='Sun lain de! Poore bazaar vich aina vadda kise kol nahi si!'),
 dict(id='c05', who=None, img='bag', mood='build', n=40),
 dict(id='c06', who='g', mood='innocent', hi='सच्ची? पर पैहलां चंगी तरां धो के लिआए हो ना?',
      ur='سچی؟ پر پہلاں چنگی طرح دھو کے لیائے او نا؟', ro='Sachi? Par pehlan changi tarah dho ke liaaye o na?'),
 dict(id='c07', who='m', mood='innocent', hi='धो के वी लिआया, ते बिलकुल ताज़ा, अज ही खेतां तों आया!',
      ur='دھو کے وی لیایا، تے بالکل تازہ، اج ای کھیتاں توں آیا!', ro='Dho ke vi liaaya, te bilkul taaza, ajj hi khetan ton aaya!'),
 dict(id='c08', who='g', mood='sneaky', hi='सर्दियां विच ऐहो जेही चीज़ दी बड़ी लोड़ सी मैनूं!',
      ur='سردیاں وچ ایہو جہی چیز دی بڑی لوڑ سی مینوں!', ro='Sardiyan vich eho jehi cheez di badi lorh si mainu!'),
 dict(id='c09', who='m', mood='sneaky', hi='अज रात इहनूं गरम करके, असीं दोवें रल के मज़े लवांगे!',
      ur='اج رات ایہنوں گرم کر کے، اسیں دوویں رل کے مزے لواں گے!', ro='Ajj raat ehnu garam karke, asin dovein ral ke maze lavange!'),
 dict(id='c10', who=None, img='carrots', mood='shock', n=48),
 dict(id='c11', who='g', mood='shock', hi='गाजरां? मैं समझी पता नहीं की लिआए हो!',
      ur='گاجراں؟ میں سمجھی پتا نئیں کی لیائے او!', ro='Gajraan?! Main samjhi pata nahi ki liaaye o!'),
 dict(id='c12', who='m', mood='stare', hi='तूं की समझी सी बेगम? गजरेला बणाएंगी ना?',
      ur='توں کی سمجھی سی بیگم؟ گجریلا بنائیں گی نا؟', ro='Tu ki samjhi si Begum? Gajrela banayengi na?'),
 dict(id='c13', who='g', mood='punch', hi='बणाऊंगी, पर पैहलां सारियां गाजरां तुसीं आप कद्दो!',
      ur='بناواں گی، پر پہلاں ساریاں گاجراں تسیں آپ کدو!', ro='Banaungi, par pehlan saariyan gajraan tusi aap kaddo!'),
 dict(id='c14', who='m', mood='shock', hi='मैं? सारियां? इह तां सारी रात लग जाऊगी!',
      ur='میں؟ ساریاں؟ ایہہ تے ساری رات لگ جاؤ گی!', ro='Main? Saariyan? Eh taan saari raat lag jaugi!'),
 dict(id='c15', who='g', mood='punch', hi='हां जी! लंबा ते मोटा तुसीं लिआए, मिहनत वी तुसीं करो!',
      ur='ہاں جی! لمبا تے موٹا تسیں لیائے، محنت وی تسیں کرو!', ro='Haan ji! Lamba te mota tusi liaaye, mehnat vi tusi karo!'),
 dict(id='c16', who='mv', img='gratec', mood='calm', hi='लंबा ते मोटा लिआउण दा शौक, सारी रात कद्दणा पै गिआ!',
      ur='لمبا تے موٹا لیاون دا شوق، ساری رات کدنا پے گیا!', ro='Lamba te mota liaun da shauq, saari raat kaddna pai gaya!'),
 dict(id='c17', who='gv', img='halwa', mood='party', hi='वाह जी! हलवा तां सच्ची बड़ा मज़ेदार बणिआ!',
      ur='واہ جی! حلوہ تے سچی بڑا مزیدار بنیا!', ro='Wah ji! Halwa taan sachi bada mazedaar baneya!'),
]
TITLE = dict(ur='لمبا تے موٹا، ساری رات!', ro='Lamba Te Mota, Saari Raat!')
json.dump(dict(shots=S, title=TITLE), open('/home/claude/mb02/ep.json', 'w'), ensure_ascii=False, indent=1)
print(len(S), 'shots', sum(1 for s in S if s['who']), 'lines')
