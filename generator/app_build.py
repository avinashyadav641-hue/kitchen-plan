#!/usr/bin/env python3
"""Build the Kitchen Plan Android app's web UI (single offline index.html) from the booklet data in build3.py.
Languages: Hindi (Devanagari), Hinglish (from build3.py) + English (defined here)."""
import importlib.util, json, pathlib, re, sys
HERE = pathlib.Path(__file__).parent
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "app_out")
OUT.mkdir(parents=True, exist_ok=True)

spec = importlib.util.spec_from_file_location("build3", HERE / "build3.py")
b3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b3)
rec, ings = b3.rec, b3.ings

# ---------------------------------------------------------------- English data (mirrors hinglish() in build3.py)
def english():
    SALT = "Salt"
    CB = "Chicken breast | 750 g"
    AIR = "Air fryer 190°C · 10–12 min"
    def ch(name, *rows, steps=()):
        return rec(name, "Chicken", ings(CB, *rows), steps, AIR, "two")
    KALA = rec("Kala Chana Salad", "Protein side",
               ings("Kala chana (black chickpeas) | 150 g", "Cucumber | 1", "Tomato | 1", "Onion | 1 small", "Green chilli | 1",
                    "Coriander leaves | 2 tbsp", "Lemon | 1", "Chaat masala | ½ tsp", "Roasted cumin powder | ½ tsp", SALT),
               ["Soaked chana, fresh water + salt: pressure cook 5–6 whistles (soft, not mushy). Cool.",
                "Mix in the chopped veg and spices. Add lemon just before eating."])
    KABULI = rec("Kabuli Chana Salad", "Protein side",
                 ings("Kabuli chana (chickpeas) | 150 g", "Cucumber | 1", "Tomato | 1", "Onion | 1 small", "Capsicum | ½",
                      "Coriander leaves | 2 tbsp", "Lemon | 1", "Olive oil | 1 tsp", "Black pepper | ½ tsp", SALT),
                 ["Soaked chana, fresh water + salt: pressure cook 5–6 whistles — soft. Cool.",
                  "Mix in the chopped veg and coriander. Lemon, olive oil, pepper, salt just before eating."])
    RAJMA = rec("Rajma Salad", "Protein side",
                ings("Rajma (kidney beans) | 120 g", "Cucumber | 1", "Tomato | 1", "Onion | 1 small", "Coriander leaves | 2 tbsp",
                     "Lemon | 1", "Chaat masala | ½ tsp", SALT),
                ["Soaked rajma, fresh water + salt: pressure cook 6–8 whistles. **Fully soft** — undercooked rajma upsets the stomach.",
                 "Cool, then mix in the chopped veg, coriander, lemon, chaat masala, salt."])
    COLE = rec("Coleslaw", "Salad",
               ings("Cabbage | 250 g", "Carrot | 1", "Hung curd | 100 g", "Mayonnaise | 1 tbsp",
                    "Lemon | to taste", "Black pepper | ½ tsp", SALT),
               ["Thinly slice / grate the cabbage and carrot. Mix with curd, mayo, lemon, pepper, salt — just before eating."], cols="two")
    MUSH = rec("Mushroom Soup", "Soup",
               ings("Mushroom | 250 g", "Onion | 1 small", "Garlic | 3 cloves", "Butter | 1 tsp", "Water | 400 ml", "Milk powder | 2 tbsp (15 g)"),
               ["Onion-garlic in butter 2 min, then mushroom 5 min. Add 300 ml water, 10 min. Blend.",
                "Whisk the milk powder into 100 ml hot water, stir in, heat 2 min. Salt, pepper."], when="Monday")
    TOM = rec("Tomato Soup", "Soup",
              ings("Tomato | 500 g", "Onion | 1", "Garlic | 3 cloves", "Oil | 1 tsp", "Water | 300 ml", "Milk powder (optional) | 1 tbsp"),
              ["Onion-garlic in oil 2 min, tomato 8–10 min. Add the water, 10 min. Blend.",
               "Salt, pepper. For a creamy soup, whisk in the milk powder."], when="Wednesday")
    BROC = rec("Broccoli Soup", "Soup",
               ings("Broccoli | 300 g", "Onion | 1 small", "Garlic | 2 cloves", "Water | 450 ml", "Milk powder | 2½ tbsp (20 g)"),
               ["Boil onion, garlic and broccoli in 350 ml water, 8–10 min. Blend.",
                "Whisk the milk powder into 100 ml hot water, stir in, heat 2 min. Salt, pepper."], when="Friday")
    VEG = rec("Veg Soup", "Soup",
              ings("Carrot | 1", "Beans | 100 g", "Cabbage | 100 g", "Tomato | 1", "Garlic | 2 cloves", "Water | 750 ml", "Oregano | ½ tsp"),
              ["Chop the veg small. Simmer in the water 15–20 min.",
               "Oregano, salt, pepper. Don't blend."], when="Sunday")
    DAYS = [
     dict(day="Monday", alt="", make=[
        ch("Lemon Garlic Herb Chicken", "Garlic (crushed) | 6 cloves", "Lemon juice | 2 tbsp", "Olive oil | 1 tbsp",
           "Oregano / mixed herbs | 1 tsp", "Kashmiri chilli | 1 tsp", "Black pepper | 1 tsp", SALT),
        "Jeera rice", "Thick moong dal", ("Greek salad", "cucumber, tomato, capsicum, onion + oregano"),
        "Potato wedges", MUSH, "Garlic broccoli"],
      tonight="For tomorrow: soak **150 g kala chana** + hang **300 g curd** in a cloth (for the tikka)."),
     dict(day="Tuesday", alt="", make=[
        ch("Tandoori Chicken Tikka", "Hung curd | 150 g", "Ginger-garlic paste | 1 tbsp", "Tandoori masala | 2 tsp",
           "Kashmiri chilli | 1 tsp", "Roasted cumin powder | 1 tsp", "Lemon juice | 1 tbsp", SALT),
        "Rice", KALA, "Cucumber raita", "Sweet potato wedges", "Mixed veg stir-fry", "Cucumber salad"],
      tonight="For tomorrow: soak **150 g kabuli chana**."),
     dict(day="Wednesday", alt="", make=[
        ch("Mediterranean Herb Chicken", "Garlic (crushed) | 5 cloves", "Lemon juice | 2 tbsp", "Olive oil | 1 tbsp",
           "Oregano / mixed herbs | 1 tsp", "Cumin powder | ½ tsp", "Kashmiri chilli | 1 tsp", "Black pepper | 1 tsp", SALT),
        "Savoury veg dalia", KABULI, "Potato wedges", TOM, "Mushroom + capsicum"],
      tonight="For tomorrow: hang **200 g curd** in a cloth (for the coleslaw)."),
     dict(day="Thursday", alt="", make=[
        ch("Chicken Curry (Paprika Tomato)", "Onion (finely chopped) | 1", "Garlic | 5 cloves", "Kashmiri chilli | 2 tsp",
           "Tomato puree | 200 g", "Olive oil | 1 tbsp", "Milk powder | 1 tbsp (10 g)", "Black pepper | ½ tsp", SALT,
           steps=["Gravy: onion-garlic in oil, Kashmiri chilli, tomato puree 5 min. Whisk the milk powder into ½ cup water and add.",
                  "Add the air-fried chicken to the gravy, 3–4 min."]),
        "Pasta", "Beans", COLE, "Rice", "Paneer bhurji", "Roasted carrot + capsicum"],
      tonight="For tomorrow: soak **150 g kala chana** + hang **400 g curd** (for the garlic curd)."),
     dict(day="Friday", alt="", make=[
        ch("Chicken Shawarma Strips", "Curd | 100 g", "Garlic (crushed) | 5 cloves", "Lemon juice | 2 tbsp", "Cumin powder | 1 tsp",
           "Coriander powder | 1 tsp", "Kashmiri chilli | 1 tsp", "Black pepper | ½ tsp", "Cinnamon powder | 1 pinch", SALT),
        "Rice", KALA, "Garlic curd", "Sweet potato wedges", BROC, "Cucumber salad"],
      tonight="For tomorrow: soak **120 g rajma** in water."),
     dict(day="Saturday", alt="", make=[
        ch("Hariyali Chicken", "Coriander leaves | 1 cup", "Mint | ½ cup", "Green chilli | 2", "Garlic | 4 cloves", "Ginger | 1 inch",
           "Curd | 100 g", "Lemon juice | 1 tbsp", "Cumin powder | 1 tsp", SALT),
        "Potato wedges", "Chatpata corn", "Green salad", "Rice", RAJMA, "Garlic mushroom"],
      tonight="Nothing to soak tonight. Soak the moong dal for 30 min tomorrow morning."),
     dict(day="Sunday", alt="", make=[
        ch("Home-Style Chicken Curry", "Onion (finely chopped) | 2", "Tomato (finely chopped) | 2", "Ginger-garlic paste | 1 tbsp", "Oil | 1 tbsp",
           "Cumin, turmeric | ½ tsp each", "Coriander powder | 1½ tsp", "Kashmiri chilli | 1 tsp", "Garam masala | ½ tsp", SALT,
           steps=["Cook the curry masala (**only 1 tbsp oil**) + ½ cup water.",
                  "Add the air-fried chicken, 3–4 min. Garam masala, coriander."]),
        "Jeera rice", "Thick moong dal", "Cucumber-tomato salad", "Sweet potato wedges", VEG, "Paneer salad"],
      tonight="Next week is **Week B (international)**. Check its shopping list. For tomorrow: soak **150 g kabuli chana** + hang **800 g curd** (tzatziki, hummus, souvlaki)."),
    ]
    SHOP = [
     ("Protein + dairy", ings("Chicken breast | 5.25 kg", "Eggs | 30 (1 tray)", "Curd | 2–2.5 kg", "Paneer | 350 g", "Skimmed milk powder | 60 g")),
     ("Dal + grains", ings("Yellow moong dal | 300 g", "Kala chana | 300 g", "Kabuli chana | 150 g", "Rajma | 120 g", "Rice | 1.2 kg", "Dalia | 150 g", "Pasta | 200 g")),
     ("Vegetables", ings("Potato | 1.5 kg", "Sweet potato | 1.5 kg", "Cucumber | 14–16", "Tomato | 2 kg", "Onion | 1 kg", "Garlic | 4 bulbs", "Ginger | 1 piece",
                         "Broccoli | 750 g", "Mushroom | 700 g", "Carrot | 7", "Beans | 450 g", "Capsicum | 5", "Cabbage | 1 medium",
                         "Peas | 100 g", "Sweet corn | 300 g", "Lemon | 15", "Coriander | 3 bunches", "Mint | 1 bunch", "Green chilli | 100 g")),
     ("Pantry", ings("Tomato puree | 200 g", "Ginger-garlic paste | 1 jar", "Mayonnaise | 1 small bottle", "Olive oil, oil, ghee, butter | ",
                     "Spices: oregano / mixed herbs, Kashmiri chilli, tandoori masala, cumin, cumin powder, coriander powder, turmeric, garam masala, cinnamon, hing, chaat masala, black pepper | ")),
    ]
    return DAYS, [MUSH, TOM, BROC, VEG], SHOP

