"""Language-neutral food data for the app: nutrition per 100 g, recipes for the 'simple' dishes
(app-only — the printed booklet keeps them as names), and which dish sits at which menu position."""

# ---------------------------------------------------------------- raw ingredients: kcal, protein, carbs, fat per 100 g
NUT = {
 "chicken": (120, 22.5, 0, 2.6), "oil": (884, 0, 0, 100), "ghee": (900, 0, 0, 100), "butter": (717, 0.9, 0.1, 81),
 "garlic": (149, 6.4, 33, 0.5), "lemon": (22, 0.4, 6.9, 0.2), "curd": (61, 3.5, 4.7, 3.3), "hung_curd": (97, 9, 4, 5),
 "ggpaste": (90, 2.5, 18, 0.8), "spice": (300, 12, 50, 10), "onion": (40, 1.1, 9.3, 0.1), "tomato": (18, 0.9, 3.9, 0.2),
 "tomato_puree": (38, 1.7, 9, 0.2), "cucumber": (15, 0.7, 3.6, 0.1), "capsicum": (20, 0.9, 4.6, 0.2), "carrot": (41, 0.9, 9.6, 0.2),
 "cabbage": (25, 1.3, 5.8, 0.1), "broccoli": (34, 2.8, 6.6, 0.4), "mushroom": (22, 3.1, 3.3, 0.3), "beans": (31, 1.8, 7, 0.2),
 "peas": (81, 5.4, 14.5, 0.4), "corn": (86, 3.3, 19, 1.4), "chilli": (40, 2, 9.5, 0.2), "coriander": (23, 2.1, 3.7, 0.5),
 "mint": (44, 3.3, 8.4, 0.7), "ginger": (80, 1.8, 18, 0.8), "potato": (77, 2, 17.5, 0.1), "sweet_potato": (86, 1.6, 20, 0.1),
 "rice": (360, 6.8, 79, 0.6), "dalia": (342, 12.3, 76, 1.3), "pasta": (371, 13, 75, 1.5), "moong": (348, 24.5, 59, 1.2),
 "kala_chana": (360, 17, 63, 5.3), "kabuli": (364, 19.3, 61, 6), "rajma": (333, 23.6, 60, 0.8), "paneer": (265, 18.3, 1.2, 20.8),
 "smp": (362, 36, 52, 0.8), "mayo": (680, 1, 0.6, 75), "water": (0, 0, 0, 0),
 "masoor": (352, 24.6, 60, 1.1), "pumpkin": (26, 1, 6.5, 0.1), "baingan": (25, 1, 6, 0.2), "spinach": (23, 2.9, 3.6, 0.4),
 "beetroot": (43, 1.6, 10, 0.2), "atta": (340, 12, 72, 2), "hp_paneer": (233, 25, 4, 13), "egg": (143, 12.6, 0.7, 9.5),
 "cornflour": (381, 0.3, 91, 0.1), "besan": (387, 22, 58, 6.7),
}

def per100(parts, cooked):
    tot = [0, 0, 0, 0]
    for ing, g in parts:
        for i, v in enumerate(NUT[ing]):
            tot[i] += v * g / 100
    return dict(kcal=round(tot[0] / cooked * 100), p=round(tot[1] / cooked * 100, 1),
                c=round(tot[2] / cooked * 100, 1), f=round(tot[3] / cooked * 100, 1))

# ---------------------------------------------------------------- booklet recipes (text lives per language in build3/app_build)
# (ingredient, grams as cooked into the batch), cooked weight of the whole batch in g
BOOK = {
 "ch_lemon":    ([("chicken", 750), ("garlic", 24), ("lemon", 30), ("oil", 13.5), ("spice", 6)], 570),
 "ch_tikka":    ([("chicken", 750), ("hung_curd", 150), ("ggpaste", 15), ("spice", 10), ("lemon", 15)], 630),
 "ch_med":      ([("chicken", 750), ("garlic", 20), ("lemon", 30), ("oil", 13.5), ("spice", 8)], 570),
 "ch_paprika":  ([("chicken", 750), ("onion", 100), ("garlic", 20), ("spice", 6), ("tomato_puree", 200), ("oil", 13.5), ("smp", 10)], 910),
 "ch_shawarma": ([("chicken", 750), ("curd", 100), ("garlic", 20), ("lemon", 30), ("spice", 9)], 615),
 "ch_hariyali": ([("chicken", 750), ("coriander", 20), ("mint", 10), ("chilli", 10), ("garlic", 16), ("ginger", 10), ("curd", 100), ("lemon", 15), ("spice", 2.5)], 630),
 "ch_home":     ([("chicken", 750), ("onion", 200), ("tomato", 200), ("ggpaste", 15), ("oil", 13.5), ("spice", 10)], 960),
 "kala_salad":  ([("kala_chana", 150), ("cucumber", 200), ("tomato", 100), ("onion", 60), ("chilli", 5), ("coriander", 5), ("lemon", 30), ("spice", 2.5)], 730),
 "kabuli_salad":([("kabuli", 150), ("cucumber", 200), ("tomato", 100), ("onion", 60), ("capsicum", 60), ("coriander", 5), ("lemon", 30), ("oil", 4.5), ("spice", 1.2)], 785),
 "rajma_salad": ([("rajma", 120), ("cucumber", 200), ("tomato", 100), ("onion", 60), ("coriander", 5), ("lemon", 30), ("spice", 1.2)], 695),
 "coleslaw":    ([("cabbage", 250), ("carrot", 80), ("hung_curd", 100), ("mayo", 14), ("lemon", 15), ("spice", 1.2)], 460),
 "mush_soup":   ([("mushroom", 250), ("onion", 60), ("garlic", 12), ("butter", 5), ("smp", 15)], 630),
 "tom_soup":    ([("tomato", 500), ("onion", 100), ("garlic", 12), ("oil", 4.5), ("smp", 7.5)], 785),
 "broc_soup":   ([("broccoli", 300), ("onion", 60), ("garlic", 8), ("smp", 20)], 712),
 "veg_soup":    ([("carrot", 80), ("beans", 100), ("cabbage", 100), ("tomato", 100), ("garlic", 8)], 967),
}

