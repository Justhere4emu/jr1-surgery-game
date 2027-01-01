#!/usr/bin/env python3
"""Apply all verified HIGH + MINOR clinical proofread fixes (post-0cad253),
restore truncated Day 1 instrument captions, clean raw ** in alt text,
and merge all missing clinical acronyms into public/data/abbreviations.json."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "public" / "data"
NEW = DATA / "new"

def replace_exact(fn: str, old: str, new: str) -> None:
    p = NEW / fn
    txt = p.read_text(encoding="utf-8")
    assert old in txt, f"MISSING target in {fn}:\n{old[:120]}"
    txt = txt.replace(old, new, 1)
    p.write_text(txt, encoding="utf-8")

def strip_md(s: str) -> str:
    return re.sub(r"\*\*([^*]+)\*\*", r"\1", s)

# ─── 1. pack_new_organ_specialties_a.json ─────────────────────
replace_exact(
    "pack_new_organ_specialties_a.json",
    "Sublingual/Minor salivary glands ~70–90% malignant!",
    "Sublingual ~70–90% malignant; Minor salivary glands ~50–60% (varies by site)!"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "Sublingual / minor salivary glands (~70–90% malignant)",
    "Sublingual gland (~70–90% malignant; minor glands ~50–60%)"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "**Lingual nerve** (superior to Wharton's duct)",
    "**Lingual nerve** (loops superior, lateral, then inferior/medial to Wharton's duct — 'double-crossing')"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "Radiopaque salivary stone visible at the submandibular (Wharton's) duct orifice (arrow)",
    "Calcified salivary stone visible at the submandibular (Wharton's) duct orifice (arrow)"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "**Erb's point** (posterior border of SCM where great auricular/lesser occipital/transverse cervical/SAN emerge — SAN exits ~1 cm superior to Erb's point).",
    "**Erb's point** (posterior border of SCM where great auricular, lesser occipital, transverse cervical & supraclavicular nerves emerge — SAN exits ~1 cm superior to Erb's point)."
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "(adrenocortical carcinoma risk rises sharply at **>4 cm** or **>10–20 HU** on non-contrast CT with delayed washout)",
    "(**≤10 HU** = benign lipid-rich adenoma; **11–20 HU & <4 cm** = low-risk indeterminate; **>20 HU or ≥4 cm** with **slow/poor washout** raises ACC risk per ESE/ENSAT 2023)"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "Fasting glucose <50 + neuroglycopenic symptoms + relief with glucose",
    "Fasting plasma glucose <55 mg/dL + neuroglycopenic symptoms + relief with glucose"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "fasting gastrin >1,000 + pH <2",
    "fasting gastrin >1,000 + pH <2 (measured off PPI under supervision!)"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "mild nasal congestion & orthostasis (well α-blocked!) | HR 96",
    "mild nasal congestion & orthostasis (well α-blocked!) | HR 72"
)
# AAST 2018 Spleen Grade III/IV/V
replace_exact(
    "pack_new_organ_specialties_a.json",
    '"Subcapsular **>50%**, expanding/ruptured, OR tear **>3 cm** depth"',
    '"Subcapsular **>50%**, expanding/ruptured, intraparenchymal **≥5 cm**, OR tear **>3 cm** depth"'
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    '"Active bleeding / **vascular injury** or **>25% devascularization**"',
    '"Vascular injury (pseudoaneurysm/AVF), **active bleeding confined WITHIN capsule**, OR **>25% devascularization**"'
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    '"**Shattered spleen** or hilar vascular injury with devascularized spleen"',
    '"**Active bleeding extending BEYOND capsule into peritoneum**, **shattered spleen**, OR hilar vascular injury devascularizing spleen"'
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "**India #1 non-cirrhotic cause = EHPVO**",
    "**India #1 pediatric/young-adult non-cirrhotic cause = EHPVO** *(adults also NCPF!)*"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "thrombocytosis (often peaks >10 lakh/mm³ day 7–14)",
    "thrombocytosis (typically peaks ~5–10 lakh/mm³ day 7–14)"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "**IV terlipressin/octreotide**, **IV ceftriaxone**, **endoscopic band ligation (EVL) within 12 h**",
    "**IV terlipressin/octreotide/somatostatin** *(caution terlipressin in severe hypoxemia/IHD!)*, **IV ceftriaxone**, **endoscopic band ligation (EVL) within 12 h**"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "(Hb target 7–8 g/dL!)",
    "(start PRBC if Hb <7, target 7–9 g/dL — Baveno VII!)"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "**Partial nephrectomy** (T1a ≤4 cm) or **radical nephrectomy**",
    "**Partial nephrectomy** (T1a ≤4 cm; also T1b 4–7 cm when feasible!) or **radical nephrectomy**"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "**Corporal aspiration/irrigation + intracavernosal phenylephrine** (emergency!)",
    "**Corporal aspiration/irrigation + intracavernosal phenylephrine** *(monitor BP/HR; distal shunt if refractory!)*"
)
replace_exact(
    "pack_new_organ_specialties_a.json",
    "High-risk **NMIBC** receives **intravesical BCG** (reduces recurrence & progression).",
    "High-risk **NMIBC** receives **re-TURBT** (for T1 or missing detrusor muscle!) followed by **intravesical BCG**."
)

# ─── 2. pack_new_organ_specialties_b.json ─────────────────────
replace_exact(
    "pack_new_organ_specialties_b.json",
    "**ENE (extranodal extension)** upstages N-category to N2a/N3b",
    "**ENE (extranodal extension)** upstages N-category (**cN3b** if clinically overt; **pN2a** single ≤3 cm or **pN3b** >3 cm/multiple/contralateral)"
)
# Traumatic vs medical cardiac tamponade (ATLS 11e)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "→ **emergent pericardiocentesis / subxiphoid window**!",
    "→ **Medical:** echo-guided pericardiocentesis · **Traumatic:** **emergent surgical decompression** (window/thoracotomy/sternotomy; needle ONLY a bridge if no OR!)!"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "**Emergency subxiphoid pericardiocentesis** / pericardial window",
    "**Medical:** echo-guided pericardiocentesis · **Traumatic:** emergent surgical decompression (pericardiocentesis = temporizing bridge only!)"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "**Type B** (descending): **β-block first (HR ≤60)**",
    "**Type B** (descending): **β-block first (HR ≤60)** *(TEVAR if complicated: malperfusion/rupture/refractory pain)*"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "Activate MTP + TXA and call cardiothoracic/trauma surgeon STAT",
    "Activate MTP + TXA (if within 3 h of injury!) and call cardiothoracic/trauma surgeon STAT"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "1: ICD+Abx · 2: VATS/fibrinolytics · 3: **Decortication**",
    "1: small-bore ICD (≤14F) + Abx · 2: VATS / tPA+DNase · 3: **Decortication**"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "**Gardner syndrome (FAP / APC)**; β-catenin+; locally aggressive",
    "**FAP/Gardner (APC)** or sporadic (**CTNNB1**); β-catenin+; locally aggressive"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "**NO lymphadenectomy**, **imatinib** for high risk",
    "**NO routine lymphadenectomy** *(rare SDH-deficient exception)*, **imatinib** *(watch PDGFRA D842V resistance!)*"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "**Sacral** → gluteus maximus flap · **Ischial** → posterior thigh / hamstring / SGAP",
    "**Sacral** → gluteus maximus / **SGAP** · **Ischial** → posterior thigh / hamstring / **IGAP**"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "**Pressure Ulcer Staging (NPUAP/EPUAP):**",
    "**Pressure Injury Staging (NPIAP/EPUAP — also Unstageable & DTPI):**"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "90° = 120%**!",
    "90° = 120%** *(theoretical gains; angles >60° are rarely used as single flaps due to tension/tip necrosis!)*!"
)
replace_exact(
    "pack_new_organ_specialties_b.json",
    "Which **3 structures** form the **trauma 'Lethal Triad'**",
    "Which **3 physiological derangements** form the **trauma 'Lethal Triad'**"
)

# ─── 3. pack_new_hand_peds_extras.json ────────────────────────
replace_exact(
    "pack_new_hand_peds_extras.json",
    "**Median** = *ape hand / hand of benediction* (`Phalen / OK sign — AIN!`)",
    "**Median** = *ape hand* (low static) / *hand of benediction* (high, on fist!) · `Phalen / OK sign — AIN!`"
)
replace_exact(
    "pack_new_hand_peds_extras.json",
    "**OK sign failure (AIN = FPL + FDP index)**, volar 3½ digits sensory",
    "**OK sign failure (AIN = FPL + FDP index + PQ)**, volar 3½ digits sensory"
)
replace_exact(
    "pack_new_hand_peds_extras.json",
    "**Card test** (interossei), volar 1½ digits",
    "**Card test** (palmar interossei), volar (± dorsal if above Guyon) 1½ digits"
)
replace_exact(
    "pack_new_hand_peds_extras.json",
    "until proven otherwise! → **Upper GI contrast**",
    "until proven otherwise! → **If stable:** **Upper GI contrast** *(unstable/peritonitic → straight to OT!)*"
)
replace_exact(
    "pack_new_hand_peds_extras.json",
    "Rectal biopsy showing **absent ganglion cells** in Auerbach/Meissner plexuses (+ hypertrophied AChE nerve fibers)",
    "Rectal biopsy (≥2 cm above dentate line!) showing **absent ganglion cells** (suction = Meissner; full-thickness = Auerbach + ↑AChE fibers)"
)

# ─── 4. pack_new_jr1_jr2_gems.json ────────────────────────────
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "**Bupivacaine plain** = **2–2.5 mg/kg** (with epi **3 mg/kg**).",
    "**Bupivacaine plain** = **2–2.5 mg/kg** (max ~175 mg; w/ epi **3 mg/kg**, max ~225 mg)."
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "**1st-line: Oral Vancomycin or Fidaxomicin** (stop offending abx!). **Fulminant/toxic megacolon**: **subtotal colectomy + end ileostomy!**",
    "**1st-line (IDSA 2021):** **Fidaxomicin preferred** (PO 200 mg BID ×10 d) or **oral Vancomycin 125 mg QID ×10 d** (accessible Indian standard). **Fulminant/ileus:** **PO/NG vanc 500 mg QID + IV metronidazole 500 mg q8h** (± rectal vanc); toxic megacolon/perforation → **subtotal colectomy + end ileostomy!**"
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "pull on **full expiration / Valsalva**",
    "pull on **full expiration / Valsalva** *(BTS 2023 accepts end-inspiration or end-expiration!)*"
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "`60 kg × 4.5 mg/kg = 270 mg`. Since **2% = 20 mg/mL**, `270 ÷ 20 = 13.5 mL`!",
    "`60 kg × 4.5 mg/kg = 270 mg` → **`13.5 mL` of 2%** (`20 mg/mL`). *(Note: conservative BNF/Indian anesthesia limit = **3 mg/kg plain** → `9 mL` of 2% for 60 kg!)*"
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "**20% Lipid Emulsion (Intralipid)** — `1.5 mL/kg` bolus over 1 min followed by `0.25 mL/kg/min` infusion!",
    "**20% Lipid Emulsion (Intralipid, ASRA 2020/2023)** — **<70 kg:** `1.5 mL/kg` bolus over **2–3 min**, then `0.25 mL/kg/min`; **≥70 kg:** ~**100 mL** bolus over 2–3 min, then ~**250 mL** over 15–20 min (max ~**12 mL/kg**!)."
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "Avoid **lidocaine/propofol/vasopressin/large adrenaline (>1 mcg/kg) boluses**",
    "Avoid **lidocaine, CCBs, β-blockers, propofol, vasopressin & large adrenaline (>1 mcg/kg) boluses**"
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "(*AFP >400 + arterial wash-in / portal venous washout on triphasic CT = diagnostic — no biopsy needed!*)",
    "(*Cirrhotic liver, lesion ≥1 cm: APHE + portal venous/delayed washout [LI-RADS 5] = diagnostic — no biopsy needed! AFP ≥400 alone is no longer diagnostic [AASLD 2023].*)"
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "BMI ≥40 (or ≥35 w/ comorbidity; **Indian cutoffs lower: ≥37.5 / ≥32.5!**)",
    "Indian **OSSI**: **≥37.5** (± comorbidity) or **32.5–37.4** w/ comorbidity *(**ASMBS/IFSO 2022 global:** ≥35 / ≥30)*"
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    '"Sleeve gastrectomy worsens GERD; RYGB improves GERD!"',
    '"Sleeve gastrectomy (worsens) vs RYGB (improves)"'
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    '"RYGB always worsens GERD"',
    '"RYGB (worsens) vs Sleeve gastrectomy (improves)"'
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    '"Both worsen GERD equally"',
    '"BPD-DS (improves) vs Sleeve gastrectomy (improves)"'
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    '"Neither affects reflux"',
    '"Adjustable band (improves) vs RYGB (worsens)"'
)
# AAST 2018 Liver & Kidney
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    '"I <10%/<1 cm · II 10–50%/1–3 cm · III >50%/>3 cm · IV 25–75% lobe · V >75% lobe / juxtahepatic IVC"',
    '"I <10%/<1 cm · II 10–50%/1–3 cm · III >50%/>3 cm **or contained bleed** · IV 25–75% lobe **or free peritoneal bleed** · V >75% lobe / **juxtahepatic venous (IVC/major hepatic v.)**"'
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    '"I contusion/hematoma · II <1 cm no collecting · III >1 cm no urine leak · IV **collecting system/vascular injury** · V **shattered/avulsed**"',
    '"I contusion · II **≤1 cm** no urine leak · III >1 cm **or contained bleed (inside Gerota)** · IV **urinary extravasation / UPJ / segmental vessel / bleed beyond Gerota** · V **main vessel/hilar avulsion or shattered kidney**"'
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "**NO atherosclerosis risk**",
    "**NO atherosclerotic risk factors other than smoking** (no DM/HTN/dyslipidemia)"
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "Renal ≤2 cm: **ESWL/RIRS** · **>2 cm/staghorn: PCNL**",
    "Renal ≤2 cm: **ESWL/RIRS** *(lower pole 1–2 cm: **RIRS/PCNL** favored!)* · **>2 cm/staghorn: PCNL**"
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    '"Age <65 years (that\'s Canadian C-Spine Rule!)"',
    '"Age <65 years"'
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    "**aggregate ≥5–6**",
    "**aggregate 5–6**"
)
replace_exact(
    "pack_new_jr1_jr2_gems.json",
    '"Aggregate ≥5–6 (OR single parameter = 3!)"',
    '"Aggregate 5–6 (OR single parameter = 3!)"'
)

# ─── 5. Core / P4-P6 / Ward packs ─────────────────────────────
replace_exact(
    "pack_new_core_surgery.json",
    "**SCOOP** (Swelling, Clear wound, Open skin & **deep strap muscles**, O2, Prepare OT)",
    "**SCOOP** (**S**kin exposure, **C**ut sutures, **O**pen skin, **O**pen strap muscles, **P**ack wound — DAS/BAETS/ENT UK 2022!)"
)
replace_exact(
    "pack_new_core_surgery.json",
    "Which **scolicidal drug** is given BEFORE and AFTER **PAIR**",
    "Which **systemic anthelmintic (anti-parasitic) drug** is given BEFORE and AFTER **PAIR**"
)
replace_exact(
    "pack_new_core_surgery.json",
    "Rapid growth >4–5 cm with leaf-like clefts & stromal hypercellularity",
    "Rapid growth (>4–5 cm) — histology shows leaf-like clefts & stromal hypercellularity"
)
replace_exact(
    "pack_new_core_surgery.json",
    "behind the rectus abdominis muscle, anterior to the posterior rectus sheath!",
    "behind the rectus abdominis muscle, anterior to the posterior rectus sheath *(above the arcuate line; anterior to transversalis fascia below it)*!"
)
replace_exact(
    "pack_new_core_surgery.json",
    '"0.9–1.2",\n            ">1.3–1.4"',
    '"0.9–1.2",\n            ">1.4"'
)
replace_exact(
    "pack_new_core_surgery.json",
    "**>1.3–1.4 calcified/non-compressible**",
    "**>1.4 calcified/non-compressible** *(AHA/ACC & ESVS 2024; older texts >1.3)*"
)
replace_exact(
    "pack_new_p4_p6_deep.json",
    "**motor weakness + sensory loss + absent arterial AND venous Doppler signals**",
    "**profound paralysis (rigor) + profound anesthesia + absent arterial AND venous Doppler signals**"
)
replace_exact(
    "pack_new_p4_p6_deep.json",
    "**SBP ≥100–110 mmHg**",
    "**SBP ≥100 mmHg** (50–69 y) / **≥110 mmHg** (15–49 or >70 y)"
)
replace_exact(
    "pack_new_ward_and_specialties.json",
    "replace ~50% of excess urine output (avoid hypovolemia + hypokalemia!)",
    "replace ~50% of the previous hour's urine output (e.g., 0.45% NS/balanced crystalloid) when >200 mL/h × ≥2 h!"
)
replace_exact(
    "pack_new_ward_and_specialties.json",
    "replace **~50% (partial) of hourly output** if ongoing/pathologic with serial electrolytes!",
    "replace **~50% of the previous hour's urine output** if >200 mL/h × ≥2 h with serial electrolytes!"
)
replace_exact(
    "pack_new_ward_and_specialties.json",
    "(most common & deadliest flap failure; worse than arterial insufficiency)",
    "(most common free-flap compromise; both venous and arterial thrombosis cause necrosis if delayed)"
)

# ─── 6. day1.json: NEWS2 pill, laryngectomy check, full instrument captions, strip ** in alt/captions ───
inst_data = json.loads((NEW / "instruments.json").read_text(encoding="utf-8"))
inst_by_src = {it["media"]["src"]: it for it in inst_data["instruments"] if it.get("media", {}).get("src")}

d1_p = NEW / "day1.json"
d1 = json.loads(d1_p.read_text(encoding="utf-8"))
for sk in d1["skills"]:
    if sk["id"] == "d1-vitals-news2":
        sk["gaugePill"] = "RR 12–20 · SpO2 ≥96% (Scale 1; COPD 88–92%) · SBP 111–219 · HR 51–90 · T 36.1–38.0°C"
        sk["steps"] = [
            s.replace("fever ≥38.0°C / hypothermia <36.0°C = red flag!", "SIRS alert ≥38.0°C / <36.0°C; NEWS2 red = ≤35.0°C!")
            for s in sk["steps"]
        ]
    if sk["id"] == "d1-trach-icd-care":
        sk["steps"] = [
            "Fresh (<7 d) Dislodged Trach: give 100% O2 to face + stoma, call ENT/anesthesia STAT, confirm patent upper airway (if **total laryngectomy** → oxygenate/intubate via STOMA only, oral ETT is impossible!) and prepare oral ETT intubation — NO blind forcing!"
            if s.startswith("Fresh (<7 d) Dislodged Trach:") else s
            for s in sk["steps"]
        ]
        sk["indianWardPitfalls"] = [
            p.replace("ONLY 13.5 mL (270 mg)", "13.5 mL (270 mg; conservative BNF/Indian anesthesia 3 mg/kg limit = ONLY 9 mL / 180 mg!)")
            for p in sk["indianWardPitfalls"]
        ]
    # Restore full un-truncated instrument captions & strip raw ** in plain-text alt/caption
    for md in sk.get("media", []):
        if md.get("src") in inst_by_src and md.get("caption"):
            it = inst_by_src[md["src"]]
            cap = f"{it['name']}: {strip_md(it.get('howToRemember', ''))}"
            if md["src"].endswith("inst_tracheostomy.webp"):
                cap += " (Note: metallic Jackson tube shown is uncuffed with no 15 mm AMBU connector!)"
            md["caption"] = cap
        if "alt" in md:
            md["alt"] = strip_md(md["alt"])
        if "caption" in md:
            md["caption"] = strip_md(md["caption"])
d1_p.write_text(json.dumps(d1, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# ─── 7. videos.json metadata polish ───────────────────────────
vp = NEW / "videos.json"
vd = json.loads(vp.read_text(encoding="utf-8"))
for v in vd["videos"]:
    if v["id"] == "vid-vac-dressing":
        v["durationLabel"] = "<1 min (Short)"
    elif v["id"] == "vid-trach-care":
        v["searchQuery"] = "Level Up RN tracheostomy care and suctioning"
        v["checkpoint"]["rationale"] = "Fresh tracts (<7–10 days) are immature — blind pushing creates a fatal false pretracheal passage! (If total laryngectomy, oxygenate/intubate via STOMA only.)"
    elif v["id"] == "vid-observations-news2":
        v["checkpoint"]["prompt"] = "Which **single parameter score** on NEWS2 mandates an urgent bedside clinician review even when the aggregate total is low (e.g., 3)?"
vp.write_text(json.dumps(vd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# ─── 8. Merge all missing clinical acronyms into abbreviations.json ───
ab_p = DATA / "abbreviations.json"
ab = json.loads(ab_p.read_text(encoding="utf-8"))
by_key = {r[0].lower(): r for r in ab}

# Dual-meaning enrichments
enrich = {
    "crt": ["CRT", "Capillary Refill Time / Chemoradiotherapy", "Clinical", "Context-dependent: bedside perfusion (<2 s normal) or oncology concurrent chemo-RT"],
    "om": ["OM", "Osteomyelitis / Otitis Media", "Clinical", "Context-dependent: bone infection (Wagner 3) or cleft-palate middle-ear effusion"],
    "la": ["LA", "Local Anesthetic / Left Atrium", "Surgery", "Context-dependent: lignocaine/bupivacaine max doses, or cardiac chamber"],
    "tv": ["TV", "Tidal Volume", "Labs/Rad", "ARDSnet lung-protective target: 6 mL/kg PBW"],
    "tt": ["TT", "Tetanus Toxoid", "Surgery", "Active tetanus immunization (pair with TIG in dirty wound + <3/unknown doses!)"],
}
for k, val in enrich.items():
    by_key[k] = val

MISSING_ABBR = [
    ["AAST", "American Association for the Surgery of Trauma", "Guidelines", "Solid-organ trauma injury grading scales (2018: spleen, liver, kidney I–V)"],
    ["ACVPU", "Alert, Confusion, Verbal, Pain, Unresponsive", "Clinical", "NEWS2 consciousness scale (adds new Confusion vs AVPU)"],
    ["AMBU", "Artificial Manual Breathing Unit (BVM)", "Surgery", "Bag-valve-mask resuscitator for manual ventilation"],
    ["APC", "Adenomatous Polyposis Coli Gene", "Labs/Rad", "Mutated in FAP / Gardner syndrome & FAP-associated desmoid tumors"],
    ["ASRA", "American Society of Regional Anesthesia & Pain Medicine", "Guidelines", "LAST 20% Intralipid checklist (2020/2023)"],
    ["BSC", "Best Supportive Care", "Surgery", "Palliative/symptom-directed care for BCLC Stage D HCC / end-stage disease"],
    ["BVM", "Bag-Valve-Mask (AMBU)", "Surgery", "Manual ventilation device (1 breath q6s / 10/min in arrest!)"],
    ["CCB", "Calcium Channel Blocker", "Surgery", "e.g. nifedipine (Raynaud's); avoid in LAST arrest"],
    ["CD117", "Cluster of Differentiation 117 (c-KIT)", "Labs/Rad", "Signature IHC marker for Gastrointestinal Stromal Tumor (GIST)"],
    ["CDH1", "Cadherin-1 (E-cadherin) Gene", "Labs/Rad", "Mutated in hereditary/diffuse signet-ring gastric carcinoma"],
    ["CFU", "Colony-Forming Unit", "Labs/Rad", "Quantitative wound/urine bacterial count (e.g. >10⁵ CFU/mL)"],
    ["CIS", "Carcinoma in Situ", "Clinical", "High-grade non-invasive neoplasia (e.g., bladder NMIBC treated w/ BCG)"],
    ["CSPH", "Clinically Significant Portal Hypertension", "Clinical", "HVPG ≥10 mmHg (varices bleed ≥12 mmHg)"],
    ["DNB", "Diplomate of National Board", "Law/Regional", "NBEMS postgraduate broad-specialty residency qualification in India"],
    ["DJ", "Double-J Ureteric Stent", "Surgery", "Internal ureteric stent for decompression/pyonephrosis (track removal date!)"],
    ["DOG1", "Discovered on GIST-1", "Labs/Rad", "High-sensitivity IHC marker confirming GIST alongside CD117"],
    ["DTPI", "Deep Tissue Pressure Injury", "Clinical", "NPIAP category: intact/non-intact purple/maroon pressure injury"],
    ["EBV", "Epstein-Barr Virus", "Clinical", "Linked to nasopharyngeal carcinoma & select lymphomas"],
    ["ECA", "External Carotid Artery", "Clinical", "Splayed from ICA by carotid body tumor (Lyre sign)"],
    ["ESE", "European Society of Endocrinology", "Guidelines", "2023 adrenal incidentaloma guideline (w/ ENSAT)"],
    ["ENSAT", "European Network for the Study of Adrenal Tumors", "Guidelines", "2023 adrenal incidentaloma & ACC guideline"],
    ["FAP", "Familial Adenomatous Polyposis", "Clinical", "APC mutation; ~100% colorectal cancer risk + desmoid tumors"],
    ["FPL", "Flexor Pollicis Longus", "Surgery", "Median/AIN-innervated thumb IP flexor (compensates in Froment's sign)"],
    ["GTN", "Glyceryl Trinitrate (Nitroglycerin)", "Surgery", "Topical ointment for chronic anal fissure relaxation"],
    ["HDU", "High Dependency Unit", "Surgery", "Step-down ICU care (e.g., Grade III splenic trauma NOM monitoring)"],
    ["HPE", "Histopathological Examination", "Labs/Rad", "Definitive tissue pathology report (always track pending HPE at discharge!)"],
    ["HPV", "Human Papillomavirus", "Clinical", "Linked to oropharyngeal SCC (cystic neck met!), cervical & penile Ca"],
    ["HU", "Hounsfield Unit", "Labs/Rad", "CT attenuation scale (≤10 HU = lipid-rich benign adrenal adenoma)"],
    ["ICA", "Internal Carotid Artery", "Clinical", "Splayed from ECA by carotid body paraganglioma (Lyre sign)"],
    ["IGAP", "Inferior Gluteal Artery Perforator Flap", "Surgery", "Perforator flap for ischial pressure injuries (vs SGAP for sacral!)"],
    ["IJ", "Internal Jugular Vein", "Surgery", "Preferred CVC site (US-guided); remove supine/Trendelenburg"],
    ["ISUP", "International Society of Urological Pathology", "Guidelines", "Prostate cancer Grade Groups (1–5) mapped from Gleason score"],
    ["IUD", "Intrauterine Device", "Surgery", "Associated with pelvic Actinomyces israelii infection"],
    ["IWGDF", "International Working Group on the Diabetic Foot", "Guidelines", "Global diabetic foot ulcer & offloading guidelines"],
    ["JR2", "Junior Resident Year 2", "Law/Regional", "Second-year postgraduate surgical resident in India"],
    ["LI-RADS", "Liver Imaging Reporting & Data System", "Guidelines", "Standardized CT/MRI HCC diagnosis (LR-5 = definitive without biopsy!)"],
    ["LUTS", "Lower Urinary Tract Symptoms", "Clinical", "Storage/voiding symptoms typical of BPH/obstruction"],
    ["MASLD", "Metabolic Dysfunction-Associated Steatotic Liver Disease", "Clinical", "Updated term replacing NAFLD (cirrhosis/HCC risk)"],
    ["MBBS", "Bachelor of Medicine, Bachelor of Surgery", "Law/Regional", "Primary medical qualification in India/Commonwealth"],
    ["MMA", "Middle Meningeal Artery", "Clinical", "Rupture causes acute Epidural Hematoma (EDH, biconvex CT)"],
    ["MTC", "Medullary Thyroid Carcinoma", "Clinical", "Parafollicular C-cell calcitonin tumor (MEN 2A/2B, RET mutation)"],
    ["NACT", "Neoadjuvant Chemotherapy", "Surgery", "Pre-op systemic therapy (e.g., TNBC, HER2+, IBC T4d)"],
    ["NBEMS", "National Board of Examinations in Medical Sciences", "Law/Regional", "Governing body for DNB/DrNB residencies in India"],
    ["NICU", "Neonatal Intensive Care Unit", "Surgery", "Critical-care unit for CDH/EA-TEF/gastroschisis stabilization"],
    ["NPIAP", "National Pressure Injury Advisory Panel", "Guidelines", "Updated body (formerly NPUAP) for pressure injury staging"],
    ["ORIF", "Open Reduction and Internal Fixation", "Surgery", "Operative fracture stabilization (e.g. displaced bony mallet/open fx)"],
    ["OSCC", "Oral Squamous Cell Carcinoma", "Clinical", "India's top male malignancy; AJCC 8e uses DOI & ENE"],
    ["OSSI", "Obesity and Metabolic Surgery Society of India", "Guidelines", "Indian bariatric BMI cutoffs (≥37.5 or ≥32.5 w/ comorbidity)"],
    ["PMRT", "Post-Mastectomy Radiotherapy", "Surgery", "Adjuvant chest-wall/nodal RT (e.g. T4/IBC, N2+, positive margins)"],
    ["PPHN", "Persistent Pulmonary Hypertension of the Newborn", "Clinical", "Critical hazard in Bochdalek CDH prior to delayed repair"],
    ["PSA", "Prostate-Specific Antigen", "Labs/Rad", "Prostate marker (falsely raised by acute retention/catheter/prostatitis)"],
    ["R0", "Microscopically Margin-Negative Resection", "Guidelines", "No tumor at ink (complete curative oncologic margin)"],
    ["R1", "Microscopically Margin-Positive Resection", "Guidelines", "Residual tumor cells at surgical margin on histology"],
    ["R2", "Macroscopically Margin-Positive Resection", "Guidelines", "Gross visible tumor left behind after surgery"],
    ["SGAP", "Superior Gluteal Artery Perforator Flap", "Surgery", "Perforator flap for sacral pressure injuries (vs IGAP for ischial!)"],
    ["SLE", "Systemic Lupus Erythematosus", "Clinical", "Cause of secondary Raynaud's phenomenon"],
    ["SST", "Serum Separator Tube (Yellow-top)", "Labs/Rad", "Gel clot-activator Vacutainer for LFT/RFT/electrolytes"],
    ["TCC", "Total Contact Cast / Transitional Cell Carcinoma", "Surgery", "Context-dependent: diabetic foot offloading cast, or urothelial cancer"],
    ["TPR", "Temperature, Pulse, Respiration Chart", "Clinical", "Standard Indian ward bedside vitals flowsheet"],
    ["UPJ", "Ureteropelvic Junction", "Clinical", "Renal injury site upgrading AAST 2018 kidney trauma to Grade IV"],
    ["VHL", "Von Hippel-Lindau Gene (3p)", "Labs/Rad", "Tumor suppressor mutated in clear cell RCC & pheochromocytoma"],
    ["WAGR", "Wilms, Aniridia, Genitourinary, Retardation", "Clinical", "WT1 (11p13) contiguous deletion syndrome"],
    ["LDH", "Lactate Dehydrogenase", "Labs/Rad", "Testicular germ cell tumor burden marker (also pleural Light's criteria)"],
]
added_ab = 0
for row in MISSING_ABBR:
    if row[0].lower() not in by_key:
        by_key[row[0].lower()] = row
        added_ab += 1
sorted_ab = sorted(by_key.values(), key=lambda r: r[0].lower())
ab_p.write_text(json.dumps(sorted_ab, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

print(f"ALL CLINICAL FIXES APPLIED! Abbreviations: +{added_ab} new (total {len(sorted_ab)})")
