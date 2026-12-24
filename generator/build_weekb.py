#!/usr/bin/env python3
"""Cook's booklet for Week B (international), Hinglish + Hindi, same layout as Week A (build3.py).
Pages are fitted automatically: a recipe that doesn't fit moves to the next page of that day.
Usage: python3 build_weekb.py <out_dir>   ->  <out_dir>/wb_hl.html, wb_hi.html (+ _check versions while fitting)"""
import importlib.util, json, pathlib, re, subprocess, sys
HERE = pathlib.Path(__file__).parent
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
b3, WB, F = load("build3"), load("weekb"), load("foods")

PREP = {
 "hl": ("<b>Raat ki taiyaari:</b> Ravi (Week A) — 150 g kabuli chana + 800 g dahi latkao · Som — 120 g rajma + 400 g dahi · "
        "Mangal — 150 g kala chana + 700 g dahi · Budh — 60 g kabuli chana, keema · Guru — 120 g kabuli chana + 500 g dahi · "
        "Shukra — paneer · Shani — keema + paneer, 150 g dahi"),
 "hi": ("<b>रात की तैयारी:</b> रवि (हफ़्ता A) — 150 ग्राम काबुली चना + 800 ग्राम दही लटकाएँ · सोम — 120 ग्राम राजमा + 400 ग्राम दही · "
        "मंगल — 150 ग्राम काला चना + 700 ग्राम दही · बुध — 60 ग्राम काबुली चना, कीमा · गुरु — 120 ग्राम काबुली चना + 500 ग्राम दही · "
        "शुक्र — पनीर · शनि — कीमा + पनीर, 150 ग्राम दही"),
}

def week_b(code):
    """Labels + days + soups + shopping for one language, in build3's format."""
    li = WB.L3.index(code)
    L, DAYS_A, _, _ = (b3.hinglish if code == "hl" else b3.hindi)()
    L = dict(L)
    if code == "hl":
        L["front1"] = L["front1"].replace("7-Din Kitchen Plan</h1>", "7-Din Kitchen Plan · Week B</h1>").replace(
            "neeche us din ki <b>saari recipes</b>.", "neeche us din ki <b>saari recipes</b>. <b>Week B = international</b> — Week A ke saath har hafte badalta hai.")
        L.update(week="Hafte ka Menu — Week B (international)", soups="Soup — Week B", shop="Hafte ki Shopping List — Week B")
    else:
        L["front1"] = L["front1"].replace("7 दिन का किचन प्लान</h1>", "7 दिन का किचन प्लान · हफ़्ता B</h1>").replace(
            "नीचे उस दिन की <b>सारी रेसिपी</b>।", "नीचे उस दिन की <b>सारी रेसिपी</b>। <b>हफ़्ता B = इंटरनेशनल</b> — हफ़्ता A के साथ हर हफ़्ते बदलता है।")
        L.update(week="हफ़्ते का मेन्यू — हफ़्ता B (इंटरनेशनल)", soups="सूप — हफ़्ता B", shop="हफ़्ते की शॉपिंग लिस्ट — हफ़्ता B")
    L["foot"] = L["foot"] + (" · Week B" if code == "hl" else " · हफ़्ता B")
    L["prep"] = PREP[code]
    # names of reused Week A dishes, from the Week A booklet data
    names_a = {}
    for i, d in enumerate(DAYS_A):
        for x, fid in zip(d["make"], F.DAY_IDS[i]):
            names_a[fid] = x["name"] if isinstance(x, dict) else (x[0] if isinstance(x, tuple) else x)
    days = []
    for i, ids in enumerate(WB.DAYS_B):
        make = []
        for fid in ids:
            if fid in WB.DISHES and WB.DISHES[fid]["book"]:
                r = WB.recipe(fid, code)
                cols = "two" if WB.DISHES[fid]["kind"] == "chicken" else "three"
                make.append(b3.rec(r["name"], r["kind"], [tuple(x) for x in r["ings"]], r["steps"], r["air"], cols))
            elif fid in WB.DISHES:
                make.append(WB.DISHES[fid]["names"][li])
            else:
                make.append(names_a[fid])
        a = DAYS_A[i]
        days.append(dict(day=a["day"], alt=f'{a["alt"]} · {WB.THEMES[i][li]}', make=make, tonight=WB.TONIGHT_B[i][li], roomy=False))
    soups = []
    for k, d in (("b_lentil_soup", 0), ("b_pumpkin_soup", 2), ("b_minestrone", 3)):
        r = WB.recipe(k, code)
        soups.append(b3.rec(r["name"], r["kind"], [tuple(x) for x in r["ings"]], r["steps"], r["air"], when=DAYS_A[d]["alt" if code == "hl" else "day"]))
    shop = [(title, rows) for title, rows in WB.shopping(code)]
    title, rows = shop[-1]                                   # spices on one line, like Week A
    shop[-1] = (title, [(title + ": " + ", ".join(n for n, _ in rows), "")])
    return L, days, soups, shop

