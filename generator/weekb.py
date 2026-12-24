"""Week B — international week (Greek, Mexican, Peri-peri, Italian, Middle Eastern, Continental, Turkish).
Alternates with Week A (the Indian week in build3.py). Language-neutral data: ingredient ids + quantities,
steps in Hinglish / Hindi / English. Nutrition and the shopping list are computed from the same data."""
import importlib.util, pathlib
_spec = importlib.util.spec_from_file_location("foods", pathlib.Path(__file__).parent / "foods.py")
F = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(F)
L3 = F.L3  # ("hl", "hi", "en")

CH = ("Air fryer 190°C · 10–12 min", "एयर फ्रायर 190°C · 10–12 मिनट", "Air fryer 190°C · 10–12 min")

def B(names, kind, cooked, ings, hl, hi, en, air=None, book=True):
    """ings: (ingredient id, qty shown, unit, grams in the batch for nutrition)"""
    return dict(names=names, kind=kind, cooked=cooked, ings=ings, steps=dict(hl=hl, hi=hi, en=en), air=air, book=book)

SALT = ("salt", "", "", 0)
DISHES = {
 # ------------------------------------------------------------------ Monday · Greek
 "b_souvlaki": B(("Greek Chicken Souvlaki", "ग्रीक चिकन सुवलाकी", "Greek Chicken Souvlaki"), "chicken", 600,
   [("chicken", "750", "g", 750), ("hung_curd", "100", "g", 100), ("garlic", "6", "kali", 24), ("lemon_juice", "3", "tbsp", 45),
    ("olive", "1", "tbsp", 13.5), ("oregano", "2", "tsp", 2), ("pepper", "1", "tsp", 2.5), SALT],
   [], [], [], CH),
 "b_hummus": B(("Chole Hummus", "छोले का हमस", "Chickpea Hummus"), "protein", 515,
   [("kabuli", "150", "g", 150), ("hung_curd", "3", "tbsp", 45), ("olive", "1", "tbsp", 13.5), ("lemon_juice", "2", "tbsp", 30),
    ("garlic", "2", "kali", 8), ("roast_jeera", "½", "tsp", 1.2), ("ice_water", "4–6", "tbsp", 0), SALT],
   ["Bhige chane cooker mein 7–8 seeti — **bilkul gale hue**.",
    "Garam chane + lehsun + nimbu + dahi + jeera + namak blend karo; barf wala paani daal kar **ekdum smooth**.",
    "Upar thoda olive oil + Kashmiri mirch. Til / tahini nahi chahiye."],
   ["भीगे चने कुकर में 7–8 सीटी — **बिल्कुल गले हुए**।",
    "गरम चने + लहसुन + नींबू + दही + जीरा + नमक ब्लेंड करें; बर्फ़ वाला पानी डालकर **एकदम स्मूद**।",
    "ऊपर थोड़ा ऑलिव ऑयल + कश्मीरी मिर्च। तिल / ताहिनी की ज़रूरत नहीं।"],
   ["Soaked chickpeas: pressure cook 7–8 whistles — **completely soft**.",
    "Blend the hot chickpeas with garlic, lemon, curd, cumin and salt; add ice water until **perfectly smooth**.",
    "A little olive oil and Kashmiri chilli on top. No sesame / tahini needed."]),
 "b_tabbouleh": B(("Dalia Tabbouleh", "दलिया तबूले", "Dalia Tabbouleh"), "salad", 890,
   [("dalia", "100", "g", 100), ("tomato", "2", "", 200), ("cucumber", "1", "", 200), ("onion", "1", "small", 60), ("coriander", "1", "cup", 40),
    ("mint", "½", "cup", 15), ("lemon_juice", "4", "tbsp", 60), ("olive", "1", "tbsp", 13.5), ("pepper", "½", "tsp", 1), SALT],
   ["Dalia 2 cup paani mein 8–10 min (ya cooker 2 seeti). Phaila kar thanda karo.",
    "Sabzi aur dhaniya-pudina **bahut barik** kaato. Dalia mein nimbu, olive oil, namak, kali mirch ke saath milao."],
   ["दलिया 2 कप पानी में 8–10 मिनट (या कुकर में 2 सीटी)। फैलाकर ठंडा करें।",
    "सब्ज़ियाँ और धनिया-पुदीना **बहुत बारीक** काटें। दलिये में नींबू, ऑलिव ऑयल, नमक, काली मिर्च के साथ मिलाएँ।"],
   ["Cook the dalia in 2 cups of water 8–10 min (or 2 whistles). Spread out to cool.",
    "Chop the veg, coriander and mint **very fine**. Mix into the dalia with lemon, olive oil, salt and pepper."]),
 "b_tzatziki": B(("Tzatziki", "त्ज़ात्ज़ीकी (खीरे वाला दही)", "Tzatziki"), "dip", 425,
   [("hung_curd", "250", "g", 250), ("cucumber", "1", "", 150), ("garlic", "1", "kali", 4), ("dill", "1", "tbsp", 3), ("mint", "1", "tbsp", 3),
    ("lemon_juice", "1", "tbsp", 15), ("olive", "1", "tsp", 4.5), ("pepper", "¼", "tsp", 0.5), SALT],
   ["Kheera kaddukas karke **poora paani nichodo**.",
    "Gaadhe dahi mein kheera, kaddukas lehsun, suva / pudina, nimbu, namak, kali mirch. Upar 1 tsp olive oil."],
   ["खीरा कद्दूकस करके **पूरा पानी निचोड़ें**।",
    "गाढ़े दही में खीरा, कद्दूकस लहसुन, सोआ / पुदीना, नींबू, नमक, काली मिर्च। ऊपर 1 छोटा चम्मच ऑलिव ऑयल।"],
   ["Grate the cucumber and **squeeze out all the water**.",
    "Mix into the hung curd with grated garlic, dill / mint, lemon, salt and pepper. 1 tsp olive oil on top."]),
 "b_roast_veg": B(("Roasted Mediterranean Veg", "रोस्टेड मेडिटेरेनियन सब्ज़ी", "Roasted Mediterranean Veg"), "veg", 460,
   [("capsicum", "2", "", 240), ("onion", "1", "", 100), ("carrot", "1", "", 80), ("mushroom", "150", "g", 150), ("olive", "1", "tsp", 4.5),
    ("oregano", "½", "tsp", 0.5), ("pepper", "¼", "tsp", 0.5), SALT],
   ["Bade tukde, oil + oregano + namak + kali mirch mein lapeto. **Air fryer 190°C, 12–14 min**, beech mein shake."],
   ["बड़े टुकड़े, तेल + ओरिगैनो + नमक + काली मिर्च में लपेटें। **एयर फ्रायर 190°C, 12–14 मिनट**, बीच में हिलाएँ।"],
   ["Big chunks, tossed in oil, oregano, salt and pepper. **Air fryer 190°C, 12–14 min**, shake halfway."],
   ("Air fryer 190°C · 12–14 min", "एयर फ्रायर 190°C · 12–14 मिनट", "Air fryer 190°C · 12–14 min")),
 "b_lentil_soup": B(("Masoor Lentil Soup", "मसूर दाल सूप", "Red Lentil Soup"), "soup", 1150,
   [("masoor", "100", "g", 100), ("onion", "1", "", 100), ("tomato", "1", "", 100), ("carrot", "1", "", 80), ("garlic", "3", "kali", 12),
    ("jeera", "1", "tsp", 2.5), ("haldi", "½", "tsp", 1.2), ("oil", "1", "tsp", 4.5), ("water", "900", "ml", 0), ("lemon_juice", "", "taste", 15), SALT],
   ["1 tsp oil mein jeera, pyaaz-lehsun 2 min, tamatar-gajar 2 min.",
    "Dhuli masoor + haldi + 900 ml paani: cooker 2 seeti. Blend karo. Namak, upar nimbu."],
   ["1 छोटा चम्मच तेल में जीरा, प्याज़-लहसुन 2 मिनट, टमाटर-गाजर 2 मिनट।",
    "धुली मसूर + हल्दी + 900 मि.ली. पानी: कुकर में 2 सीटी। ब्लेंड करें। नमक, ऊपर नींबू।"],
   ["Cumin in 1 tsp oil, onion-garlic 2 min, tomato and carrot 2 min.",
    "Add the masoor, turmeric and 900 ml water: 2 whistles. Blend. Salt, lemon on top."]),
 # ------------------------------------------------------------------ Tuesday · Mexican
 "b_fajita": B(("Mexican Chicken Fajita", "मेक्सिकन चिकन फ़ाहीटा", "Mexican Chicken Fajita"), "chicken", 800,
   [("chicken", "750", "g", 750), ("capsicum", "2", "", 240), ("onion", "1", "", 100), ("garlic", "4", "kali", 16), ("kashmiri", "2", "tsp", 5),
    ("jeera_powder", "1", "tsp", 2.5), ("oregano", "1", "tsp", 1), ("lemon_juice", "2", "tbsp", 30), ("oil", "1", "tbsp", 13.5), SALT],
   ["Chicken lambi strips. Masala + aadha oil lagao, 30 min.",
    "Shimla mirch-pyaaz strips baaki oil mein lapet kar **air fryer 190°C, 8 min**. Chicken ke saath milao, upar nimbu."],
   ["चिकन की लंबी पट्टियाँ। मसाला + आधा तेल लगाएँ, 30 मिनट।",
    "शिमला मिर्च-प्याज़ की पट्टियाँ बाकी तेल में लपेटकर **एयर फ्रायर 190°C, 8 मिनट**। चिकन के साथ मिलाएँ, ऊपर नींबू।"],
   ["Cut the chicken into long strips. Spices + half the oil, 30 min.",
    "Capsicum and onion strips in the rest of the oil, **air fryer 190°C, 8 min**. Mix with the chicken, lemon on top."], CH),
 "b_mex_rice": B(("Mexican Rice", "मेक्सिकन राइस", "Mexican Rice"), "grain", 680,
   [("rice", "200", "g", 200), ("tomato_puree", "100", "g", 100), ("onion", "1", "small", 60), ("garlic", "2", "kali", 8), ("jeera", "½", "tsp", 1.2),
    ("kashmiri", "½", "tsp", 1), ("oil", "1", "tsp", 4.5), ("water", "380", "ml", 0), SALT],
   ["Chawal 20 min bhigo do.",
    "1 tsp oil mein jeera, pyaaz-lehsun, tamatar puree + mirch 2 min. Chawal + 380 ml paani + namak: cooker 2 seeti."],
   ["चावल 20 मिनट भिगो दें।",
    "1 छोटा चम्मच तेल में जीरा, प्याज़-लहसुन, टमाटर प्यूरी + मिर्च 2 मिनट। चावल + 380 मि.ली. पानी + नमक: कुकर में 2 सीटी।"],
   ["Soak the rice 20 min.",
    "Cumin in 1 tsp oil, onion-garlic, tomato puree + chilli 2 min. Rice + 380 ml water + salt: 2 whistles."], book=False),
 "b_mex_rajma": B(("Mexican Rajma (beans)", "मेक्सिकन राजमा", "Mexican Beans (rajma)"), "protein", 500,
   [("rajma", "120", "g", 120), ("onion", "1", "", 100), ("tomato", "1", "", 100), ("garlic", "3", "kali", 12), ("jeera_powder", "1", "tsp", 2.5),
    ("kashmiri", "1", "tsp", 2.5), ("oregano", "½", "tsp", 0.5), ("oil", "1", "tsp", 4.5), SALT],
   ["Bhige rajma cooker 6–8 seeti — **bilkul naram**.",
    "1 tsp oil mein pyaaz-lehsun, tamatar, jeera powder, mirch, oregano. Rajma daal kar 5 min, thoda masal do — **sookha rakho, gravy nahi**."],
   ["भीगा राजमा कुकर में 6–8 सीटी — **बिल्कुल नरम**।",
    "1 छोटा चम्मच तेल में प्याज़-लहसुन, टमाटर, जीरा पाउडर, मिर्च, ओरिगैनो। राजमा डालकर 5 मिनट, थोड़ा मसल दें — **सूखा रखें, ग्रेवी नहीं**।"],
   ["Soaked rajma: 6–8 whistles — **fully soft**.",
    "Onion-garlic in 1 tsp oil, tomato, cumin powder, chilli, oregano. Add the rajma, 5 min, mash a little — **keep it dry, no gravy**."]),
 "b_corn_salsa": B(("Corn Salsa", "कॉर्न सालसा", "Corn Salsa"), "salad", 450,
   [("corn", "200", "g", 200), ("onion", "½", "", 50), ("tomato", "1", "", 100), ("capsicum", "½", "", 60), ("coriander", "2", "tbsp", 5),
    ("chilli", "1", "", 5), ("lemon_juice", "2", "tbsp", 30), SALT],
   ["Corn 5 min ubaal kar paani nikaal do. Sab barik kaat kar nimbu, namak ke saath milao."],
   ["कॉर्न 5 मिनट उबालकर पानी निकाल दें। सब बारीक काटकर नींबू, नमक के साथ मिलाएँ।"],
   ["Boil the corn 5 min and drain. Chop everything fine; mix with lemon and salt."]),
 "b_salsa": B(("Tomato Salsa", "टमाटर सालसा", "Tomato Salsa"), "salad", 440,
   [("tomato", "3", "", 300), ("onion", "1", "", 100), ("chilli", "1", "", 5), ("coriander", "3", "tbsp", 8), ("lemon_juice", "2", "tbsp", 30), SALT],
   ["Tamatar (beej nikaal kar), pyaaz, hari mirch, dhaniya — **bahut barik**. Nimbu, namak."],
   ["टमाटर (बीज निकालकर), प्याज़, हरी मिर्च, धनिया — **बहुत बारीक**। नींबू, नमक।"],
   ["Tomato (seeds out), onion, green chilli, coriander — **very fine**. Lemon, salt."]),
 "b_paneer_cubes": B(("Masala Paneer Cubes", "मसाला पनीर क्यूब्स", "Spiced Paneer Cubes"), "protein", 190,
   [("hp_paneer", "200", "g", 200), ("kashmiri", "½", "tsp", 1), ("jeera_powder", "½", "tsp", 1.2), ("oil", "½", "tsp", 2.2), SALT],
   ["Cubes ko masala + oil mein lapeto. **Air fryer 180°C, 6–8 min** (ya tawe par 2–3 min)."],
   ["टुकड़ों को मसाले + तेल में लपेटें। **एयर फ्रायर 180°C, 6–8 मिनट** (या तवे पर 2–3 मिनट)।"],
   ["Toss the cubes in the spices and oil. **Air fryer 180°C, 6–8 min** (or 2–3 min on the tawa)."],
   ("Air fryer 180°C · 6–8 min", "एयर फ्रायर 180°C · 6–8 मिनट", "Air fryer 180°C · 6–8 min")),
 # ------------------------------------------------------------------ Wednesday · Peri-peri
 "b_periperi": B(("Peri-Peri Chicken", "पेरी-पेरी चिकन", "Peri-Peri Chicken"), "chicken", 600,
   [("chicken", "750", "g", 750), ("kashmiri", "2", "tsp", 5), ("chilli_flakes", "1", "tsp", 1.5), ("garlic", "6", "kali", 24), ("onion", "½", "", 50),
    ("lemon_juice", "2", "tbsp", 30), ("vinegar", "1", "tbsp", 15), ("oregano", "1", "tsp", 1), ("oil", "1", "tbsp", 13.5), SALT],
   ["Pyaaz, lehsun, mirch, sirka, nimbu, oil, oregano, namak — **mixie mein paste**. Chicken par lagao, 1 ghanta fridge."],
   ["प्याज़, लहसुन, मिर्च, सिरका, नींबू, तेल, ओरिगैनो, नमक — **मिक्सी में पेस्ट**। चिकन पर लगाएँ, 1 घंटा फ्रिज में।"],
   ["Onion, garlic, chilli, vinegar, lemon, oil, oregano, salt — **blend to a paste**. Coat the chicken, 1 hour in the fridge."], CH),
 "b_wedges_pp": B(("Peri-Peri Potato Wedges", "पेरी-पेरी आलू वेजेज़", "Peri-Peri Potato Wedges"), "veg", 380,
   [("potato", "500", "g", 500), ("cornflour", "1", "tsp", 3), ("oil", "1", "tbsp", 13.5), ("kashmiri", "1", "tsp", 2.5), ("chilli_flakes", "½", "tsp", 0.8),
    ("oregano", "½", "tsp", 0.5), ("amchur", "½", "tsp", 1), ("garlic", "2", "kali", 8), SALT],
   ["Wedges kaat kar 20 min thande paani mein. Phir **namak wale ubalte paani mein 5 min**.",
    "Paani nikaal kar 5 min bhaap nikalne do, ek baar hila do (kinare khurdure = crispy).",
    "Cornflour + oil + masala mein lapeto. **Air fryer 200°C, 15–18 min**, ek layer, beech mein shake. Nikalte hi thoda aur masala."],
   ["वेजेज़ काटकर 20 मिनट ठंडे पानी में। फिर **नमक वाले उबलते पानी में 5 मिनट**।",
    "पानी निकालकर 5 मिनट भाप निकलने दें, एक बार हिला दें (किनारे खुरदुरे = क्रिस्पी)।",
    "कॉर्नफ्लोर + तेल + मसाले में लपेटें। **एयर फ्रायर 200°C, 15–18 मिनट**, एक परत में, बीच में हिलाएँ। निकालते ही थोड़ा और मसाला।"],
   ["Cut wedges; 20 min in cold water. Then **5 min in boiling salted water**.",
    "Drain, steam-dry 5 min, shake once (rough edges = crispy).",
    "Toss in cornflour, oil and spices. **Air fryer 200°C, 15–18 min**, single layer, shake halfway. More spice straight away."],
   ("5 min ubaal → air fryer 200°C · 15–18 min", "5 मिनट उबालें → एयर फ्रायर 200°C · 15–18 मिनट", "Boil 5 min → air fryer 200°C · 15–18 min")),
 "b_kala_hummus": B(("Kala Chana Hummus", "काले चने का हमस", "Black Chickpea Hummus"), "protein", 500,
   [("kala_chana", "150", "g", 150), ("hung_curd", "3", "tbsp", 45), ("olive", "1", "tbsp", 13.5), ("lemon_juice", "2", "tbsp", 30),
    ("garlic", "2", "kali", 8), ("roast_jeera", "½", "tsp", 1.2), ("chaat", "½", "tsp", 1.2), ("ice_water", "6", "tbsp", 0), SALT],
   ["Bhige kala chana cooker 8–10 seeti — **bahut naram** (chhilka hai, isliye zyada pakao).",
    "Garam chane + lehsun + nimbu + dahi + jeera + chaat masala + namak; barf wala paani daal kar smooth blend."],
   ["भीगे काले चने कुकर में 8–10 सीटी — **बहुत नरम** (छिलका है, इसलिए ज़्यादा पकाएँ)।",
    "गरम चने + लहसुन + नींबू + दही + जीरा + चाट मसाला + नमक; बर्फ़ वाला पानी डालकर स्मूद ब्लेंड।"],
   ["Soaked kala chana: 8–10 whistles — **very soft** (the skin needs longer).",
    "Blend hot with garlic, lemon, curd, cumin, chaat masala and salt; add ice water until smooth."]),
 "b_ranch": B(("Ranch Dip (hung curd)", "रैंच डिप (गाढ़ा दही)", "Ranch Dip (hung curd)"), "dip", 245,
   [("hung_curd", "200", "g", 200), ("garlic", "1", "kali", 4), ("onion", "2", "tbsp", 20), ("lemon_juice", "1", "tbsp", 15), ("herbs", "½", "tsp", 0.5),
    ("dill", "1", "tbsp", 3), ("pepper", "½", "tsp", 1), ("water", "2–3", "tbsp", 0), SALT],
   ["Gaadhe dahi mein kaddukas lehsun-pyaaz, nimbu, herbs, suva, kali mirch, namak. Thoda paani daal kar **dip jaisa gaadha** rakho. 30 min fridge."],
   ["गाढ़े दही में कद्दूकस लहसुन-प्याज़, नींबू, हर्ब्स, सोआ, काली मिर्च, नमक। थोड़ा पानी डालकर **डिप जैसा गाढ़ा** रखें। 30 मिनट फ्रिज में।"],
   ["Into the hung curd: grated garlic and onion, lemon, herbs, dill, pepper, salt. A little water — keep it **thick like a dip**. 30 min in the fridge."]),
 "b_grill_corn": B(("Grilled Bhutta", "ग्रिल्ड भुट्टा", "Grilled Corn on the Cob"), "veg", 290,
   [("corn_cob", "3", "", 300), ("butter", "1", "tsp", 5), ("lemon", "", "taste", 15), ("chaat", "½", "tsp", 1.2), ("kashmiri", "¼", "tsp", 0.5), SALT],
   ["Bhutte par butter. **Air fryer 200°C, 10–12 min** (ya gas par seko). Nimbu + namak + mirch + chaat masala ragdo."],
   ["भुट्टे पर मक्खन। **एयर फ्रायर 200°C, 10–12 मिनट** (या गैस पर सेकें)। नींबू + नमक + मिर्च + चाट मसाला रगड़ें।"],
   ["Butter on the cobs. **Air fryer 200°C, 10–12 min** (or roast on the flame). Rub with lemon, salt, chilli, chaat masala."],
   ("Air fryer 200°C · 10–12 min", "एयर फ्रायर 200°C · 10–12 मिनट", "Air fryer 200°C · 10–12 min"), book=False),
 "b_pumpkin_soup": B(("Roasted Pumpkin Soup", "रोस्टेड कद्दू सूप", "Roasted Pumpkin Soup"), "soup", 900,
   [("pumpkin", "500", "g", 500), ("onion", "1", "", 100), ("garlic", "3", "kali", 12), ("oil", "1", "tsp", 4.5), ("smp", "1", "tbsp", 7.5),
    ("pepper", "½", "tsp", 1), ("water", "400", "ml", 0), SALT],
   ["Kaddu-pyaaz-lehsun bade tukde, oil lagao: **air fryer 200°C, 15 min** (roast se mitha swaad).",
    "400 ml paani mein 5 min ubaal kar blend. Milk powder ghol kar milao. Namak, kali mirch."],
   ["कद्दू-प्याज़-लहसुन बड़े टुकड़े, तेल लगाएँ: **एयर फ्रायर 200°C, 15 मिनट** (रोस्ट से मीठा स्वाद)।",
    "400 मि.ली. पानी में 5 मिनट उबालकर ब्लेंड। मिल्क पाउडर घोलकर मिलाएँ। नमक, काली मिर्च।"],
   ["Pumpkin, onion and garlic in big pieces with oil: **air fryer 200°C, 15 min** (roasting makes it sweet).",
    "Boil 5 min in 400 ml water, blend. Stir in the milk powder (whisked in water). Salt, pepper."]),
 # ------------------------------------------------------------------ Thursday · Italian
 "b_meatballs": B(("Italian Chicken Meatballs (tomato-basil)", "इटैलियन चिकन मीटबॉल्स (टमाटर सॉस)", "Italian Chicken Meatballs (tomato-basil)"), "chicken", 1000,
   [("keema", "750", "g", 750), ("onion", "2", "", 200), ("garlic", "8", "kali", 32), ("egg", "1", "", 50), ("oregano", "2", "tsp", 2),
    ("chilli_flakes", "1", "tsp", 1.5), ("tomato_puree", "300", "g", 300), ("olive", "1", "tbsp", 13.5), ("pepper", "1", "tsp", 2.5), SALT],
   ["Keema + 1 kaddukas pyaaz (paani nichod kar) + aadha lehsun + anda + oregano + namak-mirch. 30–35 goliyan.",
    "**Air fryer 190°C, 10–12 min**, beech mein palto.",
    "Sauce: olive oil mein pyaaz-lehsun, tamatar puree, chilli flakes, oregano 8–10 min. Meatballs daal kar 3–4 min."],
   ["कीमा + 1 कद्दूकस प्याज़ (पानी निचोड़कर) + आधा लहसुन + अंडा + ओरिगैनो + नमक-मिर्च। 30–35 गोलियाँ।",
    "**एयर फ्रायर 190°C, 10–12 मिनट**, बीच में पलटें।",
    "सॉस: ऑलिव ऑयल में प्याज़-लहसुन, टमाटर प्यूरी, चिली फ्लेक्स, ओरिगैनो 8–10 मिनट। मीटबॉल्स डालकर 3–4 मिनट।"],
   ["Mince + 1 grated onion (squeezed) + half the garlic + egg + oregano + salt and pepper. Roll 30–35 balls.",
    "**Air fryer 190°C, 10–12 min**, turn halfway.",
    "Sauce: onion-garlic in olive oil, tomato puree, chilli flakes, oregano 8–10 min. Add the meatballs, 3–4 min."], CH),
 "b_minestrone": B(("Minestrone Soup", "मिनेस्ट्रोनी सूप", "Minestrone Soup"), "soup", 1400,
   [("kabuli", "60", "g", 60), ("carrot", "1", "", 80), ("beans", "100", "g", 100), ("tomato", "2", "", 200), ("onion", "1", "", 100),
    ("garlic", "3", "kali", 12), ("pasta", "30", "g", 30), ("oregano", "1", "tsp", 1), ("oil", "1", "tsp", 4.5), ("water", "1", "l", 0), ("pepper", "½", "tsp", 1), SALT],
   ["Bhige kabuli chana cooker 5–6 seeti.",
    "Oil mein pyaaz-lehsun, phir gajar-beans-tamatar 3 min. 1 litre paani + chana + oregano, 15 min. Pasta daal kar 8 min. Blend nahi."],
   ["भीगे काबुली चने कुकर में 5–6 सीटी।",
    "तेल में प्याज़-लहसुन, फिर गाजर-बीन्स-टमाटर 3 मिनट। 1 लीटर पानी + चना + ओरिगैनो, 15 मिनट। पास्ता डालकर 8 मिनट। ब्लेंड नहीं।"],
   ["Soaked chickpeas: 5–6 whistles.",
    "Onion-garlic in oil, then carrot, beans, tomato 3 min. 1 litre water + chickpeas + oregano, 15 min. Pasta in for 8 min. Don't blend."]),
 # ------------------------------------------------------------------ Friday · Middle Eastern
 "b_pita": B(("Atta Pita", "आटे की पीटा ब्रेड", "Whole-wheat Pita"), "bread", 380,
   [("atta", "250", "g", 250), ("curd", "2", "tbsp", 30), ("oil", "1", "tsp", 4.5), ("salt", "½", "tsp", 0), ("water", "", "taste", 0)],
   ["Atta + dahi + namak + oil, naram aata goondho. 30 min dhak kar rakho.",
    "8 loi, thodi moti roti belo. Garam tawe par dono taraf, phir **seedhi aanch par phulao** (phulke jaisa). Kapde mein lapet kar rakho."],
   ["आटा + दही + नमक + तेल, नरम आटा गूँधें। 30 मिनट ढककर रखें।",
    "8 लोई, थोड़ी मोटी रोटी बेलें। गरम तवे पर दोनों तरफ़, फिर **सीधी आँच पर फुलाएँ** (फुलके जैसा)। कपड़े में लपेटकर रखें।"],
   ["Knead atta, curd, salt and oil into a soft dough. Rest 30 min, covered.",
    "8 balls; roll slightly thick. Cook both sides on a hot tawa, then **puff on the open flame** (like a phulka). Keep wrapped in a cloth."]),
 "b_beet_hummus": B(("Beetroot Hummus", "चुकंदर हमस", "Beetroot Hummus"), "protein", 525,
   [("kabuli", "120", "g", 120), ("beetroot", "1", "", 100), ("hung_curd", "3", "tbsp", 45), ("olive", "1", "tbsp", 13.5), ("lemon_juice", "2", "tbsp", 30),
    ("garlic", "2", "kali", 8), ("roast_jeera", "½", "tsp", 1.2), ("ice_water", "4", "tbsp", 0), SALT],
   ["Bhige chane cooker 7–8 seeti; chukandar saath mein (chhil kar).",
    "Sab garam-garam blend karo, barf wala paani daal kar smooth. Rang gulabi aayega."],
   ["भीगे चने कुकर में 7–8 सीटी; चुकंदर साथ में (छीलकर)।",
    "सब गरम-गरम ब्लेंड करें, बर्फ़ वाला पानी डालकर स्मूद। रंग गुलाबी आएगा।"],
   ["Soaked chickpeas: 7–8 whistles, with the peeled beetroot in the cooker.",
    "Blend everything hot; add ice water until smooth. It turns pink."]),
 "b_fattoush": B(("Fattoush Salad", "फ़त्तूश सलाद", "Fattoush Salad"), "salad", 1000,
   [("cucumber", "2", "", 400), ("tomato", "2", "", 200), ("onion", "1", "", 100), ("capsicum", "1", "", 120), ("cabbage", "100", "g", 100),
    ("mint", "3", "tbsp", 8), ("coriander", "3", "tbsp", 8), ("lemon_juice", "3", "tbsp", 45), ("olive", "1", "tsp", 4.5), ("amchur", "½", "tsp", 1),
    ("roti", "1", "", 30), SALT],
   ["Roti ke tukde **air fryer 180°C, 4–5 min** — crispy chips.",
    "Sabzi bade tukde, pudina-dhaniya. Nimbu + olive oil + amchur + namak. Roti chips khaane ke time upar."],
   ["रोटी के टुकड़े **एयर फ्रायर 180°C, 4–5 मिनट** — क्रिस्पी चिप्स।",
    "सब्ज़ी बड़े टुकड़े, पुदीना-धनिया। नींबू + ऑलिव ऑयल + अमचूर + नमक। रोटी चिप्स खाने के समय ऊपर।"],
   ["Roti pieces: **air fryer 180°C, 4–5 min** — crispy chips.",
    "Veg in big pieces, mint and coriander. Lemon, olive oil, amchur, salt. Roti chips on top at eating time."]),
 # ------------------------------------------------------------------ Saturday · Continental
 "b_tuscan": B(("Tuscan Chicken (creamy palak-tomato)", "टस्कन चिकन (क्रीमी पालक-टमाटर)", "Tuscan Chicken (creamy spinach-tomato)"), "chicken", 1050,
   [("chicken", "750", "g", 750), ("garlic", "6", "kali", 24), ("spinach", "150", "g", 150), ("tomato", "2", "", 200), ("onion", "1", "", 100),
    ("hp_paneer", "100", "g", 100), ("smp", "1", "tbsp", 7.5), ("oregano", "1", "tsp", 1), ("chilli_flakes", "½", "tsp", 0.8),
    ("olive", "1", "tbsp", 13.5), ("pepper", "½", "tsp", 1), SALT],
   ["Chicken par namak, kali mirch, oregano. **Air fryer 190°C, 10–12 min.**",
    "Sauce: olive oil mein lehsun-pyaaz 2 min, tamatar 4 min, palak 2 min.",
    "Paneer + milk powder + ½ cup paani mixie mein **smooth cream**. Sauce mein daalo, chicken daal kar 3 min."],
   ["चिकन पर नमक, काली मिर्च, ओरिगैनो। **एयर फ्रायर 190°C, 10–12 मिनट।**",
    "सॉस: ऑलिव ऑयल में लहसुन-प्याज़ 2 मिनट, टमाटर 4 मिनट, पालक 2 मिनट।",
    "पनीर + मिल्क पाउडर + ½ कप पानी मिक्सी में **स्मूद क्रीम**। सॉस में डालें, चिकन डालकर 3 मिनट।"],
   ["Salt, pepper, oregano on the chicken. **Air fryer 190°C, 10–12 min.**",
    "Sauce: garlic-onion in olive oil 2 min, tomato 4 min, spinach 2 min.",
    "Blend paneer + milk powder + ½ cup water into a **smooth cream**. Stir into the sauce, add the chicken, 3 min."], CH),
 "b_mash_sp": B(("Mashed Sweet Potato", "मैश्ड शकरकंदी", "Mashed Sweet Potato"), "veg", 600,
   [("sweet_potato", "600", "g", 600), ("butter", "1", "tsp", 5), ("smp", "1", "tbsp", 7.5), ("garlic", "1", "kali", 4), ("pepper", "½", "tsp", 1), SALT],
   ["Shakarkandi cooker 2 seeti, chhilka utaro.",
    "Garam-garam masal do: butter, lehsun, milk powder (2 tbsp garam paani mein ghol kar), namak, kali mirch."],
   ["शकरकंदी कुकर में 2 सीटी, छिलका उतारें।",
    "गरम-गरम मसल दें: मक्खन, लहसुन, मिल्क पाउडर (2 बड़े चम्मच गरम पानी में घोलकर), नमक, काली मिर्च।"],
   ["Sweet potato: 2 whistles, peel.",
    "Mash while hot with butter, garlic, milk powder (whisked in 2 tbsp hot water), salt and pepper."]),
 "b_saute_veg": B(("Garlic Butter Sautéed Veg", "लहसुन-मक्खन सॉते सब्ज़ी", "Garlic Butter Sautéed Veg"), "veg", 400,
   [("broccoli", "150", "g", 150), ("mushroom", "150", "g", 150), ("carrot", "1", "", 80), ("beans", "100", "g", 100), ("butter", "1", "tsp", 5),
    ("garlic", "3", "kali", 12), ("herbs", "½", "tsp", 0.5), ("pepper", "½", "tsp", 1), SALT],
   ["Gajar-beans 3 min ubaal lo. Tez aanch: butter mein lehsun, saari sabzi 4–5 min — crunchy. Herbs, namak, kali mirch."],
   ["गाजर-बीन्स 3 मिनट उबाल लें। तेज़ आँच: मक्खन में लहसुन, सारी सब्ज़ी 4–5 मिनट — कुरकुरी। हर्ब्स, नमक, काली मिर्च।"],
   ["Boil carrot and beans 3 min. High heat: garlic in butter, all the veg 4–5 min — crunchy. Herbs, salt, pepper."], book=False),
 # ------------------------------------------------------------------ Sunday · Turkish
 "b_seekh": B(("Turkish Chicken Seekh Kebab", "टर्किश चिकन सीख कबाब", "Turkish Chicken Seekh Kebab"), "chicken", 660,
   [("keema", "750", "g", 750), ("onion", "1", "", 100), ("ggpaste", "1", "tbsp", 15), ("coriander", "3", "tbsp", 8), ("mint", "2", "tbsp", 5),
    ("chilli", "2", "", 10), ("besan", "2", "tbsp", 16), ("garam", "½", "tsp", 1.2), ("jeera_powder", "1", "tsp", 2.5), ("kashmiri", "1", "tsp", 2.5),
    ("lemon_juice", "1", "tbsp", 15), SALT],
   ["Barik pyaaz ka paani nichodo. Sab keeme mein milao, 10 min goondho (chipakne lage). 30 min fridge.",
    "Geele haath se lambi seekh / kebab. **Air fryer 190°C, 10–12 min**, beech mein palto."],
   ["बारीक प्याज़ का पानी निचोड़ें। सब कीमे में मिलाएँ, 10 मिनट गूँधें (चिपकने लगे)। 30 मिनट फ्रिज में।",
    "गीले हाथ से लंबे सीख / कबाब। **एयर फ्रायर 190°C, 10–12 मिनट**, बीच में पलटें।"],
   ["Squeeze the water out of the chopped onion. Mix everything into the mince; knead 10 min until sticky. 30 min in the fridge.",
    "With wet hands, shape long kebabs. **Air fryer 190°C, 10–12 min**, turn halfway."], CH),
 "b_herb_rice": B(("Herbed Lemon Rice", "हर्ब्स वाले नींबू चावल", "Herbed Lemon Rice"), "grain", 620,
   [("rice", "200", "g", 200), ("garlic", "3", "kali", 12), ("coriander", "3", "tbsp", 8), ("dill", "1", "tbsp", 3), ("olive", "1", "tsp", 4.5),
    ("lemon_juice", "1", "tbsp", 15), ("pepper", "½", "tsp", 1), ("water", "400", "ml", 0), SALT],
   ["Chawal 20 min bhigo kar 400 ml paani mein pakao (cooker 2 seeti).",
    "Olive oil mein lehsun 30 sec, chawal, dhaniya, suva, nimbu, kali mirch — halke haath se milao."],
   ["चावल 20 मिनट भिगोकर 400 मि.ली. पानी में पकाएँ (कुकर में 2 सीटी)।",
    "ऑलिव ऑयल में लहसुन 30 सेकंड, चावल, धनिया, सोआ, नींबू, काली मिर्च — हल्के हाथ से मिलाएँ।"],
   ["Soak the rice 20 min; cook in 400 ml water (2 whistles).",
    "Garlic in olive oil 30 sec, then the rice, coriander, dill, lemon, pepper — fold gently."], book=False),
 "b_greek_paneer": B(("Greek Salad with Paneer", "पनीर वाला ग्रीक सलाद", "Greek Salad with Paneer"), "salad", 1000,
   [("cucumber", "2", "", 400), ("tomato", "2", "", 200), ("capsicum", "1", "", 120), ("onion", "1", "", 100), ("hp_paneer", "150", "g", 150),
    ("oregano", "1", "tsp", 1), ("lemon_juice", "2", "tbsp", 30), ("olive", "1", "tsp", 4.5), ("pepper", "½", "tsp", 1), SALT],
   ["Bade tukde. Paneer cubes (feta ki jagah). Nimbu, olive oil, oregano, kali mirch, namak — khaane ke time."],
   ["बड़े टुकड़े। पनीर के टुकड़े (फ़ेटा की जगह)। नींबू, ऑलिव ऑयल, ओरिगैनो, काली मिर्च, नमक — खाने के समय।"],
   ["Big chunks. Paneer cubes (instead of feta). Lemon, olive oil, oregano, pepper, salt — at eating time."]),
 "b_baba": B(("Baba Ganoush (smoky baingan dip)", "बाबा गनूश (धुएँदार बैंगन डिप)", "Baba Ganoush (smoky brinjal dip)"), "dip", 400,
   [("baingan", "1", "", 300), ("hung_curd", "4", "tbsp", 60), ("garlic", "2", "kali", 8), ("lemon_juice", "2", "tbsp", 30), ("olive", "1", "tsp", 4.5),
    ("roast_jeera", "½", "tsp", 1.2), ("kashmiri", "¼", "tsp", 0.5), SALT],
   ["Baingan **gas par seedha bhuno** (bharte jaisa) — poora kaala, andar naram. Chhilka utaar kar paani nichodo.",
    "Kaante se masal kar dahi, kaddukas lehsun, nimbu, jeera, namak. Upar olive oil + mirch."],
   ["बैंगन **गैस पर सीधा भूनें** (भरते जैसा) — पूरा काला, अंदर नरम। छिलका उतारकर पानी निचोड़ें।",
    "काँटे से मसलकर दही, कद्दूकस लहसुन, नींबू, जीरा, नमक। ऊपर ऑलिव ऑयल + मिर्च।"],
   ["**Roast the brinjal directly on the flame** (like for bharta) — black outside, soft inside. Peel and squeeze out the water.",
    "Mash with a fork; mix in curd, grated garlic, lemon, cumin, salt. Olive oil and chilli on top."]),
}

