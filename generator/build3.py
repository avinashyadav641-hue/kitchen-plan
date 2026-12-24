#!/usr/bin/env python3
"""Cook's booklet v3 — Hinglish + Hindi from one script (kept in sync).
Day page = one numbered 'kya banana hai' list (names only, lunch + dinner together)
+ every recipe for that day on the same page (chicken, protein side, soup, coleslaw).
Chicken = name + 'air fryer 190°C, 10-12 min' + saamaan only (no tareeka) unless it's a gravy."""
import html, re, sys, pathlib
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")

def t(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(s))

def ings(*rows):
    return [(n.strip(), q.strip()) for n, _, q in (r.partition("|") for r in rows)]

def rec(name, kind, items, steps=(), air="", cols="three", when=""):
    return dict(name=name, kind=kind, ings=items, steps=list(steps), air=air, cols=cols, when=when)

# =====================================================================  HINGLISH
def hinglish():
    SALT = "Namak"
    CB = "Chicken breast | 750 g"
    AIR = "Air fryer 190°C · 10–12 min"
    AIRG = AIR
    def ch(name, *rows, steps=(), air=AIR):
        return rec(name, "chicken", ings(CB, *rows), steps, air, "two")

    KALA = rec("Kala Chana Salad", "protein side",
               ings("Kala chana | 150 g", "Kheera | 1", "Tamatar | 1", "Pyaaz | 1 chhota", "Hari mirch | 1",
                    "Dhaniya | 2 tbsp", "Nimbu | 1", "Chaat masala | ½ tsp", "Bhuna jeera | ½ tsp", SALT),
               ["Bhige chana, naya paani + namak: cooker 5–6 seeti (naram, gale nahi). Thanda karo.",
                "Kati sabzi aur masale milao. Nimbu khaane ke time."])
    KABULI = rec("Kabuli Chana Salad", "protein side",
                 ings("Kabuli chana | 150 g", "Kheera | 1", "Tamatar | 1", "Pyaaz | 1 chhota", "Shimla mirch | ½",
                      "Dhaniya | 2 tbsp", "Nimbu | 1", "Olive oil | 1 tsp", "Kali mirch | ½ tsp", SALT),
                 ["Bhige chana, naya paani + namak: cooker 5–6 seeti — naram. Thanda karo.",
                  "Kati sabzi, dhaniya milao. Nimbu, olive oil, kali mirch, namak khaane ke time."])
    RAJMA = rec("Rajma Salad", "protein side",
                ings("Rajma | 120 g", "Kheera | 1", "Tamatar | 1", "Pyaaz | 1 chhota", "Dhaniya | 2 tbsp",
                     "Nimbu | 1", "Chaat masala | ½ tsp", SALT),
                ["Bhige rajma, naya paani + namak: cooker 6–8 seeti. **Bilkul naram** — kaccha rajma pet kharab karta hai.",
                 "Thanda karke kati sabzi, dhaniya, nimbu, chaat masala, namak milao."])
    COLE = rec("Coleslaw", "salad",
               ings("Patta gobhi | 250 g", "Gajar | 1", "Gaadha dahi | 100 g", "Mayonnaise | 1 tbsp",
                    "Nimbu | swaad anusaar", "Kali mirch | ½ tsp", SALT),
               ["Gobhi, gajar patla lamba kaato / kaddukas. Dahi, mayo, nimbu, kali mirch, namak milao — khaane se thoda pehle."], cols="two")
    MUSH = rec("Mushroom Soup", "soup",
               ings("Mushroom | 250 g", "Pyaaz | 1 chhota", "Lehsun | 3 kali", "Butter | 1 tsp", "Paani | 400 ml", "Milk powder | 2 tbsp (15 g)"),
               ["Butter mein pyaaz-lehsun 2 min, mushroom 5 min. 300 ml paani, 10 min. Blend.",
                "Milk powder 100 ml garam paani mein ghol kar milao, 2 min garam. Namak, kali mirch."], when="Monday")
    TOM = rec("Tomato Soup", "soup",
              ings("Tamatar | 500 g", "Pyaaz | 1", "Lehsun | 3 kali", "Oil | 1 tsp", "Paani | 300 ml", "Milk powder (optional) | 1 tbsp"),
              ["Oil mein pyaaz-lehsun 2 min, tamatar 8–10 min. Paani, 10 min. Blend.",
               "Namak, kali mirch. Creamy chahiye to milk powder ghol kar milao."], when="Wednesday")
    BROC = rec("Broccoli Soup", "soup",
               ings("Broccoli | 300 g", "Pyaaz | 1 chhota", "Lehsun | 2 kali", "Paani | 450 ml", "Milk powder | 2½ tbsp (20 g)"),
               ["350 ml paani mein pyaaz, lehsun, broccoli 8–10 min ubaalo. Blend.",
                "Milk powder 100 ml garam paani mein ghol kar milao, 2 min garam. Namak, kali mirch."], when="Friday")
    VEG = rec("Veg Soup", "soup",
              ings("Gajar | 1", "Beans | 100 g", "Patta gobhi | 100 g", "Tamatar | 1", "Lehsun | 2 kali", "Paani | 750 ml", "Oregano | ½ tsp"),
              ["Sabzi chhote tukde. Paani mein 15–20 min dheemi aanch.",
               "Oregano, namak, kali mirch. Blend nahi karna."], when="Sunday")

    DAYS = [
     dict(day="MONDAY", alt="Somvaar", make=[
        ch("Lemon Garlic Herb Chicken", "Lehsun (crushed) | 6 kali", "Nimbu ka ras | 2 tbsp", "Olive oil | 1 tbsp",
           "Oregano / mixed herbs | 1 tsp", "Kashmiri mirch | 1 tsp", "Kali mirch | 1 tsp", SALT),
        "Jeera rice", "Gaadha moong dal", ("Greek salad", "kheera, tamatar, shimla mirch, pyaaz + oregano"),
        "Aloo wedges", MUSH, "Garlic broccoli"],
      tonight="Kal ke liye: **150 g kala chana** bhigo do + **300 g dahi** kapde mein latka do (tikka ke liye)."),
     dict(day="TUESDAY", alt="Mangalvaar", make=[
        ch("Tandoori Chicken Tikka", "Gaadha dahi | 150 g", "Adrak-lehsun paste | 1 tbsp", "Tandoori masala | 2 tsp",
           "Kashmiri mirch | 1 tsp", "Bhuna jeera powder | 1 tsp", "Nimbu ka ras | 1 tbsp", SALT),
        "Chawal", KALA, "Kheera raita", "Shakarkandi wedges", "Mixed veg stir-fry", "Kheera salad"],
      tonight="Kal ke liye: **150 g kabuli chana** bhigo do."),
     dict(day="WEDNESDAY", split=2, alt="Budhvaar", make=[
        ch("Mediterranean Herb Chicken", "Lehsun (crushed) | 5 kali", "Nimbu ka ras | 2 tbsp", "Olive oil | 1 tbsp",
           "Oregano / mixed herbs | 1 tsp", "Jeera powder | ½ tsp", "Kashmiri mirch | 1 tsp", "Kali mirch | 1 tsp", SALT),
        "Namkeen veg dalia", KABULI, "Aloo wedges", TOM, "Mushroom + shimla mirch"],
      tonight="Kal ke liye: **200 g dahi** kapde mein latka do (coleslaw ke liye)."),
     dict(day="THURSDAY", alt="Guruvaar", make=[
        ch("Chicken Curry (Paprika Tomato)", "Pyaaz (barik) | 1", "Lehsun | 5 kali", "Kashmiri mirch | 2 tsp",
           "Tamatar puree | 200 g", "Olive oil | 1 tbsp", "Milk powder | 1 tbsp (10 g)", "Kali mirch | ½ tsp", SALT,
           steps=["Gravy: oil mein pyaaz-lehsun, Kashmiri mirch, tamatar puree 5 min. Milk powder ½ cup paani mein ghol kar daalo.",
                  "Air-fried chicken gravy mein daal kar 3–4 minute."], air=AIRG),
        "Pasta", "Beans", COLE, "Chawal", "Paneer bhurji", "Roasted gajar + shimla mirch"],
      tonight="Kal ke liye: **150 g kala chana** bhigo do + **400 g dahi** latka do (garlic dahi ke liye)."),
     dict(day="FRIDAY", split=2, alt="Shukravaar", make=[
        ch("Chicken Shawarma Strips", "Dahi | 100 g", "Lehsun (crushed) | 5 kali", "Nimbu ka ras | 2 tbsp", "Jeera powder | 1 tsp",
           "Dhaniya powder | 1 tsp", "Kashmiri mirch | 1 tsp", "Kali mirch | ½ tsp", "Dalchini powder | 1 chutki", SALT),
        "Chawal", KALA, "Garlic dahi", "Shakarkandi wedges", BROC, "Kheera salad"],
      tonight="Kal ke liye: **120 g rajma** paani mein bhigo do."),
     dict(day="SATURDAY", alt="Shanivaar", make=[
        ch("Hariyali Chicken", "Hara dhaniya | 1 cup", "Pudina | ½ cup", "Hari mirch | 2", "Lehsun | 4 kali", "Adrak | 1 inch",
           "Dahi | 100 g", "Nimbu ka ras | 1 tbsp", "Jeera powder | 1 tsp", SALT),
        "Aloo wedges", "Chatpata corn", "Green salad", "Chawal", RAJMA, "Garlic mushroom"],
      tonight="Kal kuch bhigona nahi. Moong dal subah 30 min bhigo dena."),
     dict(day="SUNDAY", alt="Ravivaar", make=[
        ch("Home-Style Chicken Curry", "Pyaaz (barik) | 2", "Tamatar (barik) | 2", "Adrak-lehsun paste | 1 tbsp", "Oil | 1 tbsp",
           "Jeera, haldi | ½ tsp each", "Dhaniya powder | 1½ tsp", "Kashmiri mirch | 1 tsp", "Garam masala | ½ tsp", SALT,
           steps=["Curry masala bhuno (**sirf 1 tbsp oil**) + ½ cup paani.",
                  "Air-fried chicken daal kar 3–4 minute. Garam masala, dhaniya."], air=AIRG),
        "Jeera rice", "Gaadha moong dal", "Kheera-tamatar salad", "Shakarkandi wedges", VEG, "Paneer salad"],
      tonight="Agle hafte **Week B (international)**. Uski shopping list check karo. Kal ke liye: **150 g kabuli chana** bhigo do + **800 g dahi** latka do (tzatziki, hummus, souvlaki)."),
    ]

    SHOP = [
     ("Protein + dairy", ings("Chicken breast | 5.25 kg", "Ande | 30 (1 tray)", "Dahi | 2–2.5 kg", "Paneer | 350 g", "Skimmed milk powder | 60 g")),
     ("Dal + anaaj", ings("Peeli moong dal | 300 g", "Kala chana | 300 g", "Kabuli chana | 150 g", "Rajma | 120 g", "Chawal | 1.2 kg", "Dalia | 150 g", "Pasta | 200 g")),
     ("Sabzi", ings("Aloo | 1.5 kg", "Shakarkandi | 1.5 kg", "Kheera | 14–16", "Tamatar | 2 kg", "Pyaaz | 1 kg", "Lehsun | 4 gaanth", "Adrak | 1 tukda",
                    "Broccoli | 750 g", "Mushroom | 700 g", "Gajar | 7", "Beans | 450 g", "Shimla mirch | 5", "Patta gobhi | 1 medium",
                    "Matar | 100 g", "Sweet corn daane | 300 g", "Nimbu | 15", "Hara dhaniya | 3 gaddi", "Pudina | 1 gaddi", "Hari mirch | 100 g")),
     ("Pantry", ings("Tamatar puree | 200 g", "Adrak-lehsun paste | 1 jar", "Mayonnaise | 1 chhoti bottle", "Olive oil, oil, ghee, butter | ",
                     "Masale: oregano / mixed herbs, Kashmiri mirch, tandoori masala, jeera, jeera powder, dhaniya powder, haldi, garam masala, dalchini, hing, chaat masala, kali mirch | ")),
    ]

    front1 = '''
<div class="cover"><div class="kicker">3 LOG · LUNCH + DINNER · 7 DIN</div><h1 class="big">7-Din Kitchen Plan</h1>
<div class="sub">Har din ka 1 page: upar <b>kya banana hai</b>, neeche us din ki <b>saari recipes</b>.</div></div>
<div class="sec"><span class="num">A</span>ROZ KE RULES</div>
<ol class="steps">
  <li><b>Chicken:</b> roz 750 g (3 log). <b>Air fryer 190°C, 10–12 minute</b> → <b>2 dabbe</b>: lunch + dinner.</li>
  <li><b>Oil, ghee, butter:</b> chammach se naap kar. Bottle se seedha nahi.</li>
  <li><b>Doodh nahi:</b> hamesha <b>skimmed milk powder</b>, garam paani mein ghol kar.</li>
  <li><b>Air fryer:</b> basket 2/3 se zyada mat bharo. Beech mein palto / shake karo.</li>
  <li><b>Fridge:</b> dinner ka khana aur bacha rice turant fridge mein.</li>
</ol>
<div class="naap"><b>Naap:</b> tbsp = bada chammach · tsp = chhota chammach · katori = 150 ml</div>
<div class="sec"><span class="num">B</span>AIR FRYER — temperature aur time</div>
<ul class="plain air">
  <li><b>Chicken (har din)</b> — 190°C, 10–12 min</li>
  <li><b>Aloo wedges</b> — 5 min ubaal → cornflour + oil → 200°C, 15–18 min</li>
  <li><b>Shakarkandi wedges</b> — cornflour + oil → 190–200°C, 15–18 min</li>
  <li><b>Gajar, shimla mirch</b> — 190°C, 10–12 min</li>
</ul>
<div class="diet"><div class="tlabel">DIET PLATE — MERE LIYE</div>
<ul class="plain">
  <li><b>Chicken:</b> mera poora hissa.</li>
  <li><b>Dal / chana / rajma:</b> 1 katori.</li>
  <li><b>Lunch:</b> chawal / dalia / pasta / wedges — kul 1 katori. Dal-chana wale din <b>¾ katori</b>.</li>
  <li><b>Dinner:</b> pehle 1 bowl soup. Chawal / wedges — sirf <b>½ katori</b>.</li>
  <li><b>Sabzi aur salad:</b> 2 katori — zyada bhi chalega.</li>
</ul></div>'''
    prep = ("<b>Raat ki taiyaari:</b> Mon — 150 g kala chana bhigo + 300 g dahi latkao · Tue — 150 g kabuli chana · "
            "Wed — 200 g dahi latkao · Thu — 150 g kala chana + 400 g dahi latkao · Fri — 120 g rajma · Sat / Sun — kuch nahi")
    L = dict(lang="en", title="7-Din Kitchen Plan", foot="7-Din Kitchen Plan", page="Page",
             saamaan="SAAMAAN", tareeka="TAREEKA", make="KYA BANANA HAI?", rec="recipe neeche",
             pill="3 log · Lunch + Dinner", tonight="AAJ RAAT KI TAIYAARI:", cont="(page 2)",
             front1=front1, f1="Shuruaat", week="Hafte ka Menu", f2="Weekly menu", prep=prep,
             soups="Soup — 4 recipes", soupsub="3 log · <b>doodh ki jagah milk powder</b> — garam paani mein ghol kar daalo.",
             fsoup="Soups", when=lambda d: f"{d} dinner",
             shop="Hafte ki Shopping List", shopsub="3 log · 7 din · lagbhag quantity", fshop="Shopping list",
             daylabel=lambda d: d["day"].title())
    return L, DAYS, [MUSH, TOM, BROC, VEG], SHOP