# ---------------------------------------------------------------- simple dishes: recipes are app-only
ING = {  # name per language
 "rice": ("Chawal", "चावल", "Rice"), "water": ("Paani", "पानी", "Water"), "ghee": ("Ghee", "घी", "Ghee"),
 "jeera": ("Jeera", "जीरा", "Cumin seeds"), "salt": ("Namak", "नमक", "Salt"), "moong": ("Peeli moong dal", "पीली मूंग दाल", "Yellow moong dal"),
 "haldi": ("Haldi", "हल्दी", "Turmeric"), "garlic": ("Lehsun", "लहसुन", "Garlic"), "hing": ("Hing", "हींग", "Hing"),
 "coriander": ("Hara dhaniya", "हरा धनिया", "Coriander leaves"), "cucumber": ("Kheera", "खीरा", "Cucumber"), "tomato": ("Tamatar", "टमाटर", "Tomato"),
 "capsicum": ("Shimla mirch", "शिमला मिर्च", "Capsicum"), "onion": ("Pyaaz", "प्याज़", "Onion"), "lemon": ("Nimbu", "नींबू", "Lemon"),
 "oregano": ("Oregano", "ओरिगैनो", "Oregano"), "pepper": ("Kali mirch", "काली मिर्च", "Black pepper"), "potato": ("Aloo", "आलू", "Potato"),
 "oil": ("Oil", "तेल", "Oil"), "kashmiri": ("Kashmiri mirch", "कश्मीरी मिर्च", "Kashmiri chilli"), "herbs": ("Mixed herbs", "मिक्स्ड हर्ब्स", "Mixed herbs"),
 "sweet_potato": ("Shakarkandi", "शकरकंदी", "Sweet potato"), "chaat": ("Chaat masala", "चाट मसाला", "Chaat masala"),
 "broccoli": ("Broccoli", "ब्रोकली", "Broccoli"), "curd": ("Dahi", "दही", "Curd"), "hung_curd": ("Gaadha dahi", "गाढ़ा दही", "Hung curd"),
 "roast_jeera": ("Bhuna jeera", "भुना जीरा", "Roasted cumin powder"), "carrot": ("Gajar", "गाजर", "Carrot"), "beans": ("Beans", "बीन्स", "Beans"),
 "dalia": ("Dalia", "दलिया", "Dalia (broken wheat)"), "peas": ("Matar", "मटर", "Peas"), "mushroom": ("Mushroom", "मशरूम", "Mushroom"),
 "pasta": ("Pasta (sookha)", "पास्ता (सूखा)", "Pasta (dry)"), "butter": ("Butter", "मक्खन", "Butter"), "paneer": ("Paneer", "पनीर", "Paneer"),
 "chilli": ("Hari mirch", "हरी मिर्च", "Green chilli"), "corn": ("Sweet corn", "स्वीट कॉर्न", "Sweet corn"), "cabbage": ("Patta gobhi", "पत्ता गोभी", "Cabbage"),
 "kabuli": ("Kabuli chana", "काबुली चना", "Kabuli chana (chickpeas)"), "kala_chana": ("Kala chana", "काला चना", "Kala chana (black chickpeas)"),
 "rajma": ("Rajma", "राजमा", "Rajma (kidney beans)"), "masoor": ("Dhuli masoor dal", "धुली मसूर दाल", "Red lentils (masoor)"),
 "pumpkin": ("Kaddu (peela)", "कद्दू (पीला)", "Pumpkin"), "baingan": ("Baingan (bada, bharte wala)", "बैंगन (बड़ा, भरते वाला)", "Brinjal (large, bharta type)"),
 "spinach": ("Palak", "पालक", "Spinach"), "beetroot": ("Chukandar", "चुकंदर", "Beetroot"), "atta": ("Atta", "आटा", "Whole-wheat flour (atta)"),
 "roti": ("Bachi hui roti", "बची हुई रोटी", "Leftover roti"), "chicken": ("Chicken breast", "चिकन ब्रेस्ट", "Chicken breast"),
 "keema": ("Chicken keema (breast ka)", "चिकन कीमा (ब्रेस्ट का)", "Chicken mince (breast)"), "hp_paneer": ("High-protein paneer", "हाई-प्रोटीन पनीर", "High-protein paneer"),
 "egg": ("Anda", "अंडा", "Egg"), "vinegar": ("Sirka", "सिरका", "Vinegar"), "cornflour": ("Cornflour", "कॉर्नफ्लोर", "Cornflour"),
 "mint": ("Pudina", "पुदीना", "Mint"), "chilli_flakes": ("Chilli flakes", "चिली फ्लेक्स", "Chilli flakes"),
 "dill": ("Suva / soya (dill) — chahein to", "सोआ (डिल) — चाहें तो", "Dill (suva) — optional"), "amchur": ("Amchur", "अमचूर", "Amchur (dry mango powder)"),
 "besan": ("Besan", "बेसन", "Besan (gram flour)"), "ggpaste": ("Adrak-lehsun paste", "अदरक-लहसुन पेस्ट", "Ginger-garlic paste"),
 "garam": ("Garam masala", "गरम मसाला", "Garam masala"), "jeera_powder": ("Jeera powder", "जीरा पाउडर", "Cumin powder"),
 "smp": ("Milk powder", "मिल्क पाउडर", "Milk powder"), "tomato_puree": ("Tamatar puree", "टमाटर प्यूरी", "Tomato puree"),
 "olive": ("Olive oil", "ऑलिव ऑयल", "Olive oil"), "lemon_juice": ("Nimbu ka ras", "नींबू का रस", "Lemon juice"),
 "corn_cob": ("Bhutta", "भुट्टा", "Corn on the cob"), "ice_water": ("Barf wala paani", "बर्फ़ वाला पानी", "Ice-cold water"),
}
L3 = ("hl", "hi", "en")
UNIT = {"g": ("g", "ग्राम", "g"), "ml": ("ml", "मि.ली.", "ml"), "l": ("litre", "लीटर", "litre"), "kali": ("kali", "कली", "cloves"),
        "small": ("chhota", "छोटा", "small"), "pinch": ("chutki", "चुटकी", "pinch"), "cup": ("cup", "कप", "cup")}