# ---------------------------------------------------------------- per-language extras (UI + guide)
EXTRA = {
 "hi": dict(label="हिंदी", sample="आज क्या बनाना है?",
   short=["सोम", "मंगल", "बुध", "गुरु", "शुक्र", "शनि", "रवि"], spices="मसाले",
   ui=dict(appName="किचन प्लान", week="हफ़्ता", shop="शॉपिंग", guide="नियम", today="आज", dishes="चीज़ें", recipe="रेसिपी",
           noRecipeTitle="रेसिपी की ज़रूरत नहीं", noRecipe="जैसे रोज़ बनाते हैं, वैसे ही बनाएँ।", whatToMake="क्या बनाना है?",
           lunchDinner="3 लोग · लंच + डिनर", start="बनाना शुरू करें", startSub="सारी चीज़ें, एक-एक करके", ingredients="सामान",
           method="तरीका", tonight="आज रात की तैयारी", next="आगे", prev="पीछे", finish="पूरा", allDone="आज का सब हो गया!",
           allDoneSub="बहुत बढ़िया। सोने से पहले यह कर दें:", markDone="हो गया", isDone="हो गया", clear="टिक हटाएँ",
           shopTitle="हफ़्ते की शॉपिंग", shopSub="3 लोग · 7 दिन · लगभग मात्रा", bought="लिया", rules="रोज़ के नियम",
           airFryer="एयर फ्रायर — तापमान और समय", measure="नाप", soups="सूप — 4 रेसिपी", nightPrep="रात की तैयारी — पूरा हफ़्ता",
           settings="सेटिंग्स", language="भाषा", textSize="अक्षर का साइज़", done="ठीक है", backToDay="दिन पर वापस",
           langShort="हिं", dinner="डिनर"),
   rules=[("चिकन:", "रोज़ 750 ग्राम (3 लोग)। **एयर फ्रायर 190°C, 10–12 मिनट** → **2 डिब्बे**: लंच + डिनर।"),
          ("तेल, घी, मक्खन:", "चम्मच से नापकर डालें। बोतल से सीधे नहीं।"),
          ("दूध नहीं:", "हमेशा **स्किम्ड मिल्क पाउडर**, गरम पानी में घोलकर।"),
          ("एयर फ्रायर:", "बास्केट 2/3 से ज़्यादा न भरें। बीच में पलटें / हिलाएँ।"),
          ("फ्रिज:", "डिनर का खाना और बचे चावल तुरंत फ्रिज में।")],
   measure="बड़ा चम्मच = 15 मि.ली. · छोटा चम्मच = 5 मि.ली. · कटोरी = 150 मि.ली.",
   air=[("चिकन (हर दिन)", "190°C", "10–12 मिनट"), ("आलू वेजेज़ (5 मिनट उबालकर)", "200°C", "15–18 मिनट"),
        ("शकरकंदी वेजेज़", "190–200°C", "15–18 मिनट"), ("गाजर, शिमला मिर्च", "190°C", "10–12 मिनट")],
   diet=("डाइट प्लेट — मेरे लिए", [("चिकन:", "मेरा पूरा हिस्सा।"), ("दाल / चना / राजमा:", "1 कटोरी।"),
         ("लंच:", "चावल / दलिया / पास्ता / वेजेज़ — कुल 1 कटोरी। दाल-चने वाले दिन **¾ कटोरी**।"),
         ("डिनर:", "पहले 1 बाउल सूप। चावल / वेजेज़ — सिर्फ़ **½ कटोरी**।"), ("सब्ज़ी और सलाद:", "2 कटोरी — ज़्यादा भी चलेगा।")]),
   hints={"आलू वेजेज़": "5 मिनट उबालें → एयर फ्रायर 200°C · 15–18 मिनट", "शकरकंदी वेजेज़": "एयर फ्रायर 190–200°C · 15–18 मिनट",
          "रोस्टेड गाजर + शिमला मिर्च": "एयर फ्रायर 190°C · 10–12 मिनट"}),
 "hl": dict(label="Hinglish", sample="Aaj kya banana hai?",
   short=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], spices="Masale",
   ui=dict(appName="Kitchen Plan", week="Hafta", shop="Shopping", guide="Rules", today="Aaj", dishes="cheezein", recipe="Recipe",
           noRecipeTitle="Recipe ki zaroorat nahi", noRecipe="Jaise roz banate hain, waise hi banao.", whatToMake="Kya banana hai?",
           lunchDinner="3 log · Lunch + Dinner", start="Banana shuru karo", startSub="Saari cheezein, ek-ek karke", ingredients="Saamaan",
           method="Tareeka", tonight="Aaj raat ki taiyaari", next="Aage", prev="Peeche", finish="Poora", allDone="Aaj ka sab ho gaya!",
           allDoneSub="Bahut badhiya. Sone se pehle yeh kar do:", markDone="Ho gaya", isDone="Ho gaya", clear="Tick hatao",
           shopTitle="Hafte ki shopping", shopSub="3 log · 7 din · lagbhag quantity", bought="liya", rules="Roz ke rules",
           airFryer="Air fryer — temperature aur time", measure="Naap", soups="Soup — 4 recipes", nightPrep="Raat ki taiyaari — poora hafta",
           settings="Settings", language="Bhasha", textSize="Font size", done="Theek hai", backToDay="Din par wapas",
           langShort="Hing", dinner="dinner"),
   rules=[("Chicken:", "roz 750 g (3 log). **Air fryer 190°C, 10–12 minute** → **2 dabbe**: lunch + dinner."),
          ("Oil, ghee, butter:", "chammach se naap kar. Bottle se seedha nahi."),
          ("Doodh nahi:", "hamesha **skimmed milk powder**, garam paani mein ghol kar."),
          ("Air fryer:", "basket 2/3 se zyada mat bharo. Beech mein palto / shake karo."),
          ("Fridge:", "dinner ka khana aur bacha rice turant fridge mein.")],
   measure="tbsp = bada chammach · tsp = chhota chammach · katori = 150 ml",
   air=[("Chicken (har din)", "190°C", "10–12 min"), ("Aloo wedges (5 min ubaal ke baad)", "200°C", "15–18 min"),
        ("Shakarkandi wedges", "190–200°C", "15–18 min"), ("Gajar, shimla mirch", "190°C", "10–12 min")],
   diet=("Diet plate — mere liye", [("Chicken:", "mera poora hissa."), ("Dal / chana / rajma:", "1 katori."),
         ("Lunch:", "chawal / dalia / pasta / wedges — kul 1 katori. Dal-chana wale din **¾ katori**."),
         ("Dinner:", "pehle 1 bowl soup. Chawal / wedges — sirf **½ katori**."), ("Sabzi aur salad:", "2 katori — zyada bhi chalega.")]),
   hints={"Aloo wedges": "5 min ubaal → air fryer 200°C · 15–18 min", "Shakarkandi wedges": "Air fryer 190–200°C · 15–18 min",
          "Roasted gajar + shimla mirch": "Air fryer 190°C · 10–12 min"}),
 "en": dict(label="English", sample="What to cook today?",
   short=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], spices="Spices",
   ui=dict(appName="Kitchen Plan", week="Week", shop="Shopping", guide="Guide", today="Today", dishes="dishes", recipe="Recipe",
           noRecipeTitle="No recipe needed", noRecipe="Make it the usual way.", whatToMake="What to make",
           lunchDinner="3 people · Lunch + Dinner", start="Start cooking", startSub="All dishes, one by one", ingredients="Ingredients",
           method="Method", tonight="Tonight's prep", next="Next", prev="Back", finish="Finish", allDone="All done for today!",
           allDoneSub="Great work. Before bed, please:", markDone="Mark done", isDone="Done", clear="Clear ticks",
           shopTitle="Weekly shopping", shopSub="3 people · 7 days · approx.", bought="bought", rules="Daily rules",
           airFryer="Air fryer — temperature & time", measure="Measures", soups="Soups — 4 recipes", nightPrep="Night prep — whole week",
           settings="Settings", language="Language", textSize="Text size", done="Done", backToDay="Back to the day",
           langShort="EN", dinner="dinner"),
   rules=[("Chicken:", "750 g every day (3 people). **Air fryer 190°C, 10–12 min** → **2 boxes**: lunch + dinner."),
          ("Oil, ghee, butter:", "measure with a spoon. Never pour from the bottle."),
          ("No liquid milk:", "always **skimmed milk powder**, whisked into hot water."),
          ("Air fryer:", "fill the basket at most 2/3. Flip / shake halfway."),
          ("Fridge:", "dinner portions and leftover rice go in the fridge right away.")],
   measure="tbsp = big spoon (15 ml) · tsp = small spoon (5 ml) · katori = 150 ml",
   air=[("Chicken (every day)", "190°C", "10–12 min"), ("Potato wedges (after a 5-min boil)", "200°C", "15–18 min"),
        ("Sweet potato wedges", "190–200°C", "15–18 min"), ("Carrot, capsicum", "190°C", "10–12 min")],
   diet=("My plate", [("Chicken:", "my full share."), ("Dal / chana / rajma:", "1 katori."),
         ("Lunch:", "rice / dalia / pasta / wedges — 1 katori in total. **¾ katori** on dal-chana days."),
         ("Dinner:", "1 bowl of soup first. Rice / wedges — only **½ katori**."), ("Veg and salad:", "2 katori — more is fine.")]),
   hints={"Potato wedges": "Boil 5 min → air fryer 200°C · 15–18 min", "Sweet potato wedges": "Air fryer 190–200°C · 15–18 min",
          "Roasted carrot + capsicum": "Air fryer 190°C · 10–12 min"}),
}
COLORS = ["#0F766E", "#C2410C", "#4F46E5", "#BE123C", "#A16207", "#15803D", "#7C3AED"]