# reused from Week A (their recipes / names come from Week A): coleslaw, pasta, garlic_broccoli, green_salad, ch_shawarma,
# garlic_dahi, broc_soup, kheera_salad, veg_soup, aloo_wedges
THEMES = [("Greek", "ग्रीक", "Greek"), ("Mexican", "मेक्सिकन", "Mexican"), ("Peri-peri", "पेरी-पेरी", "Peri-peri"), ("Italian", "इटैलियन", "Italian"),
          ("Middle Eastern", "अरबी", "Middle Eastern"), ("Continental", "कॉन्टिनेंटल", "Continental"), ("Turkish", "टर्किश", "Turkish")]
DAYS_B = [
 ["b_souvlaki", "b_hummus", "b_tabbouleh", "b_tzatziki", "b_roast_veg", "b_lentil_soup"],
 ["b_fajita", "b_mex_rice", "b_mex_rajma", "b_corn_salsa", "b_salsa", "b_paneer_cubes", "garlic_dahi"],
 ["b_periperi", "b_wedges_pp", "coleslaw", "b_kala_hummus", "b_ranch", "b_grill_corn", "b_pumpkin_soup"],
 ["b_meatballs", "pasta", "garlic_broccoli", "b_minestrone", "green_salad"],
 ["ch_shawarma", "b_pita", "b_beet_hummus", "b_fattoush", "garlic_dahi"],
 ["b_tuscan", "b_mash_sp", "b_saute_veg", "broc_soup", "kheera_salad"],
 ["b_seekh", "b_herb_rice", "b_greek_paneer", "b_baba", "aloo_wedges", "veg_soup"],
]
TONIGHT_B = [  # night before the NEXT day (Sunday's note sets up Week A's Monday)
 ("Kal ke liye: **120 g rajma** bhigo do + **400 g dahi** kapde mein latka do (garlic dahi).",
  "कल के लिए: **120 ग्राम राजमा** भिगो दें + **400 ग्राम दही** कपड़े में लटका दें (लहसुन वाला दही)।",
  "For tomorrow: soak **120 g rajma** + hang **400 g curd** in a cloth (garlic curd)."),
 ("Kal ke liye: **150 g kala chana** bhigo do + **700 g dahi** latka do (ranch, hummus, coleslaw).",
  "कल के लिए: **150 ग्राम काला चना** भिगो दें + **700 ग्राम दही** लटका दें (रैंच, हमस, कोलस्लॉ)।",
  "For tomorrow: soak **150 g kala chana** + hang **700 g curd** (ranch, hummus, coleslaw)."),
 ("Kal ke liye: **60 g kabuli chana** bhigo do. **750 g chicken keema** (breast) fridge mein ho.",
  "कल के लिए: **60 ग्राम काबुली चना** भिगो दें। **750 ग्राम चिकन कीमा** (ब्रेस्ट) फ्रिज में हो।",
  "For tomorrow: soak **60 g kabuli chana**. Have **750 g chicken mince** (breast) in the fridge."),
 ("Kal ke liye: **120 g kabuli chana** bhigo do + **500 g dahi** latka do (garlic dahi, hummus).",
  "कल के लिए: **120 ग्राम काबुली चना** भिगो दें + **500 ग्राम दही** लटका दें (लहसुन वाला दही, हमस)।",
  "For tomorrow: soak **120 g kabuli chana** + hang **500 g curd** (garlic curd, hummus)."),
 ("Kal ke liye: **high-protein paneer** fridge mein ho. Kuch bhigona nahi.",
  "कल के लिए: **हाई-प्रोटीन पनीर** फ्रिज में हो। कुछ भिगोना नहीं है।",
  "For tomorrow: have the **high-protein paneer** in the fridge. Nothing to soak."),
 ("Kal ke liye: **750 g chicken keema** + **paneer** ho. **150 g dahi** latka do (baba ganoush).",
  "कल के लिए: **750 ग्राम चिकन कीमा** + **पनीर** हो। **150 ग्राम दही** लटका दें (बाबा गनूश)।",
  "For tomorrow: have **750 g chicken mince** + **paneer**. Hang **150 g curd** (baba ganoush)."),
 ("Agle hafte **Week A (desi)**. Uski shopping list check karo. Kal moong dal subah 30 min bhigo dena.",
  "अगले हफ़्ते **हफ़्ता A (देसी)**। उसकी शॉपिंग लिस्ट चेक करें। कल मूंग दाल सुबह 30 मिनट भिगो दें।",
  "Next week is **Week A (Indian)**. Check its shopping list. Soak the moong dal for 30 min tomorrow morning."),
]
# Week A's Sunday note changes too: it now sets up Week B's Monday
TONIGHT_A_SUNDAY = (
 "Agle hafte **Week B (international)**. Uski shopping list check karo. Kal ke liye: **150 g kabuli chana** bhigo do + **800 g dahi** latka do (tzatziki, hummus, souvlaki).",
 "अगले हफ़्ते **हफ़्ता B (इंटरनेशनल)**। उसकी शॉपिंग लिस्ट चेक करें। कल के लिए: **150 ग्राम काबुली चना** भिगो दें + **800 ग्राम दही** लटका दें (त्ज़ात्ज़ीकी, हमस, सुवलाकी)।",
 "Next week is **Week B (international)**. Check its shopping list. For tomorrow: soak **150 g kabuli chana** + hang **800 g curd** (tzatziki, hummus, souvlaki).")