def qty(q, u, lang):
    i = L3.index(lang)
    if u == "taste":
        return ("swaad anusaar", "स्वाद अनुसार", "to taste")[i]
    if u in ("tsp", "tbsp"):
        if lang != "hi":
            return f"{q} {u}"
        many = q not in ("1", "½", "¼", "1½")
        return f"{q} " + {"tsp": ("छोटे चम्मच" if many else "छोटा चम्मच"), "tbsp": ("बड़े चम्मच" if many else "बड़ा चम्मच")}[u]
    if u == "kali" and lang == "en" and q == "1":
        return "1 clove"
    if u in UNIT:
        return f"{q} {UNIT[u][i]}"
    return q or ""

# kind -> label per language
KIND = {"chicken": ("chicken", "चिकन", "Chicken"), "protein": ("protein side", "प्रोटीन साइड", "Protein side"),
        "dip": ("dip / sauce", "डिप / सॉस", "Dip / sauce"), "soup": ("soup", "सूप", "Soup"), "bread": ("roti / pita", "रोटी / पीटा", "Bread"),
        "grain": ("anaaj", "अनाज", "Grain"), "dal": ("dal", "दाल", "Dal"), "salad": ("salad", "सलाद", "Salad"),
        "veg": ("sabzi", "सब्ज़ी", "Veg"), "curd": ("dahi", "दही", "Curd")}

def S(kind, cooked, ings, hl, hi, en, air=None):
    """ings: (ingredient, qty, unit, grams-in-batch for nutrition)"""
    return dict(kind=kind, cooked=cooked, ings=ings, steps=dict(hl=hl, hi=hi, en=en), air=air)

AIR_AL = ("5 min ubaal → air fryer 200°C · 15–18 min", "5 मिनट उबालें → एयर फ्रायर 200°C · 15–18 मिनट", "Boil 5 min → air fryer 200°C · 15–18 min")
AIR_SK = ("Air fryer 190–200°C · 15–18 min", "एयर फ्रायर 190–200°C · 15–18 मिनट", "Air fryer 190–200°C · 15–18 min")
AIR_GC = ("Air fryer 190°C · 10–12 min", "एयर फ्रायर 190°C · 10–12 मिनट", "Air fryer 190°C · 10–12 min")

