#!/usr/bin/env python3
"""Apply ALL verified CRITICAL, HIGH, MINOR clinical + India BMW 2016/2018 + MCQ cueing
fixes to the 6 new Day 1 playbooks & 9 new videos, plus merge 13 missing abbreviations."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "public" / "data"
NEW = DATA / "new"

# ─── 1. Fix day1.json (all 6 new playbooks) ───────────────────
d1_p = NEW / "day1.json"
d1 = json.loads(d1_p.read_text(encoding="utf-8"))
by_id = {s["id"]: s for s in d1["skills"]}

# d1-hand-gloves-antt
s16 = by_id["d1-hand-gloves-antt"]
s16["bmwNote"] = "Used exam/sterile gloves (non-chlorinated) → **Red** · Blood/body-fluid soiled gauze/cotton → **Yellow** · Clean paper wrapper → general/municipal waste."
s16["beforeYouTouch"][2] = "Choose **SOAP & WATER** (not alcohol gel!) if hands are visibly dirty, bloody, **after toilet**, or after **C. diff / norovirus / spore** exposure."
s16["tray"][0] = "**60–80% alcohol-based hand rub (ABHR, typically 70%)** OR antimicrobial soap + running water + paper towel"
s16["steps"][4] = "ANTT (Aseptic Non-Touch Technique): identify Key-Parts (syringe tip, cannula hub, needle) & Key-Sites (IV puncture, wound) — NEVER touch them even with **non-sterile/clean** gloves (use sterile gloves or strict non-touch!)."

# d1-ot-scrub-gown
s17 = by_id["d1-ot-scrub-gown"]
s17["gaugePill"] = "Scrub 2–5 min (India std 3–5) · Hands > Elbows · Table-to-Chest"
s17["bmwNote"] = "Blood-soaked disposable gown/mask/cap → **Yellow** · Used surgical gloves → **Red** · Clean sterile plastic/paper wraps → general/municipal waste."
s17["media"][1]["caption"] = "Sterile field zone: front of gown (chest to sterile table/waist level) + sleeves (2 in above elbow to cuff). Neckline, shoulders, back, axillae, cuffs once hands pass through & below table = NON-STERILE!"
s17["beforeYouTouch"][0] = "Know the 3 OT Zones: Unrestricted (street clothes), Semi-restricted (OT scrubs, cap, **dedicated OT footwear**), Restricted (**the operating room itself**: scrubs + cap + mask; sterile gown/gloves only when scrubbed)."
s17["steps"][1] = "3–5 min Surgical Scrub (WHO: 2–5 min): lather from fingertips → hands → forearms → 2 in above elbows using **soft sponge/lather — avoid abrasive bristle brushing of skin** (nail pick under nails only!)."
s17["steps"][5] = "Closed Gloving: through fabric-covered hands, lay 1st glove **palm-down, thumb-to-thumb, fingers pointing toward your elbow** over cuff, flip cuff over sleeve edge, slide fingers inside! Repeat for 2nd hand."
s17["steps"][6] = "Pass outer wrap tie tab to circulator, spin carefully, receive back & tie front. **Contaminated De-gowning (AORN/AST):** circulator unties back → pull **GOWN** forward off first (inside-out, keeping gloves on!) → peel **gloves** off last inside-out → wash hands!"

# d1-ppe-donning-doffing
s18 = by_id["d1-ppe-donning-doffing"]
s18["bmwNote"] = "Used disposable gown/N95/mask/cap → **Yellow** · Used gloves & disposable eye shields → **Red** · Reusable goggles/face shield → disinfect (70% alcohol or **0.5–1% sodium hypochlorite** per SOP); reusable cloth gown → linen laundry."
s18["steps"][1] = "DOFFING STEP 1 — **Gloves** (most contaminated! *Remove Gloves, Gown & Eye protection at the doorway/anteroom before exiting!*): peel inside-out using beak/skin-to-skin technique & discard (**Hand hygiene!**)."
s18["steps"][2] = "DOFFING STEP 2 — **Gown**: untie/break ties, peel away from shoulders/neck rolling **inside-out** into a tight ball without shaking; discard. (**Hand hygiene!**)"
s18["steps"][3] = "DOFFING STEP 3 — **Eye protection / Face shield**: lift from **clean back headband/earpieces** ONLY (never touch front visor!). Place in disinfect bin or discard. (**Hand hygiene** before lifting mask straps!)"
s18["steps"][4] = "DOFFING STEP 4 — **Mask / N95** (remove **OUTSIDE airborne room** with door closed!): grab **bottom strap first, then top strap** — NEVER touch the contaminated front filter! Discard immediately. *(Note: MoHFW/WHO order above; CDC alt. removes goggles before gown — always keep N95 LAST!)*"

# d1-ot-checklist-prep
s19 = by_id["d1-ot-checklist-prep"]
s19["bmwNote"] = "Prepping swabs/sponges (counted!) & disposable blood-soaked drapes → **Yellow** · Sharps/blades → **White** · Glass alcohol/antiseptic bottles → **Blue** · Contaminated plastic bottles → **Red** (clean uncontaminated wraps → general waste; expired liquid disinfectants → chemical/Yellow pre-treated)."
s19["tray"][1] = "**2% CHG–70% alcohol applicator** OR **aqueous 10% povidone-iodine *solution*** (**5% ophthalmic solution** for eyes!)"
s19["steps"][0] = "**SIGN IN (Before Anesthesia):** confirm ID, site marked, consent, **anesthesia machine & medication check**, pulse oximeter on, allergies, difficult airway/aspiration plan, risk of **>500 mL adult (>7 mL/kg pediatric)** blood loss (2 IVs + crossmatch!)."
s19["steps"][1] = "**Skin Prep:** choose **2% CHG–70% alcohol** (preferred for intact skin) OR **aqueous povidone-iodine *solution* (never detergent scrub!)** for mucosa/ears (avoid ototoxic CHG if perforated TM), **5% ophthalmic solution** for eyes, and diluted aqueous/saline per SOP for large open wounds/burns. *(In **preterm neonates**, follow NICU protocol — risk of alcohol/CHG skin burns & iodine thyroid suppression.)* Paint **center → outward** (prep dirty areas like umbilicus/groin/anus **LAST** with separate swab!)."
s19["steps"][2] = "**FIRE SAFETY:** let **alcohol-based prep AIR DRY COMPLETELY (≥3 min on hairless skin; longer in hair/folds!)** — **do NOT wipe prepped skin prematurely**, remove prep-soaked towels/absorbent pads & inspect underneath patient for pooling BEFORE energizing monopolar cautery!"
s19["steps"][4] = "**TIME OUT (Before Skin Incision):** entire team pauses — introduce roles, confirm patient/site/procedure, verify **prophylactic IV antibiotic given ≤60 min** *(vancomycin/fluoroquinolones start ≤120 min!)*, imaging displayed, sterility confirmed, critical steps reviewed."
s19["steps"][5] = "**SIGN OUT (Before Patient Leaves OT):** confirm exact procedure recorded, **sponge / needle / instrument counts CORRECT**, **specimen in 10% NBF accurately labeled** *(EXCEPT frozen section, culture, or lymphoma tissue — never in formalin!)* (name + ID + site — read aloud!), equipment issues & post-op recovery plan."

# d1-stethoscope-o2-tools
s20 = by_id["d1-stethoscope-o2-tools"]
s20["bmwNote"] = "Wipe stethoscope diaphragm/bell & penlight with 70% alcohol swab between every patient · **Used alcohol swab → Yellow** · Single-use O2 masks → **Red**."
s20["media"][1]["caption"] = "Non-Rebreather Mask (NRM): 10–15 L/min (~60–80% FiO2; up to ~85–90% with tight seal & dual one-way valves). Always PRE-FILL the reservoir bag before placing on patient!"
s20["media"][2]["caption"] = "Venturi mask gives fixed exact FiO2 regardless of breathing pattern (Blue 24%, White 28%, Orange 31%, Yellow 35%, Red 40%, Green 60%). **Always check the exact L/min stamped on the valve** — WHO/Branson chart above: 4/4/6/8/8/12 L/min vs Intersurgical/BTS: Blue 2 L, White 4 L, Orange 6 L, Yellow 8 L, Red 10 L, Green 15 L!"
s20["steps"][4] = "**O₂ Delivery Ladder:** **NC** (1–6 L/min, ~24–44% FiO2 — dry >4 L) → **Simple Mask** (**5–10 L/min**, ~40–60%; **NEVER <5 L** = CO2 rebreathing!) → **Venturi** (fixed 24–60% — COPD! *check valve L/min!*) → **NRM** (10–15 L/min, **~60–80%**, up to **~85–90%** w/ tight seal & dual valves — **pre-fill reservoir bag!**) → **HFNO / NIV / Intubation**."

# d1-bedside-cbg-ecg-tq
s21 = by_id["d1-bedside-cbg-ecg-tq"]
s21["steps"][0] = "**CBG (Glucometer):** clean **lateral fingertip pulp** (NOT sensitive center!), let alcohol DRY, prick once, **wipe away 1st drop** (diluted by tissue fluid/alcohol!), **do NOT squeeze/milk finger hard**, gently touch **2nd drop** to strip edge — dispose lancet directly into White sharps bin!"
s21["steps"][1] = "**CBG Action Rules:** **<70 mg/dL** (hypoglycemia!) — **awake & able to swallow safely**: **Rule of 15** (15 g fast carbs → recheck 15 min + follow w/ snack if meal >1 h!); drowsy/NPO: **IV 25% Dextrose 100 mL (or D10 250 mL — preferred peripherally over hyperosmolar D50!) STAT** + recheck! *(Give **Thiamine B1 FIRST** in malnourished/alcohol use!)* **>250 mg/dL + unwell**: check ketones + ABG (**DKA** vs **HHS** if >600 mg/dL & minimal ketones!)."
s21["steps"][3] = "**Arterial Tourniquet (Life-Threatening Limb Bleed):** apply **2–3 inches proximal to wound** (if site visible; **high & tight** only if obscured/massive, avoid joints!), twist windlass until **bleeding STOPS & distal pulse absent**, lock rod, **WRITE EXACT APPLICATION TIME** in marker (*target conversion <2 h by trained team; do NOT loosen in field if >6 h!*)."
s21["steps"][5] = "**ECG Rate Shortcuts:** **Regular rhythm:** `300 ÷ (# large boxes between R–R)` → **300 · 150 · 100 · 75 · 60 · 50 bpm** (or `1500 ÷ small boxes`!). **Irregular rhythm (AF):** count QRS complexes in **10-second full strip × 6** (or 6-s / 30 large boxes × 10)!"

d1_p.write_text(json.dumps(d1, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# ─── 2. Fix videos.json (9 new entries: remove ! / cueing + align NRM/PPE/dry time) ───
vp = NEW / "videos.json"
vd = json.loads(vp.read_text(encoding="utf-8"))
vmap = {v["id"]: v for v in vd["videos"]}

vmap["vid-open-gloving"]["checkpoint"]["options"] = [
    "The outer sterile palm",
    "The folded-back inner cuff only",
    "The fingertips",
    "The surgeon's gown front",
]
vmap["vid-ppe-don-doff"]["storyboard"][0]["caption"] = "Donning: Hand hygiene → Gown → Mask/N95 → Eye shield → Gloves. Doffing: Gloves → Gown → Hand hygiene → Eye → Hand hygiene → Mask (straps only, outside airborne room!) → Hand hygiene."
vmap["vid-ppe-don-doff"]["checkpoint"]["options"] = ["N95 mask", "Eye goggles", "Gloves", "Scrub cap"]
vmap["vid-ppe-don-doff"]["checkpoint"]["rationale"] = "Gloves carry the highest bioburden — peel off carefully without snapping, then gown, hygiene, eye, hygiene, mask (by straps, outside airborne room), hygiene! (CDC alt. removes goggles before gown; N95 always last!)"

vmap["vid-who-checklist"]["checkpoint"]["options"] = ["Sign In", "Time Out", "Sign Out", "Next morning ward round"]
vmap["vid-skin-prep-draping"]["storyboard"][0]["caption"] = "Prep clean-to-dirty; allow 2% CHG–70% alcohol to air dry fully (≥3 min on hairless skin; longer in hair/folds!) before firing electrocautery (OT fire risk!)."
vmap["vid-skin-prep-draping"]["checkpoint"]["options"] = [
    "Blot dry with sterile gauze and fire immediately",
    "Allow full air-drying (≥3 min on hairless skin) so alcohol vapor dissipates",
    "Pour extra saline over alcohol",
    "Leave pools in the umbilicus",
]
vmap["vid-o2-devices"]["storyboard"][0]["caption"] = "NC 1–6 L (24–44%) · Simple mask 5–10 L (min 5 L!) · NRM 10–15 L (~60–80%, up to ~85–90% w/ tight seal & dual valves) · Venturi fixed FiO2 (COPD 24–28% — check valve L/min!)."
vmap["vid-o2-devices"]["checkpoint"]["options"] = [
    "It turns off automatically",
    "Patient rebreathes exhaled CO2 inside the mask",
    "Causes immediate O2 toxicity",
    "Freezes the tubing",
]
vmap["vid-stethoscope-basics"]["checkpoint"]["options"] = [
    "Amplify S3/S4",
    "Stretch the skin into a diaphragm, missing low-pitched sounds",
    "Improve ear seal",
    "Double heart rate",
]
vmap["vid-pupils-rapd"]["checkpoint"]["options"] = [
    "Normal sleepiness",
    "Uncal (transtentorial) herniation compressing CN III",
    "Simple conjunctivitis",
    "Dehydration",
]
vmap["vid-pupils-rapd"]["checkpoint"]["rationale"] = "Acute unilateral fixed dilated pupil in head trauma = CN III compression from uncal herniation (EDH/SDH emergency!) — notify senior & arrange CT head immediately! *(Note: video covers afferent CN II/RAPD swinging flashlight test.)*"
vmap["vid-glucometer-cbg"]["checkpoint"]["options"] = [
    "Saves test strips",
    "Avoids dilution by tissue fluid or alcohol residue",
    "Stops bleeding faster",
    "Prevents hypoglycemia",
]
# Verify all 9 answerIndexes unchanged & in range
for vid in ("vid-open-gloving","vid-ppe-don-doff","vid-who-checklist","vid-skin-prep-draping","vid-o2-devices","vid-stethoscope-basics","vid-pupils-rapd","vid-glucometer-cbg","vid-ecg-speed-boxes"):
    cp = vmap[vid]["checkpoint"]
    assert 0 <= cp["answerIndex"] < len(cp["options"])
vp.write_text(json.dumps(vd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# ─── 3. Merge 13 missing abbreviations into abbreviations.json ───
ab_p = DATA / "abbreviations.json"
ab = json.loads(ab_p.read_text(encoding="utf-8"))
by_key = {r[0].lower(): r for r in ab}

ADD_ABBR = [
    ["D25", "25% Dextrose in Water", "Surgery", "Hypoglycemia IV rescue (100 mL = 25 g; preferred over D50 peripherally)"],
    ["D50", "50% Dextrose in Water", "Surgery", "Hyperosmolar hypoglycemia rescue (50 mL = 25 g; extravasation risk)"],
    ["VRE", "Vancomycin-Resistant Enterococci", "Clinical", "Contact-isolation hospital pathogen (gown + gloves + hand hygiene)"],
    ["PAPR", "Powered Air-Purifying Respirator", "Guidelines", "Airborne-precaution alternative when N95 fit fails (e.g. thick beard)"],
    ["NIOSH", "National Institute for Occupational Safety & Health", "Guidelines", "Certifies N95 particulate respirators"],
    ["HH", "Hand Hygiene", "Guidelines", "WHO 5 Moments: 20–30 s ABHR or 40–60 s soap & water"],
    ["bpm", "Beats per Minute", "Labs/Rad", "Heart/pulse rate unit (regular ECG: 300 ÷ large boxes)"],
    ["mV", "Millivolt", "Labs/Rad", "Standard ECG vertical calibration: 10 mm = 1 mV"],
    ["mm/s", "Millimeters per Second", "Labs/Rad", "Standard ECG paper speed: 25 mm/s (1 small box = 0.04 s)"],
    ["mm/mV", "Millimeters per Millivolt", "Labs/Rad", "Standard ECG voltage gain (2 large boxes = 1 mV)"],
    ["R–R", "R-wave to R-wave Interval", "Labs/Rad", "ECG interval between consecutive QRS peaks (rate & regularity)"],
    ["QC", "Quality Control", "Labs/Rad", "Routine calibration/strip check for glucometers & POC analyzers"],
    ["HHS", "Hyperosmolar Hyperglycemic State", "Clinical", "Severe hyperglycemia (>600 mg/dL), dehydration & minimal ketones"],
]
added_ab = 0
for row in ADD_ABBR:
    if row[0].lower() not in by_key:
        by_key[row[0].lower()] = row
        added_ab += 1
sorted_ab = sorted(by_key.values(), key=lambda r: r[0].lower())
ab_p.write_text(json.dumps(sorted_ab, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

print(f"DONE! Fixed 1 CRITICAL + 5 HIGH + MINOR + 8 video MCQ giveaways + +{added_ab} abbr (total {len(sorted_ab)})")