spec2 = importlib.util.spec_from_file_location("foods", HERE / "foods.py")
F = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(F)

# ---- online updates: the app checks this file (in the GitHub repo) each time it opens
VERSION = int(sys.argv[2]) if len(sys.argv) > 2 else 2026120401   # bump on every content change
APP_CODE = int(sys.argv[3]) if len(sys.argv) > 3 else 2           # = Android versionCode inside the APK
REMOTE = "https://raw.githubusercontent.com/avinashyadav641-hue/kitchen-plan/main/app/menu.json"

TUI = {  # tracker + update strings
 "hi": dict(tracker="ट्रैकर", trackerSub="सिर्फ़ मेरे लिए", eaten="खाया", left="बाकी", over="ज़्यादा", of="में से",
            protein="प्रोटीन", carbs="कार्ब्स", fat="फ़ैट", meals=["नाश्ता", "लंच", "वर्कआउट के बाद", "स्नैक", "डिनर"],
            add="जोड़ें", addTo="{m} में जोड़ें", search="खोजें…", todayMenu="उस दिन का मेन्यू", staples="रोज़ का", allFoods="सारी डिशें",
            custom="कुछ और (खुद लिखें)", per100="100 ग्राम में", per="1 {u} में", grams="ग्राम", save="सेव करें", remove="हटाएँ", name="नाम",
            week7="पिछले 7 दिन", avg="औसत", history="पुराने दिन", nothing="अभी कुछ नहीं लिखा", targets="लक्ष्य बदलें",
            targetKcal="कैलोरी लक्ष्य", targetP="प्रोटीन लक्ष्य (ग्राम)", menuUpdated="मेन्यू अपडेट हो गया", appUpdate="नया ऐप वर्ज़न आया है — अपडेट करें",
            katori="1 कटोरी", nutri="100 ग्राम ≈ {k} kcal · प्रोटीन {p} ग्राम",
            dataTitle="आपका डेटा", dataNote="सिर्फ़ इसी फ़ोन पर सेव है। हर बार कुछ लिखने पर बैकअप अपने-आप Download/KitchenPlan में बन जाता है।",
            lastBackup="आख़िरी बैकअप", noBackup="अभी कोई बैकअप नहीं", export="एक्सपोर्ट", restore="बैकअप वापस लाएँ",
            exportTitle="डेटा एक्सपोर्ट करें", exportNote="फ़ाइल कहाँ सेव करनी है, आप चुनेंगे — फ़ोन या Google Drive।",
            expMonth="इस महीने का — CSV (Excel / Sheets)", expAll="सारा डेटा — CSV", expBackup="पूरा बैकअप — वापस लाने के लिए (.json)",
            saved="सेव हो गया", restored="{n} दिन वापस आ गए", badFile="यह Kitchen Plan का बैकअप नहीं है"),
 "hl": dict(tracker="Tracker", trackerSub="Sirf mere liye", eaten="khaaya", left="baaki", over="zyada", of="mein se",
            protein="Protein", carbs="Carbs", fat="Fat", meals=["Nashta", "Lunch", "Workout ke baad", "Snack", "Dinner"],
            add="Jodo", addTo="{m} mein jodo", search="Dhoondo…", todayMenu="Us din ka menu", staples="Roz ka", allFoods="Saari dishes",
            custom="Kuch aur (khud likho)", per100="100 g mein", per="1 {u} mein", grams="gram", save="Save", remove="Hatao", name="Naam",
            week7="Pichhle 7 din", avg="average", history="Purane din", nothing="Abhi kuch nahi likha", targets="Target badlo",
            targetKcal="Calorie target", targetP="Protein target (g)", menuUpdated="Menu update ho gaya", appUpdate="Naya app version aaya hai — update karo",
            katori="1 katori", nutri="100 g ≈ {k} kcal · protein {p} g",
            dataTitle="Aapka data", dataNote="Sirf isi phone par save hai. Har entry ke baad backup apne-aap Download/KitchenPlan mein ban jaata hai.",
            lastBackup="Aakhri backup", noBackup="Abhi koi backup nahi", export="Export", restore="Backup wapas lao",
            exportTitle="Data export karo", exportNote="File kahan save karni hai, aap chunoge — phone ya Google Drive.",
            expMonth="Is mahine ka — CSV (Excel / Sheets)", expAll="Saara data — CSV", expBackup="Poora backup — wapas laane ke liye (.json)",
            saved="Save ho gaya", restored="{n} din wapas aa gaye", badFile="Yeh Kitchen Plan ka backup nahi hai"),
 "en": dict(tracker="Tracker", trackerSub="Just for me", eaten="eaten", left="left", over="over", of="of",
            protein="Protein", carbs="Carbs", fat="Fat", meals=["Breakfast", "Lunch", "Post-workout", "Snack", "Dinner"],
            add="Add", addTo="Add to {m}", search="Search…", todayMenu="That day's menu", staples="Daily staples", allFoods="All dishes",
            custom="Something else (type it in)", per100="per 100 g", per="per {u}", grams="grams", save="Save", remove="Delete", name="Name",
            week7="Last 7 days", avg="average", history="Earlier days", nothing="Nothing logged yet", targets="Edit targets",
            targetKcal="Calorie target", targetP="Protein target (g)", menuUpdated="Menu updated", appUpdate="New app version — tap to update",
            katori="1 katori", nutri="100 g ≈ {k} kcal · protein {p} g",
            dataTitle="Your data", dataNote="Saved only on this phone. Every time you log something, a backup is saved automatically to Download/KitchenPlan.",
            lastBackup="Last backup", noBackup="No backup yet", export="Export", restore="Restore backup",
            exportTitle="Export your data", exportNote="You choose where to save it — the phone or Google Drive.",
            expMonth="This month — CSV (Excel / Sheets)", expAll="Everything — CSV", expBackup="Full backup — for restoring (.json)",
            saved="Saved", restored="Restored {n} days", badFile="That's not a Kitchen Plan backup"),
}