SIMPLE = {
 "jeera_rice": S("grain", 600, [("rice", "200", "g", 200), ("water", "400", "ml", 0), ("ghee", "1", "tsp", 4.5), ("jeera", "1", "tsp", 2.5), ("salt", "", "", 0)],
   ["Chawal dho kar 20 min bhigo do.", "Ghee mein jeera chatkao, chawal + 400 ml paani + namak. Cooker 2 seeti / dhak kar 12–15 min."],
   ["चावल धोकर 20 मिनट भिगो दें।", "घी में जीरा चटकाएँ, चावल + 400 मि.ली. पानी + नमक। कुकर में 2 सीटी / ढककर 12–15 मिनट।"],
   ["Wash the rice and soak 20 min.", "Crackle the cumin in ghee, add rice + 400 ml water + salt. Pressure cook 2 whistles / covered 12–15 min."]),
 "rice": S("grain", 600, [("rice", "200", "g", 200), ("water", "400", "ml", 0)],
   ["Chawal dho kar 20 min bhigo do.", "400 ml paani: cooker 2 seeti / dhak kar 12–15 min."],
   ["चावल धोकर 20 मिनट भिगो दें।", "400 मि.ली. पानी: कुकर में 2 सीटी / ढककर 12–15 मिनट।"],
   ["Wash the rice and soak 20 min.", "400 ml water: pressure cook 2 whistles / covered 12–15 min."]),
 "moong_dal": S("dal", 550, [("moong", "150", "g", 150), ("water", "450", "ml", 0), ("haldi", "½", "tsp", 1.2), ("salt", "", "", 0), ("ghee", "1", "tsp", 4.5),
                             ("jeera", "1", "tsp", 2.5), ("garlic", "3", "kali", 12), ("hing", "1", "pinch", 0), ("coriander", "", "taste", 3)],
   ["30 min bhigi dal + 450 ml paani + haldi + namak: cooker 3 seeti. **Bahut gaadhi** rakho.", "Tadka: 1 tsp ghee, jeera, lehsun, hing. Upar dhaniya."],
   ["30 मिनट भीगी दाल + 450 मि.ली. पानी + हल्दी + नमक: कुकर में 3 सीटी। दाल **बहुत गाढ़ी** रखें।", "तड़का: 1 छोटा चम्मच घी, जीरा, लहसुन, हींग। ऊपर हरा धनिया।"],
   ["Dal soaked 30 min + 450 ml water + turmeric + salt: pressure cook 3 whistles. Keep it **very thick**.", "Tadka: 1 tsp ghee, cumin, garlic, hing. Coriander on top."]),
 "greek_salad": S("salad", 850, [("cucumber", "2", "", 400), ("tomato", "2", "", 200), ("capsicum", "1", "", 120), ("onion", "1", "", 100),
                                 ("lemon", "1", "", 30), ("oregano", "½", "tsp", 0.5), ("pepper", "½", "tsp", 1), ("salt", "", "", 0)],
   ["Sab bade tukdon mein kaato.", "Nimbu, oregano, kali mirch, namak — khaane ke time (pehle daaloge to paani chhodega)."],
   ["सब बड़े टुकड़ों में काटें।", "नींबू, ओरिगैनो, काली मिर्च, नमक — खाने के समय डालें (पहले डालने से पानी छोड़ता है)।"],
   ["Cut everything into big chunks.", "Lemon, oregano, pepper, salt — only at eating time (earlier makes it watery)."]),
 "aloo_wedges": S("veg", 375, [("potato", "500", "g", 500), ("cornflour", "1", "tsp", 3), ("oil", "1", "tbsp", 13.5), ("kashmiri", "½", "tsp", 1),
                              ("herbs", "½", "tsp", 0.5), ("chaat", "½", "tsp", 1), ("salt", "", "", 0)],
   ["Chhilke ke saath wedges kaato, 20 min thande paani mein.",
    "**Namak wale ubalte paani mein 5 min** (aadhe pake). Paani nikaal kar 5 min bhaap nikalne do, ek baar hila do — kinare khurdure = zyada crispy.",
    "1 tsp cornflour + oil + masala mein lapeto. **Air fryer 200°C, 15–18 min**, ek layer, beech mein shake. Nikalte hi chaat masala."],
   ["छिलके के साथ वेजेज़ काटें, 20 मिनट ठंडे पानी में।",
    "**नमक वाले उबलते पानी में 5 मिनट** (आधे पके)। पानी निकालकर 5 मिनट भाप निकलने दें, एक बार हिला दें — किनारे खुरदुरे = ज़्यादा क्रिस्पी।",
    "1 छोटा चम्मच कॉर्नफ्लोर + तेल + मसाले में लपेटें। **एयर फ्रायर 200°C, 15–18 मिनट**, एक परत में, बीच में हिलाएँ। निकालते ही चाट मसाला।"],
   ["Cut wedges, skin on; soak 20 min in cold water.",
    "**Boil 5 min in salted water** (half-cooked). Drain, let them steam-dry 5 min, shake once — rough edges = crispier.",
    "Toss with 1 tsp cornflour + oil + spices. **Air fryer 200°C, 15–18 min**, single layer, shake halfway. Chaat masala straight away."], AIR_AL),
 "shakarkandi_wedges": S("veg", 375, [("sweet_potato", "500", "g", 500), ("cornflour", "1", "tsp", 3), ("oil", "1", "tbsp", 13.5), ("chaat", "½", "tsp", 1),
                                     ("pepper", "¼", "tsp", 0.5), ("salt", "", "", 0)],
   ["Chhilke ke saath wedges kaato, kapde se sukha lo (ubaalna nahi).",
    "1 tsp cornflour + oil + masala mein lapeto. **Air fryer 190–200°C, 15–18 min**, ek layer, beech mein shake."],
   ["छिलके के साथ वेजेज़ काटें, कपड़े से सुखा लें (उबालना नहीं)।",
    "1 छोटा चम्मच कॉर्नफ्लोर + तेल + मसाले में लपेटें। **एयर फ्रायर 190–200°C, 15–18 मिनट**, एक परत में, बीच में हिलाएँ।"],
   ["Cut wedges, skin on, and pat dry (no boiling).",
    "Toss with 1 tsp cornflour + oil + spices. **Air fryer 190–200°C, 15–18 min**, single layer, shake halfway."], AIR_SK),
 "garlic_broccoli": S("veg", 290, [("broccoli", "300", "g", 300), ("oil", "1", "tsp", 4.5), ("garlic", "3", "kali", 12), ("pepper", "¼", "tsp", 0.5), ("salt", "", "", 0)],
   ["Chhote tukde, 2 min ubaal kar paani nikaal do.", "1 tsp oil mein lehsun 30 sec, broccoli 2–3 min. Namak, kali mirch — thoda crunchy rakho."],
   ["छोटे टुकड़े, 2 मिनट उबालकर पानी निकाल दें।", "1 छोटा चम्मच तेल में लहसुन 30 सेकंड, ब्रोकली 2–3 मिनट। नमक, काली मिर्च — थोड़ी कुरकुरी रखें।"],
   ["Small florets, boil 2 min and drain.", "Garlic in 1 tsp oil 30 sec, broccoli 2–3 min. Salt, pepper — keep it a little crunchy."]),
 "kheera_raita": S("curd", 400, [("curd", "250", "g", 250), ("cucumber", "1", "", 150), ("roast_jeera", "½", "tsp", 1.2), ("salt", "", "", 0)],
   ["Kheera kaddukas karke paani nichodo.", "Phente hue dahi mein kheera, bhuna jeera, namak."],
   ["खीरा कद्दूकस करके पानी निचोड़ें।", "फेंटे हुए दही में खीरा, भुना जीरा, नमक।"],
   ["Grate the cucumber and squeeze out the water.", "Whisk the curd; add cucumber, roasted cumin, salt."]),
 "mixed_veg": S("veg", 420, [("broccoli", "150", "g", 150), ("carrot", "1", "", 80), ("beans", "100", "g", 100), ("capsicum", "1", "", 120),
                             ("garlic", "3", "kali", 12), ("oil", "1", "tbsp", 13.5), ("pepper", "½", "tsp", 1), ("salt", "", "", 0)],
   ["Sabzi lambi patli kaato.", "Tez aanch: 1 tbsp oil mein lehsun, phir sabzi 5–6 min — crunchy rakho. Namak, kali mirch."],
   ["सब्ज़ी लंबी-पतली काटें।", "तेज़ आँच: 1 बड़ा चम्मच तेल में लहसुन, फिर सब्ज़ी 5–6 मिनट — कुरकुरी रखें। नमक, काली मिर्च।"],
   ["Cut the veg into thin strips.", "High heat: garlic in 1 tbsp oil, then the veg 5–6 min — keep it crunchy. Salt, pepper."]),
 "kheera_salad": S("salad", 410, [("cucumber", "2", "", 400), ("lemon", "", "taste", 15), ("pepper", "¼", "tsp", 0.5), ("salt", "", "", 0)],
   ["Kheera gol kaato. Nimbu, kali mirch, namak khaane ke time."],
   ["खीरा गोल काटें। नींबू, काली मिर्च, नमक खाने के समय।"],
   ["Slice the cucumber into rounds. Lemon, pepper, salt at eating time."]),
 "veg_dalia": S("grain", 660, [("dalia", "150", "g", 150), ("carrot", "1", "", 80), ("peas", "50", "g", 50), ("onion", "1", "", 100), ("oil", "1", "tsp", 4.5),
                               ("jeera", "½", "tsp", 1.2), ("haldi", "¼", "tsp", 0.6), ("water", "600", "ml", 0), ("salt", "", "", 0)],
   ["1 tsp oil mein jeera, pyaaz 2 min, gajar-matar, phir dalia 2 min bhuno.", "600 ml paani, haldi, namak: cooker 3 seeti. Khila-khila rakho."],
   ["1 छोटा चम्मच तेल में जीरा, प्याज़ 2 मिनट, गाजर-मटर, फिर दलिया 2 मिनट भूनें।", "600 मि.ली. पानी, हल्दी, नमक: कुकर में 3 सीटी। खिला-खिला रखें।"],
   ["Cumin in 1 tsp oil, onion 2 min, carrot + peas, then roast the dalia 2 min.", "600 ml water, turmeric, salt: pressure cook 3 whistles. Keep it fluffy."]),
 "mush_capsicum": S("veg", 250, [("mushroom", "200", "g", 200), ("capsicum", "1", "", 120), ("garlic", "2", "kali", 8), ("oil", "1", "tsp", 4.5),
                                 ("pepper", "½", "tsp", 1), ("salt", "", "", 0)],
   ["Tez aanch: 1 tsp oil mein lehsun, mushroom 3–4 min (paani sookhne do), phir shimla mirch 2 min. Namak, kali mirch."],
   ["तेज़ आँच: 1 छोटा चम्मच तेल में लहसुन, मशरूम 3–4 मिनट (पानी सूखने दें), फिर शिमला मिर्च 2 मिनट। नमक, काली मिर्च।"],
   ["High heat: garlic in 1 tsp oil, mushroom 3–4 min (let the water dry), then capsicum 2 min. Salt, pepper."]),
 "pasta": S("grain", 450, [("pasta", "180", "g", 180), ("water", "1.5", "l", 0), ("salt", "1", "tsp", 0)],
   ["Ubalte namak wale paani mein pasta 8–10 min. Paani nikaal do.", "Chicken curry ki gravy mein milao."],
   ["उबलते नमक वाले पानी में पास्ता 8–10 मिनट। पानी निकाल दें।", "चिकन करी की ग्रेवी में मिलाएँ।"],
   ["Boil the pasta in salted water 8–10 min. Drain.", "Mix into the chicken curry gravy."]),
 "beans": S("veg", 250, [("beans", "250", "g", 250), ("butter", "1", "tsp", 5), ("garlic", "2", "kali", 8), ("pepper", "¼", "tsp", 0.5), ("salt", "", "", 0)],
   ["Beans 2 inch tukde, 4–5 min ubaal / steam.", "1 tsp butter mein lehsun, beans 1–2 min. Namak, kali mirch."],
   ["बीन्स 2 इंच के टुकड़े, 4–5 मिनट उबालें / भाप दें।", "1 छोटा चम्मच मक्खन में लहसुन, बीन्स 1–2 मिनट। नमक, काली मिर्च।"],
   ["Cut the beans into 2-inch pieces; boil / steam 4–5 min.", "Garlic in 1 tsp butter, beans 1–2 min. Salt, pepper."]),
 "paneer_bhurji": S("veg", 360, [("paneer", "200", "g", 200), ("onion", "1", "", 100), ("tomato", "1", "", 100), ("chilli", "1", "", 5), ("oil", "1", "tsp", 4.5),
                                 ("jeera", "½", "tsp", 1.2), ("haldi", "¼", "tsp", 0.6), ("coriander", "2", "tbsp", 5), ("salt", "", "", 0)],
   ["1 tsp oil mein jeera, pyaaz 2 min, tamatar + hari mirch + haldi 3 min.", "Paneer haath se masal kar 2 min. Namak, dhaniya. Zyada mat pakao (sakht ho jaata hai)."],
   ["1 छोटा चम्मच तेल में जीरा, प्याज़ 2 मिनट, टमाटर + हरी मिर्च + हल्दी 3 मिनट।", "पनीर हाथ से मसलकर 2 मिनट। नमक, धनिया। ज़्यादा न पकाएँ (सख़्त हो जाता है)।"],
   ["Cumin in 1 tsp oil, onion 2 min, tomato + green chilli + turmeric 3 min.", "Crumble in the paneer, 2 min. Salt, coriander. Don't overcook (it turns rubbery)."]),
 "roast_gajar_capsicum": S("veg", 300, [("carrot", "2", "", 160), ("capsicum", "2", "", 240), ("oil", "1", "tsp", 4.5), ("herbs", "½", "tsp", 0.5), ("salt", "", "", 0)],
   ["Mote tukde kaato. Oil + herbs + namak mein lapeto. **Air fryer 190°C, 10–12 min.**"],
   ["मोटे टुकड़े काटें। तेल + हर्ब्स + नमक में लपेटें। **एयर फ्रायर 190°C, 10–12 मिनट।**"],
   ["Cut into chunky pieces. Toss in oil + herbs + salt. **Air fryer 190°C, 10–12 min.**"], AIR_GC),
 "garlic_dahi": S("curd", 214, [("hung_curd", "200", "g", 200), ("garlic", "1", "kali", 4), ("lemon", "", "taste", 10), ("salt", "", "", 0)],
   ["Gaadhe dahi mein 1 kali lehsun kaddukas, nimbu, namak. Phent kar smooth karo."],
   ["गाढ़े दही में 1 कली लहसुन कद्दूकस, नींबू, नमक। फेंटकर स्मूद करें।"],
   ["Grate 1 garlic clove into the hung curd; add lemon and salt. Whisk smooth."]),
 "chatpata_corn": S("salad", 480, [("corn", "300", "g", 300), ("onion", "1", "small", 60), ("tomato", "1", "", 100), ("lemon", "½", "", 15),
                                   ("chaat", "½", "tsp", 1.2), ("coriander", "2", "tbsp", 5), ("salt", "", "", 0)],
   ["Corn 5 min ubaal kar paani nikaal do.", "Barik pyaaz, tamatar, dhaniya, nimbu, chaat masala, namak milao."],
   ["कॉर्न 5 मिनट उबालकर पानी निकाल दें।", "बारीक प्याज़, टमाटर, धनिया, नींबू, चाट मसाला, नमक मिलाएँ।"],
   ["Boil the corn 5 min and drain.", "Mix in finely chopped onion, tomato, coriander, lemon, chaat masala, salt."]),
 "green_salad": S("salad", 495, [("cabbage", "100", "g", 100), ("cucumber", "1", "", 200), ("tomato", "1", "", 100), ("carrot", "1", "", 80),
                                 ("lemon", "", "taste", 15), ("salt", "", "", 0)],
   ["Sab patla kaato. Nimbu, namak khaane ke time."],
   ["सब पतला काटें। नींबू, नमक खाने के समय।"],
   ["Slice everything thin. Lemon and salt at eating time."]),
 "garlic_mushroom": S("veg", 190, [("mushroom", "250", "g", 250), ("butter", "1", "tsp", 5), ("garlic", "4", "kali", 16), ("pepper", "½", "tsp", 1),
                                   ("coriander", "1", "tbsp", 3), ("salt", "", "", 0)],
   ["Tez aanch: 1 tsp butter mein lehsun 30 sec, mushroom 5–6 min jab tak paani sookh jaaye.", "Namak, kali mirch, dhaniya."],
   ["तेज़ आँच: 1 छोटा चम्मच मक्खन में लहसुन 30 सेकंड, मशरूम 5–6 मिनट जब तक पानी सूख जाए।", "नमक, काली मिर्च, धनिया।"],
   ["High heat: garlic in 1 tsp butter 30 sec, mushroom 5–6 min until the water dries.", "Salt, pepper, coriander."]),
 "kheera_tamatar_salad": S("salad", 715, [("cucumber", "2", "", 400), ("tomato", "2", "", 200), ("onion", "1", "", 100), ("lemon", "", "taste", 15),
                                          ("chaat", "½", "tsp", 1.2), ("salt", "", "", 0)],
   ["Gol kaato. Nimbu, chaat masala, namak khaane ke time."],
   ["गोल काटें। नींबू, चाट मसाला, नमक खाने के समय।"],
   ["Slice into rounds. Lemon, chaat masala, salt at eating time."]),
 "paneer_salad": S("salad", 470, [("paneer", "150", "g", 150), ("oil", "½", "tsp", 2.2), ("cucumber", "1", "", 200), ("tomato", "1", "", 100),
                                  ("lemon", "", "taste", 15), ("pepper", "½", "tsp", 1), ("chaat", "½", "tsp", 1.2), ("salt", "", "", 0)],
   ["Paneer cubes ½ tsp oil mein 2 min sekh lo.", "Kheera, tamatar cubes ke saath. Nimbu, kali mirch, chaat masala, namak."],
   ["पनीर के टुकड़े ½ छोटा चम्मच तेल में 2 मिनट सेंक लें।", "खीरा, टमाटर के टुकड़ों के साथ। नींबू, काली मिर्च, चाट मसाला, नमक।"],
   ["Sear the paneer cubes in ½ tsp oil, 2 min.", "Toss with cucumber and tomato cubes. Lemon, pepper, chaat masala, salt."]),
}
# ingredient keys used only for display map to a nutrition key
NUT_KEY = {"keema": "chicken", "olive": "oil", "lemon_juice": "lemon", "corn_cob": "corn", "vinegar": "water", "ice_water": "water",
           "jeera_powder": "spice", "chilli_flakes": "spice", "dill": "coriander", "amchur": "spice", "garam": "spice", "roti": "atta",
           "jeera": "spice", "haldi": "spice", "hing": "spice", "oregano": "spice", "pepper": "spice", "kashmiri": "spice", "herbs": "spice",
           "chaat": "spice", "roast_jeera": "spice", "salt": "water"}