CHECK = r"""<script>window.addEventListener('load',()=>{const r=[];document.querySelectorAll('section.page').forEach((p,i)=>{
const f=p.querySelector('.foot');let b=0;[...p.children].forEach(c=>{if(c!==f)b=Math.max(b,c.getBoundingClientRect().bottom)});
r.push({i:i+1,day:p.dataset.day||"",chunk:+(p.dataset.chunk||0),over:Math.round(b-f.getBoundingClientRect().top)})});
const e=document.createElement('pre');e.id='report';e.textContent=JSON.stringify(r);document.body.appendChild(e)});</script>"""

def write(code, L, days, soups, shop, check):
    pages = [pg for pg in b3.render(L, days, soups, shop) if f'<h1>{b3.t(L["soups"])}</h1>' not in pg]   # soups are on their day pages
    extra = (b3.CSS_HI if code == "hi" else "") + (  # Week B's shopping list is longer: tighter rows so it stays on one page
        ".icard .ings{font-size:%s;line-height:1.24}.icard{padding:2mm 3mm 1.5mm;margin-bottom:2.2mm}.icard h4{margin-bottom:1mm}" % ("12.3pt" if code == "hi" else "11.5pt"))
    name = f"wb_{code}{'_check' if check else ''}.html"
    (OUT / name).write_text(f'<!doctype html><html lang="{L["lang"]}"><head><meta charset="utf-8"><title>{b3.t(L["title"])}</title>'
                            f'<style>{b3.CSS}{extra}</style></head><body>{"".join(pages)}{CHECK if check else ""}</body></html>', encoding="utf-8")
    return OUT / name

def measure(path):
    dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=4000", "--dump-dom", f"file://{path}"],
                         capture_output=True, text=True).stdout
    m = re.search(r'<pre id="report">(.*?)</pre>', dom, re.S)
    return json.loads(m.group(1).replace("&quot;", '"')) if m else None

def fit(code):
    L, days, soups, shop = week_b(code)
    nrec = [sum(isinstance(x, dict) for x in d["make"]) for d in days]
    cuts = {i: [] for i in range(len(days))}           # break positions per day
    for rnd in range(40):
        for i, d in enumerate(days):
            d["split"] = cuts[i]
        rep = measure(write(code, L, days, soups, shop, True))
        bad = [p for p in rep if p["over"] > -6]           # keep ~6 px of air above the footer
        if not bad:
            write(code, L, days, soups, shop, False)
            print(f"{code}: fits in {len(rep)} pages after {rnd} moves; splits:", {days[i]['day']: cuts[i] for i in cuts if cuts[i]})
            return
        moved = False
        for p in bad:
            if not p["day"]:
                print(f"{code}: page {p['i']} (not a day page) overflows by {p['over']} px"); continue
            i = next(k for k, d in enumerate(days) if b3.t(d["day"]) == p["day"])
            c = [0] + cuts[i] + [nrec[i]]
            a, b = c[p["chunk"]], c[p["chunk"] + 1]
            if b - a <= 1:
                print(f"{code}: {p['day']} page {p['chunk'] + 1} has one recipe and still overflows by {p['over']} px"); continue
            if b < nrec[i]:                                 # push this page's last recipe onto the next page
                cuts[i] = sorted(set(b - 1 if x == b else x for x in cuts[i]))
            else:                                           # last page of the day: start a new page
                cuts[i] = sorted(set(cuts[i] + [b - 1]))
            moved = True
            break                                           # re-measure after each move
        if not moved:
            write(code, L, days, soups, shop, False); print(f"{code}: stopped with overflow"); return
    print(f"{code}: gave up after 40 rounds")

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for code in ("hl", "hi"):
        fit(code)