spec4 = importlib.util.spec_from_file_location("weekb", HERE / "weekb.py")
WB = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(WB)
spec3 = importlib.util.spec_from_file_location("workout", HERE / "workout.py")
W = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(W)

TUI3 = {  # Week A / Week B
 "hi": dict(weekA="हफ़्ता A · देसी", weekB="हफ़्ता B · इंटरनेशनल", thisWeek="इस हफ़्ते", nextWeek="अगले हफ़्ते", swapWeek="इस हफ़्ते दूसरा मेन्यू चलाएँ"),
 "hl": dict(weekA="Week A · Desi", weekB="Week B · International", thisWeek="Is hafte", nextWeek="Agle hafte", swapWeek="Is hafte doosra menu chalao"),
 "en": dict(weekA="Week A · Indian", weekB="Week B · International", thisWeek="This week", nextWeek="Next week", swapWeek="Use the other menu this week"),
}

TUI2 = {  # planned meals, body weight, workout
 "hi": dict(tickAll="सब ✓", planNote="प्लान: {k} kcal · प्रोटीन {p} ग्राम", expGym="वर्कआउट — CSV", planned="प्लान", weight="वज़न", weightNote="सुबह, खाली पेट",
            avg7="7 दिन का औसत", gym="वर्कआउट", gymSub="6 दिन का रूटीन", rest="आराम का दिन", restNote="आराम, हल्की वॉक, स्ट्रेचिंग।",
            trainAnyway="फिर भी वर्कआउट करना है? चुनें:", sets="सेट", volume="वॉल्यूम", lastTime="पिछली बार", addSet="+ सेट", delSet="− सेट",
            addEx="एक्सरसाइज़ जोड़ें", editRoutine="रूटीन बदलें", primary="मुख्य", secondary="साथ में", noWorkout="अभी कोई वर्कआउट नहीं",
            reps="रेप्स", sec="सेकंड", weekDone="इस हफ़्ते", routineTitle="मेरा रूटीन", noneOpt="— आराम —", resetRoutine="शुरुआती रूटीन वापस लाएँ",
            routineNote="मुख्य मसल को ज़्यादा सेट (4), साथ वाले को 3। बदलने पर उस दिन की एक्सरसाइज़ नई बन जाती हैं।", workoutsHist="पिछले वर्कआउट"),
 "hl": dict(tickAll="Sab ✓", planNote="Plan: {k} kcal · protein {p} g", expGym="Workouts — CSV", planned="Plan", weight="Wazan", weightNote="Subah, khaali pet",
            avg7="7 din ka average", gym="Workout", gymSub="6 din ka routine", rest="Aaram ka din", restNote="Aaram, halki walk, stretching.",
            trainAnyway="Phir bhi workout karna hai? Chuno:", sets="Sets", volume="Volume", lastTime="Pichhli baar", addSet="+ Set", delSet="− Set",
            addEx="Exercise jodo", editRoutine="Routine badlo", primary="Main", secondary="Saath mein", noWorkout="Abhi koi workout nahi",
            reps="reps", sec="sec", weekDone="Is hafte", routineTitle="Mera routine", noneOpt="— Aaram —", resetRoutine="Shuru wala routine wapas lao",
            routineNote="Main muscle ke zyada sets (4), saath wale ke 3. Badalne par us din ki exercises nayi ban jaati hain.", workoutsHist="Pichhle workouts"),
 "en": dict(tickAll="All ✓", planNote="Plan: {k} kcal · protein {p} g", expGym="Workouts — CSV", planned="Plan", weight="Body weight", weightNote="Morning, empty stomach",
            avg7="7-day average", gym="Workout", gymSub="6-day routine", rest="Rest day", restNote="Rest, an easy walk, stretching.",
            trainAnyway="Training anyway? Pick a workout:", sets="Sets", volume="Volume", lastTime="Last time", addSet="+ Set", delSet="− Set",
            addEx="Add exercise", editRoutine="Edit routine", primary="Main", secondary="Also", noWorkout="No workouts yet",
            reps="reps", sec="sec", weekDone="This week", routineTitle="My routine", noneOpt="— Rest —", resetRoutine="Reset to the original routine",
            routineNote="The main muscle gets more sets (4), the second one 3. Changing a day rebuilds that day's exercises.", workoutsHist="Earlier workouts"),
}