def simple_nutrition(key):
    s = SIMPLE[key]
    return per100([(NUT_KEY.get(i, i), g) for i, _, _, g in s["ings"] if g], s["cooked"])

def simple_recipe(key, lang):
    s, i = SIMPLE[key], L3.index(lang)
    return dict(kind=KIND[s["kind"]][i], air=(s["air"][i] if s["air"] else ""),
                ings=[[ING[n][i], qty(q, u, lang)] for n, q, u, _ in s["ings"]], steps=s["steps"][lang])

# ---------------------------------------------------------------- menu positions -> dish ids (same order in every language)
DAY_IDS = [
 ["ch_lemon", "jeera_rice", "moong_dal", "greek_salad", "aloo_wedges", "mush_soup", "garlic_broccoli"],
 ["ch_tikka", "rice", "kala_salad", "kheera_raita", "shakarkandi_wedges", "mixed_veg", "kheera_salad"],
 ["ch_med", "veg_dalia", "kabuli_salad", "aloo_wedges", "tom_soup", "mush_capsicum"],
 ["ch_paprika", "pasta", "beans", "coleslaw", "rice", "paneer_bhurji", "roast_gajar_capsicum"],
 ["ch_shawarma", "rice", "kala_salad", "garlic_dahi", "shakarkandi_wedges", "broc_soup", "kheera_salad"],
 ["ch_hariyali", "aloo_wedges", "chatpata_corn", "green_salad", "rice", "rajma_salad", "garlic_mushroom"],
 ["ch_home", "jeera_rice", "moong_dal", "kheera_tamatar_salad", "shakarkandi_wedges", "veg_soup", "paneer_salad"],
]