# my portions on Week B days (grams / pieces), lunch and dinner. Staples (oats, yeast, eggs) are the same as Week A.
PLAN_B_LD = [
 ([("b_souvlaki", 110), ("b_hummus", 100), ("b_tabbouleh", 150), ("b_tzatziki", 75)],
  [("b_lentil_soup", 350), ("b_souvlaki", 100), ("b_roast_veg", 150)]),
 ([("b_fajita", 120), ("b_mex_rice", 150), ("b_mex_rajma", 120), ("b_corn_salsa", 100), ("b_salsa", 75)],
  [("b_fajita", 110), ("b_paneer_cubes", 60), ("b_salsa", 75), ("garlic_dahi", 50)]),
 ([("b_periperi", 110), ("b_wedges_pp", 100), ("coleslaw", 100), ("b_ranch", 30)],
  [("b_pumpkin_soup", 250), ("b_periperi", 110), ("b_kala_hummus", 100), ("b_grill_corn", 75)]),
 ([("b_meatballs", 180), ("pasta", 140), ("garlic_broccoli", 100)],
  [("b_minestrone", 350), ("b_meatballs", 180), ("green_salad", 150)]),
 ([("ch_shawarma", 120), ("b_pita", 45), ("b_beet_hummus", 75), ("b_fattoush", 150), ("garlic_dahi", 50)],
  [("ch_shawarma", 110), ("b_pita", 45), ("b_beet_hummus", 75), ("b_fattoush", 150)]),
 ([("b_tuscan", 200), ("b_mash_sp", 150), ("b_saute_veg", 150)],
  [("broc_soup", 300), ("b_tuscan", 200), ("b_mash_sp", 75), ("kheera_salad", 150)]),
 ([("b_seekh", 120), ("b_herb_rice", 150), ("b_greek_paneer", 150), ("b_baba", 100)],
  [("veg_soup", 250), ("b_seekh", 110), ("aloo_wedges", 120), ("b_baba", 75)]),
]