def pack(code, DAYS, SOUPS, SHOP, when):
    X = EXTRA[code]; li = F.L3.index(code)
    def r(x):
        return dict(name=x["name"], kind=x["kind"], air=x["air"], ings=x["ings"], steps=x["steps"])
    days, foods, seen = [], [], set()
    for i, d in enumerate(DAYS):
        items = []
        assert len(d["make"]) == len(F.DAY_IDS[i]), (code, i)
        for x, fid in zip(d["make"], F.DAY_IDS[i]):
            n = F.nutrition(fid)
            if isinstance(x, dict):
                assert fid in F.BOOK, (code, fid)
                it = dict(name=x["name"], recipe=r(x))
            else:
                assert fid in F.SIMPLE, (code, fid)
                name, desc = (x if isinstance(x, tuple) else (x, ""))
                it = dict(name=name, recipe=dict(name=name, **F.simple_recipe(fid, code)), hint=X["hints"].get(name, ""))
                if desc: it["desc"] = desc
            it.update(id=fid, n=n)
            items.append(it)
            if fid not in seen:
                seen.add(fid); foods.append(dict(id=fid, name=it["name"], n=n))
        day = d["day"].title() if code == "hl" else d["day"]
        days.append(dict(day=day, alt=d["alt"], short=X["short"][i], color=COLORS[i], items=items, tonight=d["tonight"]))
    staples = [dict(id=fid, name=names[li], unit=units[li], g=g, n=dict(kcal=k, p=p, c=c, f=f), meal=F.FIXED_MEAL[fid])
               for fid, names, units, g, k, p, c, f in F.FIXED]
    shop = []
    for title, rows in SHOP:
        keep, spice = [], None
        for nm, q in rows:
            if ":" in nm and nm.split(":")[0].strip() in ("Masale", "मसाले", "Spices"):
                spice = [(sp.strip(), "") for sp in nm.split(":", 1)[1].split(",")]
            else:
                keep.append((nm, q))
        shop.append(dict(title=title, items=keep))
        if spice:
            shop.append(dict(title=X["spices"], items=spice))
    soups = [dict(r(sp), when=when(sp["when"])) for sp in SOUPS]
    return dict(code=code, label=X["label"], sample=X["sample"], ui=dict(X["ui"], **TUI[code], **TUI2[code], **TUI3[code]), days=days, soups=soups, shop=shop,
                foods=foods, staples=staples, rules=X["rules"], measure=X["measure"], air=X["air"],
                diet=dict(title=X["diet"][0], items=X["diet"][1]))