def nutrition(key):
    if key in BOOK:
        parts, cooked = BOOK[key]
        return per100(parts, cooked)
    return simple_nutrition(key)

# ---------------------------------------------------------------- tracker-only foods (per piece / serving)
FIXED = [
 # id, names (hl, hi, en), unit names, grams per unit, kcal, p, c, f per unit
 ("oats", ("Overnight oats (mera bowl)", "ओवरनाइट ओट्स (मेरा बाउल)", "Overnight oats (my bowl)"), ("bowl", "बाउल", "bowl"), 300, 332, 16.5, 41.8, 11.9),
 ("yeast", ("Yeast protein (1 scoop)", "यीस्ट प्रोटीन (1 स्कूप)", "Yeast protein (1 scoop)"), ("scoop", "स्कूप", "scoop"), 30, 115, 24, 2, 1.5),
 ("egg", ("Ubla anda", "उबला अंडा", "Boiled egg"), ("anda", "अंडा", "egg"), 50, 70, 6, 0.4, 4.8),
]
FIXED_MEAL = {"oats": "b", "yeast": "w", "egg": "s"}

if __name__ == "__main__":
    for d in DAY_IDS:
        print(" | ".join(f"{k}:{nutrition(k)['kcal']}/{nutrition(k)['p']}" for k in d))