# =====================================================================  HINDI
def hindi():
    SALT = "नमक"
    CB = "चिकन ब्रेस्ट | 750 ग्राम"
    AIR = "एयर फ्रायर 190°C · 10–12 मिनट"
    AIRG = AIR
    def ch(name, *rows, steps=(), air=AIR):
        return rec(name, "चिकन", ings(CB, *rows), steps, air, "two")

    KALA = rec("काला चना सलाद", "प्रोटीन साइड",
               ings("काला चना | 150 ग्राम", "खीरा | 1", "टमाटर | 1", "प्याज़ | 1 छोटा", "हरी मिर्च | 1",
                    "हरा धनिया | 2 बड़े चम्मच", "नींबू | 1", "चाट मसाला | ½ छोटा चम्मच", "भुना जीरा | ½ छोटा चम्मच", SALT),
               ["भीगे चने, नया पानी + नमक: कुकर में 5–6 सीटी (नरम, पर गले नहीं)। ठंडा करें।",
                "कटी सब्ज़ियाँ और मसाले मिलाएँ। नींबू खाने के समय।"])
    KABULI = rec("काबुली चना सलाद", "प्रोटीन साइड",
                 ings("काबुली चना | 150 ग्राम", "खीरा | 1", "टमाटर | 1", "प्याज़ | 1 छोटा", "शिमला मिर्च | ½",
                      "हरा धनिया | 2 बड़े चम्मच", "नींबू | 1", "ऑलिव ऑयल | 1 छोटा चम्मच", "काली मिर्च | ½ छोटा चम्मच", SALT),
                 ["भीगे चने, नया पानी + नमक: कुकर में 5–6 सीटी — नरम। ठंडा करें।",
                  "कटी सब्ज़ियाँ, धनिया मिलाएँ। नींबू, ऑलिव ऑयल, काली मिर्च, नमक खाने के समय।"])
    RAJMA = rec("राजमा सलाद", "प्रोटीन साइड",
                ings("राजमा | 120 ग्राम", "खीरा | 1", "टमाटर | 1", "प्याज़ | 1 छोटा", "हरा धनिया | 2 बड़े चम्मच",
                     "नींबू | 1", "चाट मसाला | ½ छोटा चम्मच", SALT),
                ["भीगा राजमा, नया पानी + नमक: कुकर में 6–8 सीटी। **बिल्कुल नरम** — कच्चा राजमा पेट खराब करता है।",
                 "ठंडा करके कटी सब्ज़ियाँ, धनिया, नींबू, चाट मसाला, नमक मिलाएँ।"])
    COLE = rec("कोलस्लॉ", "सलाद",
               ings("पत्ता गोभी | 250 ग्राम", "गाजर | 1", "गाढ़ा दही | 100 ग्राम", "मेयोनीज़ | 1 बड़ा चम्मच",
                    "नींबू | स्वाद अनुसार", "काली मिर्च | ½ छोटा चम्मच", SALT),
               ["गोभी, गाजर पतली लंबी काटें / कद्दूकस करें। दही, मेयो, नींबू, काली मिर्च, नमक मिलाएँ — खाने से थोड़ा पहले।"], cols="two")
    MUSH = rec("मशरूम सूप", "सूप",
               ings("मशरूम | 250 ग्राम", "प्याज़ | 1 छोटा", "लहसुन | 3 कली", "मक्खन | 1 छोटा चम्मच", "पानी | 400 मि.ली.", "मिल्क पाउडर | 2 बड़े चम्मच"),
               ["मक्खन में प्याज़-लहसुन 2 मिनट, फिर मशरूम 5 मिनट। 300 मि.ली. पानी, 10 मिनट। ब्लेंड करें।",
                "मिल्क पाउडर 100 मि.ली. गरम पानी में घोलकर मिलाएँ, 2 मिनट गरम करें। नमक, काली मिर्च।"], when="सोमवार")
    TOM = rec("टमाटर सूप", "सूप",
              ings("टमाटर | 500 ग्राम", "प्याज़ | 1", "लहसुन | 3 कली", "तेल | 1 छोटा चम्मच", "पानी | 300 मि.ली.", "मिल्क पाउडर (चाहें तो) | 1 बड़ा चम्मच"),
              ["तेल में प्याज़-लहसुन 2 मिनट, टमाटर 8–10 मिनट। पानी, 10 मिनट। ब्लेंड करें।",
               "नमक, काली मिर्च। क्रीमी चाहिए तो मिल्क पाउडर घोलकर मिलाएँ।"], when="बुधवार")
    BROC = rec("ब्रोकली सूप", "सूप",
               ings("ब्रोकली | 300 ग्राम", "प्याज़ | 1 छोटा", "लहसुन | 2 कली", "पानी | 450 मि.ली.", "मिल्क पाउडर | 2½ बड़े चम्मच"),
               ["350 मि.ली. पानी में प्याज़, लहसुन, ब्रोकली 8–10 मिनट उबालें। ब्लेंड करें।",
                "मिल्क पाउडर 100 मि.ली. गरम पानी में घोलकर मिलाएँ, 2 मिनट गरम करें। नमक, काली मिर्च।"], when="शुक्रवार")
    VEG = rec("वेज सूप", "सूप",
              ings("गाजर | 1", "बीन्स | 100 ग्राम", "पत्ता गोभी | 100 ग्राम", "टमाटर | 1", "लहसुन | 2 कली", "पानी | 750 मि.ली.", "ओरिगैनो | ½ छोटा चम्मच"),
              ["सब्ज़ियाँ छोटे टुकड़ों में काटें। पानी में 15–20 मिनट धीमी आँच पर पकाएँ।",
               "ओरिगैनो, नमक, काली मिर्च। ब्लेंड नहीं करना।"], when="रविवार")

    DAYS = [
     dict(day="सोमवार", alt="Monday", make=[
        ch("लेमन गार्लिक हर्ब चिकन", "लहसुन (कुचला) | 6 कली", "नींबू का रस | 2 बड़े चम्मच", "ऑलिव ऑयल | 1 बड़ा चम्मच",
           "ओरिगैनो / मिक्स्ड हर्ब्स | 1 छोटा चम्मच", "कश्मीरी मिर्च | 1 छोटा चम्मच", "काली मिर्च | 1 छोटा चम्मच", SALT),
        "जीरा राइस", "गाढ़ी मूंग दाल", ("ग्रीक सलाद", "खीरा, टमाटर, शिमला मिर्च, प्याज़ + ओरिगैनो"),
        "आलू वेजेज़", MUSH, "लहसुन वाली ब्रोकली"],
      tonight="कल के लिए: **150 ग्राम काला चना** भिगो दें + **300 ग्राम दही** कपड़े में बाँधकर लटका दें (टिक्का के लिए)।"),
     dict(day="मंगलवार", alt="Tuesday", make=[
        ch("तंदूरी चिकन टिक्का", "गाढ़ा दही | 150 ग्राम", "अदरक-लहसुन पेस्ट | 1 बड़ा चम्मच", "तंदूरी मसाला | 2 छोटे चम्मच",
           "कश्मीरी मिर्च | 1 छोटा चम्मच", "भुना जीरा पाउडर | 1 छोटा चम्मच", "नींबू का रस | 1 बड़ा चम्मच", SALT),
        "चावल", KALA, "खीरा रायता", "शकरकंदी वेजेज़", "मिक्स सब्ज़ी", "खीरा सलाद"],
      tonight="कल के लिए: **150 ग्राम काबुली चना** भिगो दें।"),
     dict(day="बुधवार", split=2, alt="Wednesday", make=[
        ch("मेडिटेरेनियन हर्ब चिकन", "लहसुन (कुचला) | 5 कली", "नींबू का रस | 2 बड़े चम्मच", "ऑलिव ऑयल | 1 बड़ा चम्मच",
           "ओरिगैनो / मिक्स्ड हर्ब्स | 1 छोटा चम्मच", "जीरा पाउडर | ½ छोटा चम्मच", "कश्मीरी मिर्च | 1 छोटा चम्मच", "काली मिर्च | 1 छोटा चम्मच", SALT),
        "नमकीन सब्ज़ी दलिया", KABULI, "आलू वेजेज़", TOM, "मशरूम + शिमला मिर्च"],
      tonight="कल के लिए: **200 ग्राम दही** कपड़े में लटका दें (कोलस्लॉ के लिए)।"),
     dict(day="गुरुवार", alt="Thursday", make=[
        ch("चिकन करी (पपरिका टमाटर)", "प्याज़ (बारीक) | 1", "लहसुन | 5 कली", "कश्मीरी मिर्च | 2 छोटे चम्मच", "टमाटर प्यूरी | 200 ग्राम",
           "ऑलिव ऑयल | 1 बड़ा चम्मच", "मिल्क पाउडर | 1 बड़ा चम्मच", "काली मिर्च | ½ छोटा चम्मच", SALT,
           steps=["ग्रेवी: तेल में प्याज़-लहसुन, कश्मीरी मिर्च, टमाटर प्यूरी 5 मिनट। मिल्क पाउडर ½ कप पानी में घोलकर डालें।",
                  "एयर फ्राई किया चिकन ग्रेवी में डालकर 3–4 मिनट।"], air=AIRG),
        "पास्ता", "बीन्स", COLE, "चावल", "पनीर भुर्जी", "रोस्टेड गाजर + शिमला मिर्च"],
      tonight="कल के लिए: **150 ग्राम काला चना** भिगो दें + **400 ग्राम दही** लटका दें (लहसुन वाले दही के लिए)।"),
     dict(day="शुक्रवार", split=2, alt="Friday", make=[
        ch("चिकन शवारमा स्ट्रिप्स", "दही | 100 ग्राम", "लहसुन (कुचला) | 5 कली", "नींबू का रस | 2 बड़े चम्मच", "जीरा पाउडर | 1 छोटा चम्मच",
           "धनिया पाउडर | 1 छोटा चम्मच", "कश्मीरी मिर्च | 1 छोटा चम्मच", "काली मिर्च | ½ छोटा चम्मच", "दालचीनी पाउडर | 1 चुटकी", SALT),
        "चावल", KALA, "लहसुन वाला दही", "शकरकंदी वेजेज़", BROC, "खीरा सलाद"],
      tonight="कल के लिए: **120 ग्राम राजमा** पानी में भिगो दें।"),
     dict(day="शनिवार", alt="Saturday", make=[
        ch("हरियाली चिकन", "हरा धनिया | 1 कप", "पुदीना | ½ कप", "हरी मिर्च | 2", "लहसुन | 4 कली", "अदरक | 1 इंच",
           "दही | 100 ग्राम", "नींबू का रस | 1 बड़ा चम्मच", "जीरा पाउडर | 1 छोटा चम्मच", SALT),
        "आलू वेजेज़", "चटपटा कॉर्न", "हरा सलाद", "चावल", RAJMA, "लहसुन वाले मशरूम"],
      tonight="कल कुछ भिगोना नहीं है। मूंग दाल सुबह 30 मिनट भिगो दें।"),
     dict(day="रविवार", alt="Sunday", make=[
        ch("घर जैसी चिकन करी", "प्याज़ (बारीक) | 2", "टमाटर (बारीक) | 2", "अदरक-लहसुन पेस्ट | 1 बड़ा चम्मच", "तेल | 1 बड़ा चम्मच",
           "जीरा, हल्दी | ½-½ छोटा चम्मच", "धनिया पाउडर | 1½ छोटा चम्मच", "कश्मीरी मिर्च | 1 छोटा चम्मच", "गरम मसाला | ½ छोटा चम्मच", SALT,
           steps=["करी का मसाला भूनें (**सिर्फ़ 1 बड़ा चम्मच तेल**) + ½ कप पानी।",
                  "एयर फ्राई किया चिकन डालकर 3–4 मिनट। गरम मसाला, हरा धनिया।"], air=AIRG),
        "जीरा राइस", "गाढ़ी मूंग दाल", "खीरा-टमाटर सलाद", "शकरकंदी वेजेज़", VEG, "पनीर सलाद"],
      tonight="अगले हफ़्ते **हफ़्ता B (इंटरनेशनल)**। उसकी शॉपिंग लिस्ट चेक करें। कल के लिए: **150 ग्राम काबुली चना** भिगो दें + **800 ग्राम दही** लटका दें (त्ज़ात्ज़ीकी, हमस, सुवलाकी)।"),
    ]

    SHOP = [
     ("प्रोटीन + डेयरी", ings("चिकन ब्रेस्ट | 5.25 किलो", "अंडे | 30 (1 ट्रे)", "दही | 2–2.5 किलो", "पनीर | 350 ग्राम", "स्किम्ड मिल्क पाउडर | 60 ग्राम")),
     ("दाल + अनाज", ings("पीली मूंग दाल | 300 ग्राम", "काला चना | 300 ग्राम", "काबुली चना | 150 ग्राम", "राजमा | 120 ग्राम", "चावल | 1.2 किलो", "दलिया | 150 ग्राम", "पास्ता | 200 ग्राम")),
     ("सब्ज़ी", ings("आलू | 1.5 किलो", "शकरकंदी | 1.5 किलो", "खीरा | 14–16", "टमाटर | 2 किलो", "प्याज़ | 1 किलो", "लहसुन | 4 गाँठ", "अदरक | 1 टुकड़ा",
                     "ब्रोकली | 750 ग्राम", "मशरूम | 700 ग्राम", "गाजर | 7", "बीन्स | 450 ग्राम", "शिमला मिर्च | 5", "पत्ता गोभी | 1 मध्यम",
                     "मटर | 100 ग्राम", "स्वीट कॉर्न दाने | 300 ग्राम", "नींबू | 15", "हरा धनिया | 3 गड्डी", "पुदीना | 1 गड्डी", "हरी मिर्च | 100 ग्राम")),
     ("पैंट्री", ings("टमाटर प्यूरी | 200 ग्राम", "अदरक-लहसुन पेस्ट | 1 जार", "मेयोनीज़ | 1 छोटी बोतल", "ऑलिव ऑयल, तेल, घी, मक्खन",
                      "मसाले: ओरिगैनो / मिक्स्ड हर्ब्स, कश्मीरी मिर्च, तंदूरी मसाला, जीरा, जीरा पाउडर, धनिया पाउडर, हल्दी, गरम मसाला, दालचीनी, हींग, चाट मसाला, काली मिर्च")),
    ]

    front1 = '''
<div class="cover"><div class="kicker">3 लोग · लंच + डिनर · 7 दिन</div><h1 class="big">7 दिन का किचन प्लान</h1>
<div class="sub">हर दिन का 1 पेज: ऊपर <b>क्या बनाना है</b>, नीचे उस दिन की <b>सारी रेसिपी</b>।</div></div>
<div class="sec"><span class="num">A</span>रोज़ के नियम</div>
<ol class="steps">
  <li><b>चिकन:</b> रोज़ 750 ग्राम (3 लोग)। <b>एयर फ्रायर 190°C, 10–12 मिनट</b> → <b>2 डिब्बे</b>: लंच + डिनर।</li>
  <li><b>तेल, घी, मक्खन:</b> चम्मच से नापकर डालें। बोतल से सीधे नहीं।</li>
  <li><b>दूध नहीं:</b> हमेशा <b>स्किम्ड मिल्क पाउडर</b>, गरम पानी में घोलकर।</li>
  <li><b>एयर फ्रायर:</b> बास्केट 2/3 से ज़्यादा न भरें। बीच में पलटें / हिलाएँ।</li>
  <li><b>फ्रिज:</b> डिनर का खाना और बचे चावल तुरंत फ्रिज में।</li>
</ol>
<div class="naap"><b>नाप:</b> बड़ा चम्मच = 15 मि.ली. · छोटा चम्मच = 5 मि.ली. · कटोरी = 150 मि.ली.</div>
<div class="sec"><span class="num">B</span>एयर फ्रायर — तापमान और समय</div>
<ul class="plain air">
  <li><b>चिकन (हर दिन)</b> — 190°C, 10–12 मिनट</li>
  <li><b>आलू वेजेज़</b> — 5 मिनट उबालें → कॉर्नफ्लोर + तेल → 200°C, 15–18 मिनट</li>
  <li><b>शकरकंदी वेजेज़</b> — कॉर्नफ्लोर + तेल → 190–200°C, 15–18 मिनट</li>
  <li><b>गाजर, शिमला मिर्च</b> — 190°C, 10–12 मिनट</li>
</ul>
<div class="diet"><div class="tlabel">डाइट प्लेट — मेरे लिए</div>
<ul class="plain">
  <li><b>चिकन:</b> मेरा पूरा हिस्सा।</li>
  <li><b>दाल / चना / राजमा:</b> 1 कटोरी।</li>
  <li><b>लंच:</b> चावल / दलिया / पास्ता / वेजेज़ — कुल 1 कटोरी। दाल-चने वाले दिन <b>¾ कटोरी</b>।</li>
  <li><b>डिनर:</b> पहले 1 बाउल सूप। चावल / वेजेज़ — सिर्फ़ <b>½ कटोरी</b>।</li>
  <li><b>सब्ज़ी और सलाद:</b> 2 कटोरी — ज़्यादा भी चलेगा।</li>
</ul></div>'''
    prep = ("<b>रात की तैयारी:</b> सोम — 150 ग्राम काला चना भिगोएँ + 300 ग्राम दही लटकाएँ · मंगल — 150 ग्राम काबुली चना · "
            "बुध — 200 ग्राम दही लटकाएँ · गुरु — 150 ग्राम काला चना + 400 ग्राम दही लटकाएँ · शुक्र — 120 ग्राम राजमा · शनि / रवि — कुछ नहीं")
    L = dict(lang="hi", title="7 दिन का किचन प्लान", foot="7 दिन का किचन प्लान", page="पेज",
             saamaan="सामान", tareeka="तरीका", make="क्या बनाना है?", rec="रेसिपी नीचे",
             pill="3 लोग · लंच + डिनर", tonight="आज रात की तैयारी:", cont="(पेज 2)",
             front1=front1, f1="शुरुआत", week="हफ़्ते का मेन्यू", f2="हफ़्ते का मेन्यू", prep=prep,
             soups="सूप — 4 रेसिपी", soupsub="3 लोग · <b>दूध की जगह मिल्क पाउडर</b> — गरम पानी में घोलकर डालें।",
             fsoup="सूप", when=lambda d: f"{d} डिनर",
             shop="हफ़्ते की शॉपिंग लिस्ट", shopsub="3 लोग · 7 दिन · लगभग मात्रा", fshop="शॉपिंग लिस्ट",
             daylabel=lambda d: d["day"])
    return L, DAYS, [MUSH, TOM, BROC, VEG], SHOP