def pack_b(code, A):
    """Week B for one language. A = that language's packed Week A (for reused dishes and day names)."""
    li = WB.L3.index(code); byid = {it["id"]: it for d in A["days"] for it in d["items"]}
    days, extra = [], []
    for i, ids in enumerate(WB.DAYS_B):
        items = []
        for fid in ids:
            if fid in WB.DISHES:
                r = WB.recipe(fid, code); air = r["air"] if WB.DISHES[fid]["kind"] != "chicken" else ""
                it = dict(name=r["name"], recipe=r, hint=air, id=fid, n=WB.nutrition(fid))
                if fid not in {f["id"] for f in A["foods"]} and fid not in [e["id"] for e in extra]:
                    extra.append(dict(id=fid, name=r["name"], n=it["n"]))
            else:
                it = dict(byid[fid])
            items.append(it)
        a = A["days"][i]
        days.append(dict(day=a["day"], alt=a["alt"], short=a["short"], color=a["color"], theme=WB.THEMES[i][li],
                         items=items, tonight=WB.TONIGHT_B[i][li]))
    shop = [dict(title=t, items=[list(r) for r in rows]) for t, rows in WB.shopping(code)]
    when = {"b_lentil_soup": 0, "b_pumpkin_soup": 2, "b_minestrone": 3}
    soups = [dict(WB.recipe(k, code), when=A["days"][d]["day"] + " · " + WB.THEMES[d][li]) for k, d in when.items()]
    return days, shop, soups, extra