# ---------------------------------------------------------------- my planned portions (grams, or pieces for staples)
# meals: b breakfast · l lunch · w post-workout · s snack · d dinner. Lunch/dinner follow the menu; carbs per the diet plate.
STAPLES = {"b": [("oats", 1)], "w": [("yeast", 1)], "s": [("egg", 2)]}
PLAN_LD = [
 ([("ch_lemon", 100), ("jeera_rice", 110), ("moong_dal", 150), ("greek_salad", 150)],
  [("mush_soup", 250), ("ch_lemon", 100), ("aloo_wedges", 75), ("garlic_broccoli", 100)]),
 ([("ch_tikka", 120), ("rice", 110), ("kala_salad", 150), ("kheera_raita", 100)],
  [("ch_tikka", 100), ("shakarkandi_wedges", 100), ("mixed_veg", 100), ("kheera_salad", 150)]),
 ([("ch_med", 120), ("veg_dalia", 110), ("kabuli_salad", 150)],
  [("tom_soup", 250), ("ch_med", 100), ("aloo_wedges", 100), ("mush_capsicum", 100)]),
 ([("ch_paprika", 150), ("pasta", 120), ("beans", 100), ("coleslaw", 100)],
  [("ch_paprika", 150), ("rice", 75), ("paneer_bhurji", 80), ("roast_gajar_capsicum", 100)]),
 ([("ch_shawarma", 120), ("rice", 110), ("kala_salad", 150), ("garlic_dahi", 100)],
  [("broc_soup", 250), ("ch_shawarma", 100), ("shakarkandi_wedges", 75), ("kheera_salad", 150)]),
 ([("ch_hariyali", 120), ("aloo_wedges", 120), ("chatpata_corn", 100), ("green_salad", 150)],
  [("ch_hariyali", 120), ("rice", 100), ("rajma_salad", 150), ("garlic_mushroom", 100)]),
 ([("ch_home", 150), ("jeera_rice", 110), ("moong_dal", 150), ("kheera_tamatar_salad", 150)],
  [("veg_soup", 250), ("ch_home", 150), ("shakarkandi_wedges", 75), ("paneer_salad", 100)]),
]
def plan_for(day):
    l, d = PLAN_LD[day]
    return {"b": STAPLES["b"], "l": l, "w": STAPLES["w"], "s": STAPLES["s"], "d": d}

def plan_totals(day):
    fx = {f[0]: f for f in FIXED}; k = p = 0
    for items in plan_for(day).values():
        for fid, q in items:
            if fid in fx: k += fx[fid][4] * q; p += fx[fid][5] * q
            else: n = nutrition(fid); k += n["kcal"] * q / 100; p += n["p"] * q / 100
    return round(k), round(p, 1)