# =====================================================================  HTML
def ing_list(items, cls):
    return f'<ul class="ings {cls}">' + "".join(
        f'<li><span class="box"></span><span class="n">{t(n)}</span>'
        + (f'<span class="dots"></span><span class="q">{t(q)}</span>' if q else "") + "</li>" for n, q in items) + "</ul>"

def steps(items):
    return '<ol class="steps">' + "".join(f"<li>{t(s)}</li>" for s in items) + "</ol>"

def item_name(x):
    return x["name"] if isinstance(x, dict) else (x[0] if isinstance(x, tuple) else x)

def render(L, DAYS, SOUPS, SHOP):
    def foot(label, n):
        return f'<div class="foot"><span>{t(L["foot"])} · {t(label)}</span><span>{L["page"]} {n}</span></div>'

    def make_box(items):
        lis = []
        for x in items:
            if isinstance(x, dict):
                lis.append(f'<li class="hasrec"><b>{t(x["name"])}</b> <span class="rec">— {t(L["rec"])}</span></li>')
            elif isinstance(x, tuple):
                lis.append(f'<li><b>{t(x[0])}</b> <span class="desc">({t(x[1])})</span></li>')
            else:
                lis.append(f"<li><b>{t(x)}</b></li>")
        return f'<div class="make"><div class="mh">{t(L["make"])}</div><ol>{"".join(lis)}</ol></div>'

    def recipe(num, r):
        tag = f'<span class="airpill">{t(r["air"])}</span>' if r["air"] else f'<span class="secsub">— {t(r["kind"])}</span>'
        out = (f'<div class="rblock"><div class="sec"><span class="num">{num}</span><span class="sname">{t(r["name"])}</span>{tag}</div>'
               f'<div class="lbl">{L["saamaan"]}</div>{ing_list(r["ings"], r["cols"])}')
        if r["steps"]:
            out += f'<div class="lbl">{L["tareeka"]}</div>{steps(r["steps"])}'
        return out + "</div>"

    def header(d, extra=""):
        return (f'<div class="dayline"><span class="day">{t(d["day"])} <span class="hi">· {t(d["alt"])} {t(extra)}</span></span>'
                f'<span class="pill">{t(L["pill"])}</span></div>')

    def day_pages(d, n):
        """split: int (old: one break) or list of break positions -> one page per chunk of recipes"""
        recs = [(i, x) for i, x in enumerate(d["make"], 1) if isinstance(x, dict)]
        split = d.get("split", len(recs))
        breaks = [split] if isinstance(split, int) else list(split)
        cuts = [0] + sorted(b for b in breaks if 0 < b < len(recs)) + [len(recs)]
        chunks = [recs[a:b] for a, b in zip(cuts, cuts[1:])]
        tonight = f'<div class="tonight"><b>{t(L["tonight"])}</b> {t(d["tonight"])}</div>'
        out = []
        for k, ch in enumerate(chunks):
            if k == 0:
                body = header(d) + make_box(d["make"]) + "".join(recipe(i, r) for i, r in ch)
            else:
                body = (header(d, L["cont"].replace("2", str(k + 1))) + ('<div class="roomy">' if d.get("roomy", True) else "<div>")
                        + "".join(recipe(i, r) for i, r in ch) + "</div>")
            last = k == len(chunks) - 1
            out.append(f'<section class="page dpage" data-day="{t(d["day"])}" data-chunk="{k}">{body}{tonight if last else ""}{foot(L["daylabel"](d), n + k)}</section>')
        return out

    pages = [f'<section class="page front">{L["front1"]}{foot(L["f1"], 1)}</section>']
    blocks = "".join(
        f'<div class="wday"><div class="wtitle">{t(d["day"])} <span class="hi">· {t(item_name(d["make"][0]))}</span></div>'
        f'<div class="wrow">{t(", ".join(item_name(x) for x in d["make"][1:]))}</div></div>' for d in DAYS)
    pages.append(f'<section class="page front"><h1>{t(L["week"])}</h1><div class="week">{blocks}</div>'
                 f'<div class="tonight small">{L["prep"]}</div>{foot(L["f2"], 2)}</section>')
    for d in DAYS:
        pages += day_pages(d, len(pages) + 1)
    cards = "".join(f'<div class="scard"><h3>{t(r["name"])}</h3><div class="swhen">{t(L["when"](r["when"]))}</div>'
                    f'<div class="lbl">{L["saamaan"]}</div>{ing_list(r["ings"], "one")}<div class="lbl">{L["tareeka"]}</div>{steps(r["steps"])}</div>'
                    for r in SOUPS)
    pages.append(f'<section class="page front"><h1>{t(L["soups"])}</h1><div class="sub">{L["soupsub"]}</div>'
                 f'<div class="sgrid">{cards}</div>{foot(L["fsoup"], len(pages) + 1)}</section>')
    cards = "".join(f'<div class="icard"><h4>{t(a)}</h4>{ing_list(b, "")}</div>' for a, b in SHOP)
    pages.append(f'<section class="page front"><h1>{t(L["shop"])}</h1><div class="sub">{t(L["shopsub"])}</div>'
                 f'<div class="shop">{cards}</div>{foot(L["fshop"], len(pages) + 1)}</section>')
    return pages

CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; }
body { font-family: "Avenir Next", "Helvetica Neue", Arial, sans-serif; color: #15202b; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; padding: 9mm 13mm 14mm; position: relative; overflow: hidden; break-after: page; }
.page:last-child { break-after: auto; }
b { font-weight: 700; }
ul, ol { margin: 0; padding: 0; list-style: none; }
.dayline { display: flex; justify-content: space-between; align-items: center; border-bottom: 3px solid #15202b; padding-bottom: 2mm; }
.day { font-size: 21pt; font-weight: 700; letter-spacing: .05em; }
.hi { font-weight: 500; color: #4a5a68; letter-spacing: 0; }
.pill { font-size: 11pt; font-weight: 700; border: 2px solid #15202b; border-radius: 99px; padding: 1mm 4mm; }
h1 { font-size: 25pt; line-height: 1.12; margin: 3mm 0 2mm; font-weight: 700; }
.sub { font-size: 14pt; color: #3b4a57; line-height: 1.4; }
/* what to make (lunch + dinner together) */
.make { border: 2px solid #c8d3da; background: #f5f8fa; border-radius: 3mm; padding: 2.5mm 4mm 1.4mm; margin-top: 3mm; }
.mh { font-size: 14pt; font-weight: 700; letter-spacing: .06em; color: #0f766e; margin-bottom: 1.6mm; }
.make ol { column-count: 2; column-gap: 8mm; font-size: 16.5pt; line-height: 1.3; counter-reset: m; }
.make li { counter-increment: m; position: relative; padding-left: 9.5mm; margin-bottom: 1.8mm; break-inside: avoid; }
.make li::before { content: counter(m); position: absolute; left: 0; top: .4mm; width: 7mm; height: 7mm; border-radius: 50%;
                   background: #5b6b78; color: #fff; font-size: 11.5pt; font-weight: 700; display: flex; align-items: center; justify-content: center; }
.make li.hasrec::before { background: #0f766e; }
.make li.hasrec b { color: #0f766e; }
.make .rec { font-size: 12pt; font-weight: 700; color: #0f766e; white-space: nowrap; }
.make .desc { font-size: 12.5pt; color: #3b4a57; }
/* recipes */
.sec { display: flex; align-items: center; flex-wrap: wrap; gap: 1mm 3mm; font-size: 17pt; font-weight: 700; background: #e8f3f1;
       border-left: 6px solid #0f766e; padding: 1.3mm 3mm; margin: 3.4mm 0 1.2mm; }
.secsub { font-weight: 500; color: #3b4a57; font-size: 13pt; }
.airpill { margin-left: auto; background: #15202b; color: #fff; font-size: 13pt; font-weight: 700; border-radius: 99px; padding: .7mm 3.5mm; white-space: nowrap; }
.num { display: inline-flex; align-items: center; justify-content: center; width: 8mm; height: 8mm; border-radius: 50%;
       background: #0f766e; color: #fff; font-size: 13pt; flex: none; }
.lbl { font-size: 11.5pt; font-weight: 700; letter-spacing: .12em; color: #0f766e; margin: 1.6mm 0 .8mm; }
.ings li { display: flex; align-items: baseline; gap: 2mm; break-inside: avoid; margin-bottom: .8mm; }
.ings .box { width: 4mm; height: 4mm; border: 1.8px solid #15202b; border-radius: 1mm; flex: none; align-self: center; }
.ings .dots { flex: 1 1 3mm; min-width: 2mm; border-bottom: 1.5px dotted #9aa7b1; transform: translateY(-1mm); }
.ings .q { font-weight: 700; white-space: nowrap; }
.ings.two { font-size: 16pt; line-height: 1.34; column-count: 2; column-gap: 9mm; }
.ings.three { font-size: 14.5pt; line-height: 1.32; column-count: 3; column-gap: 6mm; }
.steps { counter-reset: s; font-size: 16pt; }
.steps li { counter-increment: s; position: relative; padding-left: 10mm; margin-bottom: 1.2mm; line-height: 1.32; }
.steps li::before { content: counter(s); position: absolute; left: 0; top: .2mm; width: 7mm; height: 7mm; border-radius: 50%;
                    background: #15202b; color: #fff; font-weight: 700; display: flex; align-items: center; justify-content: center; font-size: 11.5pt; }
.tonight { border: 3px solid #b45309; background: #fff7ed; border-radius: 3mm; padding: 2mm 4mm; font-size: 15pt; line-height: 1.34; margin-top: 3.4mm; }
.tonight.small { font-size: 12.5pt; }
.tlabel { font-weight: 700; letter-spacing: .05em; color: #0f766e; font-size: 14pt; margin-bottom: 1mm; }
.foot { position: absolute; left: 13mm; right: 13mm; bottom: 7mm; display: flex; justify-content: space-between;
        font-size: 10pt; color: #5b6b78; border-top: 1px solid #c8d3da; padding-top: 2mm; }
/* front, menu, soups, shopping */
.cover { border: 3px solid #15202b; border-radius: 4mm; padding: 6mm 8mm; }
.kicker { font-size: 12pt; font-weight: 700; letter-spacing: .12em; color: #0f766e; }
h1.big { font-size: 36pt; margin: 2mm 0 2mm; }
.front .steps { font-size: 15pt; }
.naap { font-size: 14pt; margin: 2mm 0 0; color: #3b4a57; }
.plain { font-size: 15pt; line-height: 1.45; }
.plain li { margin-bottom: 1.4mm; padding-left: 6mm; position: relative; }
.plain li::before { content: ""; position: absolute; left: 0; top: 3.2mm; width: 2.4mm; height: 2.4mm; background: #0f766e; border-radius: 50%; }
.plain.air { font-size: 14pt; line-height: 1.35; }
.plain.air li { margin-bottom: .8mm; }
.diet { border: 3px solid #0f766e; background: #e8f3f1; border-radius: 3mm; padding: 3mm 5mm; margin-top: 4mm; }
.week { margin-top: 2mm; }
.wday { border-left: 5px solid #0f766e; padding: 1mm 0 1mm 4mm; margin-bottom: 4mm; }
.wtitle { font-size: 15.5pt; font-weight: 700; letter-spacing: .03em; }
.wday .hi { color: #0f766e; font-weight: 700; }
.wrow { font-size: 14pt; line-height: 1.35; }
.shop { column-count: 2; column-gap: 4mm; margin-top: 3mm; }
.icard { border: 1.8px solid #c8d3da; border-radius: 3mm; padding: 2.5mm 3mm 2mm; break-inside: avoid; margin-bottom: 3mm; }
.icard h4 { margin: 0 0 1.5mm; font-size: 13.5pt; color: #0f766e; }
.icard .ings { font-size: 12.5pt; line-height: 1.35; }
.sgrid { display: grid; grid-template-columns: 1fr 1fr; gap: 4mm; margin-top: 3mm; }
.scard { border: 2px solid #c8d3da; border-radius: 3mm; padding: 3mm 3.5mm; }
.scard h3 { margin: 0; font-size: 17pt; }
.swhen { font-size: 12pt; font-weight: 700; color: #0f766e; }
.ings.one { font-size: 14pt; line-height: 1.34; }
.scard .steps { font-size: 13.5pt; }
.roomy .sec { font-size: 19pt; margin-top: 5mm; }
.roomy .lbl { font-size: 13pt; margin-top: 3mm; }
.roomy .ings.three { column-count: 2; font-size: 17.5pt; line-height: 1.45; }
.roomy .steps { font-size: 18pt; }
.roomy .steps li { margin-bottom: 2.5mm; }
.roomy + .tonight { margin-top: 6mm; font-size: 16pt; }
"""

CSS_HI = r"""
body { font-family: "Kohinoor Devanagari", "ITF Devanagari", "Avenir Next", sans-serif; }
* { letter-spacing: 0 !important; }
.front .steps { font-size: 16pt; }
.plain { font-size: 16pt; }
.plain.air { font-size: 15pt; }
.naap { font-size: 15pt; }
.wrow { font-size: 14.5pt; }
.wtitle { font-size: 16pt; }
.tonight.small { font-size: 13.5pt; }
.icard .ings { font-size: 13.5pt; }
.front .scard .steps { font-size: 13.5pt; }
"""

CHECK = r"""<script>window.addEventListener('load',()=>{const r=[];document.querySelectorAll('section.page').forEach((p,i)=>{
const f=p.querySelector('.foot');let b=0;[...p.children].forEach(c=>{if(c!==f)b=Math.max(b,c.getBoundingClientRect().bottom)});
r.push(`page ${i+1}: overflow=${p.scrollHeight-p.clientHeight} gap=${Math.round(f.getBoundingClientRect().top-b)}`)});
const e=document.createElement('pre');e.id='report';e.textContent=r.join('\n');document.body.appendChild(e)});</script>"""

if __name__ == "__main__":
  for fn, stem, extra in ((hinglish, "b3_hl", ""), (hindi, "b3_hi", CSS_HI)):
      L, DAYS, SOUPS, SHOP = fn()
      pages = render(L, DAYS, SOUPS, SHOP)
      for check in (False, True):
          (OUT / f"{stem}{'_check' if check else ''}.html").write_text(
              f'<!doctype html><html lang="{L["lang"]}"><head><meta charset="utf-8"><title>{t(L["title"])}</title>'
              f'<style>{CSS}{extra}</style></head><body>{"".join(pages)}{CHECK if check else ""}</body></html>', encoding="utf-8")
      print(stem, "pages:", len(pages))