def nutrition(key):
    if key in DISHES:
        d = DISHES[key]
        return F.per100([(F.NUT_KEY.get(i, i), g) for i, _, _, g in d["ings"] if g], d["cooked"])
    return F.nutrition(key)

def recipe(key, lang):
    d, i = DISHES[key], L3.index(lang)
    return dict(name=d["names"][i], kind=F.KIND[d["kind"]][i], air=(d["air"][i] if d["air"] else ""),
                ings=[[F.ING[n][i], F.qty(q, u, lang)] for n, q, u, _ in d["ings"]], steps=d["steps"][lang])

def plan_for(day):
    l, d = PLAN_B_LD[day]
    return {"b": F.STAPLES["b"], "l": l, "w": F.STAPLES["w"], "s": F.STAPLES["s"], "d": d}

def plan_totals(day):
    fx = {f[0]: f for f in F.FIXED}; k = p = 0
    for items in plan_for(day).values():
        for fid, q in items:
            if fid in fx: k += fx[fid][4] * q; p += fx[fid][5] * q
            else: n = nutrition(fid); k += n["kcal"] * q / 100; p += n["p"] * q / 100
    return round(k), round(p, 1)

# ---------------------------------------------------------------- shopping list (summed from every recipe of the week)
SHOP_GROUPS = [  # group title (hl, hi, en), ingredient ids
 (("Protein + dairy", "प्रोटीन + डेयरी", "Protein + dairy"), ["chicken", "keema", "egg", "curd", "hp_paneer", "smp"]),
 (("Dal + anaaj", "दाल + अनाज", "Dal + grains"), ["kabuli", "kala_chana", "rajma", "masoor", "rice", "dalia", "pasta", "atta", "corn"]),
 (("Sabzi", "सब्ज़ी", "Vegetables"), ["potato", "sweet_potato", "cucumber", "tomato", "onion", "garlic", "capsicum", "carrot", "beans", "broccoli",
     "mushroom", "cabbage", "spinach", "pumpkin", "baingan", "beetroot", "corn_cob", "lemon", "coriander", "mint", "chilli", "dill"]),
 (("Pantry", "पैंट्री", "Pantry"), ["tomato_puree", "ggpaste", "olive", "oil", "butter", "ghee", "vinegar", "cornflour", "besan"]),
]
PIECE = {"cucumber": 200, "capsicum": 120, "carrot": 80, "lemon": 30, "beetroot": 100, "baingan": 300, "corn_cob": 100, "egg": 50, "chilli": 5}
BUNCH = {"coriander": 60, "mint": 40, "dill": 40}