L_hl, D_hl, S_hl, SH_hl = b3.hinglish()
L_hi, D_hi, S_hi, SH_hi = b3.hindi()
D_en, S_en, SH_en = english()
LANGDATA = {
 "hi": pack("hi", D_hi, S_hi, SH_hi, L_hi["when"]),
 "hl": pack("hl", D_hl, S_hl, SH_hl, L_hl["when"]),
 "en": pack("en", D_en, S_en, SH_en, lambda d: f"{d} dinner"),
}
for code, L in LANGDATA.items():
    L["daysB"], L["shopB"], L["soupsB"], extra = pack_b(code, L)
    L["foods"] = L["foods"] + extra
# the three languages must line up item-for-item (ticks are stored by position)
shape = lambda L: ([[i["id"] for i in d["items"]] for d in L["days"]], [[len(i["recipe"]["ings"]) for i in d["items"]] for d in L["days"]],
                   [len(c["items"]) for c in L["shop"]], [f["id"] for f in L["foods"]],
                   [[i["id"] for i in d["items"]] for d in L["daysB"]], [len(c["items"]) for c in L["shopB"]])
assert shape(LANGDATA["hi"]) == shape(LANGDATA["hl"]) == shape(LANGDATA["en"]), "languages out of sync"
# my planned portions per weekday, meals in tracker order: breakfast, lunch, post-workout, snack, dinner
PLAN = [[F.plan_for(i)[m] for m in ("b", "l", "w", "s", "d")] for i in range(7)]
GYM = W.gym_data()
PLANB = [[WB.plan_for(i)[m] for m in ("b", "l", "w", "s", "d")] for i in range(7)]
WEEKS = dict(anchor="2026-12-21", anchorWeek="B")   # the week starting Mon 21 Dec 2026 is Week B; then they alternate
DATA = dict(version=VERSION, appCode=APP_CODE, remote=REMOTE, langs=LANGDATA, plan=PLAN, planB=PLANB, weeks=WEEKS, gym=GYM)

tpl = (HERE / "app_template.html").read_text(encoding="utf-8")
html = tpl.replace("__DATA__", json.dumps(DATA, ensure_ascii=False, separators=(",", ":")))
(OUT / "index.html").write_text(html, encoding="utf-8")
# the online copy: same content, served from the bucket
(OUT / "menu.json").write_text(json.dumps(dict(version=VERSION, langs=LANGDATA, plan=PLAN, planB=PLANB, weeks=WEEKS, gym=GYM,
                                               apk=dict(code=APP_CODE, url=REMOTE.rsplit("/", 1)[0] + "/KitchenPlan.apk")),
                                          ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print("wrote", OUT / "index.html", len(html) // 1024, "KB  + menu.json  version", VERSION, "app", APP_CODE)