def _sum_week(book_parts):
    tot = {}
    def add(i, g): tot[i] = tot.get(i, 0) + g
    for day in DAYS_B:
        for key in day:
            if key in DISHES:
                for i, _, _, g in DISHES[key]["ings"]:
                    if g: add(i, g)
            elif key in F.SIMPLE:
                for i, _, _, g in F.SIMPLE[key]["ings"]:
                    if g: add(i, g)
            else:  # Week A booklet recipe reused (coleslaw, shawarma, soups): use its nutrition parts
                for i, g in book_parts[key][0]:
                    add({"lemon": "lemon_juice", "spice": None}.get(i, i), g)
    tot.pop(None, None)
    tot["lemon"] = tot.pop("lemon", 0) + tot.pop("lemon_juice", 0)
    tot["curd"] = tot.get("curd", 0) + 2 * tot.pop("hung_curd", 0)   # hung curd is made from twice its weight of curd
    tot["olive"] = tot.get("olive", 0)
    return tot

def shopping(lang):
    i = L3.index(lang); tot = _sum_week(F.BOOK)
    tot["egg"] = tot.get("egg", 0) + 30 * 50   # my eggs: 1 tray
    def fmt(ing, g):
        if ing in PIECE:
            n = max(1, round(g / PIECE[ing] + 0.25)); return str(n)
        if ing in BUNCH:
            n = max(1, round(g / BUNCH[ing] + 0.3)); return f"{n} " + ("gaddi", "गड्डी", "bunch")[i]
        if ing in ("oil", "olive", "butter", "ghee", "vinegar", "cornflour", "besan", "ggpaste", "garlic"):
            return ""
        g = g * 1.1  # a little extra
        if g >= 1000: return f"{round(g / 1000, 1):g} " + ("kg", "किलो", "kg")[i]
        return f"{int(round(g / 50.0) * 50) or 50} " + ("g", "ग्राम", "g")[i]
    out = []
    for names, ids in SHOP_GROUPS:
        rows = []
        for ing in ids:
            if ing in ("oil", "olive", "butter", "ghee"):
                continue
            if tot.get(ing, 0) > 0:
                q = fmt(ing, tot[ing])
                if ing == "egg": q = ("30 (1 tray)", "30 (1 ट्रे)", "30 (1 tray)")[i]
                if ing == "garlic": q = ("4 gaanth", "4 गाँठ", "4 bulbs")[i]
                rows.append((F.ING[ing][i] if ing in F.ING else ing, q))
        if names[0] == "Pantry":
            rows.append((("Olive oil, oil, butter", "ऑलिव ऑयल, तेल, मक्खन", "Olive oil, oil, butter")[i], ""))
        out.append((names[i], rows))
    spices = (("Masale", "मसाले", "Spices")[i],
              ["oregano", "herbs", "kashmiri", "chilli_flakes", "jeera", "jeera_powder", "roast_jeera", "haldi", "garam", "chaat", "amchur", "pepper"])
    out.append((spices[0], [(F.ING[s][i] if s in F.ING else s, "") for s in spices[1]]))
    return out

if __name__ == "__main__":
    for d in range(7):
        print(THEMES[d][2].ljust(15), plan_totals(d), " ".join(f"{k}:{nutrition(k)['kcal']}/{nutrition(k)['p']}" for k in DAYS_B[d]))
    for t, rows in shopping("hl"):
        print("--", t, "|", ", ".join(f"{n} {q}".strip() for n, q in rows))
