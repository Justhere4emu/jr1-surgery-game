#!/usr/bin/env python3
"""Generate public/data/new/pack_new_organ_specialties_b.json (v1.2 Chapters 6–10)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "data" / "new" / "pack_new_organ_specialties_b.json"

PACK = {
    "schemaVersion": "1.0",
    "packId": "pack_new_organ_specialties_b",
    "packVersion": "1.2.0",
    "title": "Organ Specialties B — H&N/Cleft, Thoracic, Sarcoma, Reconstruction & Operative Steps (v1.2)",
    "priority": "P5",
    "origin": "new",
    "modules": [
        # ─────────────────────────────────────────────────────────────
        # 6. ORAL CAVITY, HEAD & NECK CANCERS & CLEFT LIP/PALATE
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-oral-hn-cleft",
            "title": "Oral Cavity, Head & Neck Cancers & Cleft Lip/Palate",
            "subject": "General Surgery — Head & Neck",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 20,
            "cheatCard": [
                "India #1 male cancer = **Oral Cavity SCC** (gutka/khaini/pan masala/areca nut!). **Erythroplakia** has MUCH **higher malignant transformation (~50%+)** than **leukoplakia (~3–5%)**!",
                "**OSMF (Oral Submucous Fibrosis)**: areca nut → **blanched marble mucosa, fibrous bands, progressive trismus** (pre-malignant!).",
                "**Oral SCC**: always perform **punch/incisional biopsy** of any non-healing oral ulcer **>2–3 weeks**; surgical margin ≥**5 mm** + **elective neck dissection** if **DOI >3–4 mm**!",
                "**Cleft Lip Repair — Millard Rule of 10s**: **10 weeks** old, **10 lb (~4.5 kg)**, **Hb ≥10 g/dL**, **WBC <10,000/mm³**. **Cleft Palate**: repair **9–12 months** (before speech development!).",
            ],
            "abbreviations": ["SCC", "OSMF", "WLE", "DOI", "PMMC", "TNM"],
            "briefing": [
                {
                    "id": "v12-oral-b01",
                    "title": "Premalignant Oral Lesions, Oral SCC Margins & Cleft Timing",
                    "body": "In India, **oral squamous cell carcinoma (OSCC)** — classically buccal mucosa, lateral tongue, gingivobuccal sulcus (*'Indian oral cancer'*) — is among the most common surgical oncology presentations. **Any painless non-healing oral ulcer, induration, loose tooth, or red/white patch >2–3 weeks = BIOPSY!**\n\n**Tongue Lymphatic Drainage (SRB Classic):**\n- **Tip of tongue** → **Level Ia (submental)** *(bilateral!)*\n- **Lateral border** → **Level Ib / II (ipsilateral submandibular & upper deep cervical)**\n- **Posterior 1/3** → **Level II (bilateral!)**",
                    "table": {
                        "headers": ["Condition", "Signature Clue", "Core Action / Timing"],
                        "rows": [
                            ["Leukoplakia", "White plaque that **cannot be scraped off** (vs candidiasis!)", "Stop tobacco; **biopsy** non-homogeneous/indurated/erythematous areas (~3–5% malignant)"],
                            ["Erythroplakia", "Velvety bright-red patch; **highest malignancy risk (~50%+ carcinoma/dysplasia!)**", "**Mandatory immediate biopsy** — treat as malignant until proven otherwise"],
                            ["OSMF", "Areca nut (*supari*) → **fibrous buccal bands + progressive trismus + blanching**", "Strict cessation, physio/jaw stretching, steroids/intralesional; **high oral SCC surveillance!**"],
                            ["Oral SCC (Tongue/Buccal)", "Everted rolled edges, indurated base, ipsilateral ear pain (CN IX/V3), trismus", "**WLE (≥5 mm clear pathologic margin)** + **neck dissection (DOI >3–4 mm)** + reconstruction (**PMMC / radial forearm free flap**)"],
                            ["Cleft Lip", "Failure of **maxillary + medial nasal prominence** fusion (weeks 5–7)", "**Millard Rule of 10s**: **10 wk / 10 lb / Hb 10 / WBC <10k** (*Millard rotation-advancement*)"],
                            ["Cleft Palate", "Failure of palatal shelves fusion; feeding/nasal regurgitation + otitis media", "Repair **9–12 months** (optimizes speech before phoneme acquisition; avoids severe maxillary growth restriction)"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/clin_cleft_lip.webp",
                            "alt": "Clinical photograph of unilateral cleft lip prior to surgical repair",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Cleft_lip.jpg",
                        }
                    ],
                    "seniorTrap": "Never assume a **white patch** is harmless thrush without attempting gentle **gauze scraping**: **candidiasis scrapes off** leaving raw bleeding mucosa, whereas **leukoplakia DOES NOT scrape off**!",
                    "sources": [
                        {"citation": "AJCC 8th Edition — Oral Cavity Staging (DOI + ENE!)", "badge": "Guideline", "verified": True},
                        {"citation": "SRB's Manual of Surgery — Oral Cavity & Cleft Lip/Palate", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-oral-c01",
                    "title": "Non-Healing Lateral Tongue Ulcer + Cleft Lip Clinic",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 78 | BP 126/80 | 52M daily gutka user × 20 yr | 2.2 cm indurated lateral tongue ulcer × 6 wk | N0 neck",
                            "prompt": "A 52M tobacco chewer has a **6-week painless indurated lateral tongue ulcer** with a subtle velvety red border. First decisive diagnostic step?",
                            "meters": {"stability": 95, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "Stop tobacco counseling + **incisional/punch biopsy** from ulcer edge (include adjacent mucosa + muscle for Depth of Invasion!) + CECT head & neck",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 5, "trust": 25, "clockMin": 15},
                                    "feedback": "Exact! **AJCC 8e Oral Cavity T-stage** incorporates **Depth of Invasion (DOI)** — a deep wedge/punch biopsy from the **edge** captures invasive front without necrotic center."
                                },
                                {
                                    "label": "Prescribe topical vitamin gel & mouthwash for another 3 months",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -10, "trust": -30, "clockMin": 60},
                                    "feedback": "Unacceptable delay! **Any ulcer >2–3 weeks in a tobacco user is oral SCC until proven otherwise.**"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Biopsy: Moderately differentiated SCC | MRI: 2.2 cm lesion, Depth of Invasion (DOI) = 6 mm, cN0 neck",
                            "prompt": "MRI shows **DOI = 6 mm** with a **clinically negative (cN0) neck**. What neck management does **AJCC 8e / NCCN** recommend during wide local excision?",
                            "choices": [
                                {
                                    "label": "Ipsilateral **elective Supraomohyoid Neck Dissection (SND Levels I–III)** (DOI >3–4 mm carries >20% occult nodal metastasis risk!)",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 10, "trust": 25, "clockMin": 15},
                                    "feedback": "Spot on! Lateral tongue **DOI >3–4 mm** mandates **elective SND (Levels I–III)** even in cN0 necks — dramatically improves survival vs waiting for clinical nodes!"
                                },
                                {
                                    "label": "Observe the neck only — never dissect a cN0 neck regardless of DOI",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -15, "trust": -25, "clockMin": 20},
                                    "feedback": "High occult nodal recurrence! Depth of invasion ≥4 mm triggers >20% occult cervical mets."
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Oral SCC Workup & Neck Dissection Exact!",
                            "teachingPoint": "Biopsy any oral ulcer **>2–3 weeks** (edge biopsy!). **AJCC 8e** adds **DOI & ENE**. **DOI >3–4 mm** = **elective SND (Levels I–III)** even if cN0."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Delayed Oral Oncology Care.",
                            "teachingPoint": "Never observe suspicious oral ulcers >3 weeks; never skip elective neck dissection when tongue SCC DOI >3–4 mm."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-oral-q01",
                    "type": "mcq",
                    "prompt": "Which **premalignant oral lesion** carries the **HIGHEST risk of malignant transformation** (~50%+ severe dysplasia/carcinoma at biopsy)?",
                    "options": ["Oral candidiasis", "Homogeneous leukoplakia", "Erythroplakia", "Aphthous ulcer"],
                    "answerIndex": 2,
                    "rationale": "**Erythroplakia** (fiery red velvety plaque) has **>50% dysplasia or invasive SCC** at initial biopsy — dramatically higher risk than white homogeneous leukoplakia (~3–5%)!"
                },
                {
                    "id": "v12-oral-q02",
                    "type": "mcq",
                    "prompt": "Which **two new prognostic factors** were added to **AJCC 8th Edition Oral Cavity SCC** staging?",
                    "options": [
                        "Height & weight",
                        "Depth of Invasion (DOI in T-stage) & Extranodal Extension (ENE in N-stage)",
                        "Serum calcium & bilirubin",
                        "Patient age & blood group"
                    ],
                    "answerIndex": 1,
                    "rationale": "**DOI** upstages T-category (5 mm / 10 mm cutoffs), and **ENE (extranodal extension)** upstages N-category to N2a/N3b — both strongly drive adjuvant RT/chemoRT!"
                },
                {
                    "id": "v12-oral-q03",
                    "type": "mcq",
                    "prompt": "According to **Millard's Rule of 10s** for elective **cleft lip repair**, what are the 4 minimum thresholds?",
                    "options": [
                        "10 months, 10 kg, Hb 10, platelets 100k",
                        "10 weeks old, 10 lb (~4.5 kg), Hb ≥10 g/dL, WBC <10,000/mm³",
                        "10 days old, 10 lb, Hb 12, Temp <38°C",
                        "10 weeks, 10 kg, Hb 14, WBC <5,000"
                    ],
                    "answerIndex": 1,
                    "rationale": "**Rule of 10s**: **10 weeks**, **10 lb**, **Hb ≥10 g/dL**, **WBC <10,000/mm³** — ensures anesthetic & healing safety. **Cleft palate** is repaired later (**9–12 months**) for optimal speech!"
                },
                {
                    "id": "v12-oral-q04",
                    "type": "mcq",
                    "prompt": "A carcinoma at the **tip of the tongue** drains FIRST to which cervical lymph node level?",
                    "options": ["Level Ia (submental — bilaterally)", "Level V (posterior triangle)", "Level VI (pretracheal)", "Level III only"],
                    "answerIndex": 0,
                    "rationale": "**Tip** → **submental (Ia, bilateral!)** · **Lateral border** → **submandibular (Ib)/II** · **Posterior 1/3** → **Level II (bilateral!)**."
                },
                {
                    "id": "v12-oral-q05",
                    "type": "mcq",
                    "prompt": "Which **pedicled myocutaneous flap** is the classic Indian workhorse for **buccal mucosa / tongue reconstruction** when free flap microsurgery is unavailable?",
                    "options": ["PMMC flap (Pectoralis Major Myocutaneous)", "Deltopectoral alone", "Abbe flap", "Z-plasty"],
                    "answerIndex": 0,
                    "rationale": "The **PMMC (Ariyan) flap** (*thoracoacromial artery — pectoral branch*) is the reliable 'workhorse' flap for head & neck oncology reconstruction across India!"
                },
                {
                    "id": "v12-oral-l01",
                    "type": "loadout",
                    "prompt": "Match each **oral/facial topic** to its **classic exam rule**.",
                    "slots": [
                        {"key": "leuko", "label": "Leukoplakia vs Thrush", "options": ["Does NOT scrape off", "Fibrous bands + trismus", "Repair at 9–12 mo"]},
                        {"key": "osmf", "label": "OSMF (areca nut)", "options": ["Does NOT scrape off", "Fibrous bands + trismus", "Repair at 9–12 mo"]},
                        {"key": "cp", "label": "Cleft palate repair", "options": ["Does NOT scrape off", "Fibrous bands + trismus", "Repair at 9–12 mo"]}
                    ],
                    "answerMap": {
                        "leuko": "Does NOT scrape off",
                        "osmf": "Fibrous bands + trismus",
                        "cp": "Repair at 9–12 mo"
                    },
                    "rationale": "Three must-know Indian oral surgery viva facts!"
                },
                {
                    "id": "v12-oral-f01",
                    "type": "flashcard",
                    "front": "What is the **minimum clear surgical margin** required during WLE of oral SCC, and what is the **embryologic defect** of cleft lip?",
                    "back": "**Clear pathologic margin:** **≥5 mm** (intra-op **1–1.5 cm gross margin** due to tissue shrinkage!).\n**Cleft lip embryology:** failure of fusion between **maxillary prominence** and **medial nasal prominence**."
                },
                {
                    "id": "v12-oral-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **Cleft Lip & Palate** counseling.",
                    "stages": [
                        {"q": "Which single feeding advice matters most before repair?", "a": "Feed **upright** with a specialized cleft bottle/paladai (*Haberman/squeeze feeder*) — burp frequently to avoid aerophagia & aspiration!"},
                        {"q": "Which ENT complication is almost universal in cleft palate?", "a": "**Otitis media with effusion** (dysfunctional *tensor veli palatini* fails to open Eustachian tube) → needs **hearing screen / tympanostomy tubes** + speech therapy!"},
                        {"q": "Classic embryologic landmark separating primary vs secondary palate?", "a": "**Incisive foramen**!"}
                    ]
                }
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 7. THORACIC SURGERY (BEYOND ICD & PNEUMOTHORAX)
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-thoracic-beyond-icd",
            "title": "Thoracic Surgery — Empyema, Tamponade, Dissection & TEF",
            "subject": "General Surgery — Thoracic",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 20,
            "cheatCard": [
                "**Massive Hemothorax — Thoracotomy Criteria (ATLS)**: **≥1,500 mL** immediate chest-tube output **OR ≥200 mL/hr for 2–4 consecutive hours** **OR** ongoing hemodynamic instability!",
                "**Empyema (3 Stages)**: (1) **Exudative** (free thin fluid → ICD + abx), (2) **Fibrinopurulent** (septations → ICD + tPA/DNase or **VATS**), (3) **Organizing** (thick fibrous peel / trapped lung → **decortication**!). *Light/pH <7.2 / glucose <40–60 = drain!*",
                "**Cardiac Tamponade — Beck's Triad**: **Hypotension + Muffled heart sounds + Distended neck veins (↑JVP)**. Diagnose bedside with **POCUS/echo** → **emergent pericardiocentesis / subxiphoid window**!",
                "**Aortic Dissection**: **Stanford A** (involves **ascending aorta**) = **EMERGENT SURGERY!** **Stanford B** (descending only) = **Medical (IV labetalol/esmolol: HR ≤60, SBP 100–120 FIRST, then vasodilator!)** unless complicated!",
            ],
            "abbreviations": ["ICD", "VATS", "CTA", "TEF", "EA", "CXR", "POCUS"],
            "briefing": [
                {
                    "id": "v12-tho-b01",
                    "title": "Thoracotomy Rules, Empyema, Flail Chest, Tamponade, Dissection & 4 Ts",
                    "body": "Beyond simple pneumothorax/ICD, JR1s must instantly recognize **life-threatening thoracic conditions** (the *'Deadly Six'* of ATLS chest trauma: **Airway obstruction, Tension PTX, Open PTX, Massive hemothorax, Flail chest, Cardiac tamponade**) plus major non-trauma surgical thorax classics.\n\n**Flail Chest** = ≥2 (traditionally ≥3) adjacent ribs fractured in ≥2 places → **paradoxical chest wall motion** (*main cause of hypoxia is underlying **pulmonary contusion**, NOT the mechanics alone!*). Treat with **aggressive analgesia (epidural/nerve block), cautious fluids (avoid drowning contused lung!), pulmonary toilet**, and selective intubation.",
                    "table": {
                        "headers": ["Condition", "Classic Finding / Sign", "Definitive Treatment"],
                        "rows": [
                            ["Massive Hemothorax", "Dullness, **↓breath sounds + shock**; ≥1,500 mL initial or ≥200 mL/h × 2–4 h", "Large-bore ICD + **emergent thoracotomy** + blood/cell salvage"],
                            ["Empyema (3 Stages)", "Pleural **pH <7.2, glucose <40–60, frank pus, +Gram/culture**; CT **split-pleura sign**", "1: ICD+Abx · 2: VATS/fibrinolytics · 3: **Decortication**"],
                            ["Cardiac Tamponade", "**Beck's triad** (↓BP, ↑JVP, muffled sounds) + **pulsus paradoxus >10 mmHg**", "**Emergency subxiphoid pericardiocentesis** / pericardial window"],
                            ["Aortic Dissection", "Tearing chest→back pain, **BP/pulse deficit**, widened mediastinum; **CTA**", "**Type A** (ascending): **OT STAT!** · **Type B** (descending): **β-block first (HR ≤60)**"],
                            ["Anterior Mediastinal 4 Ts", "**T**hymoma *(myasthenia!)* · **T**eratoma · **T**errible lymphoma · **T**hyroid (retrosternal)", "Always check **AFP/β-hCG** & CT **before** biopsy; avoid GA paralysis trap in huge mass!"],
                            ["Esophageal Atresia / TEF", "Newborn **drooling, choking/coughing on 1st feed**, **coiled NG tube in pouch**", "**Gasless abdomen = pure EA**; **gas = distal TEF (Type C, ~85%!)**; urgent surgical repair"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/ct_flail_chest_3d.webp",
                            "alt": "3D CT reconstruction demonstrating multiple segmental rib fractures (flail chest)",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 4.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Flail_chest_3D_CT.jpg",
                        },
                        {
                            "src": "./images/cxr_left_hemothorax.webp",
                            "alt": "Chest radiograph demonstrating large left hemothorax with opacification",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Left_hemothorax.jpg",
                        },
                    ],
                    "seniorTrap": "In **acute aortic dissection**, **ALWAYS give IV β-blocker (esmolol/labetalol) FIRST** to blunt `dP/dt` shear force **before** adding a vasodilator (nitroprusside) — giving vasodilator alone causes reflex tachycardia that **rips the dissection flap wider!**",
                    "sources": [
                        {"citation": "ATLS 11th Edition (2025) — Thoracic Trauma & Thoracotomy Criteria", "badge": "Guideline", "verified": True},
                        {"citation": "BTS Pleural Disease Guideline 2023 — Pleural Infection / Empyema", "badge": "Guideline", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-tho-c01",
                    "title": "Stab Chest + 1,650 mL Blood in Chest Tube!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 134 | BP 78/50 | Left chest stab wound | ICD placed → **1,650 mL dark red blood IMMEDIATELY**",
                            "prompt": "Immediately after placing an ICD for a left stab wound, **1,650 mL of blood drains in 5 minutes** while BP remains **78/50**. What is your **DEFINITIVE next move**?",
                            "meters": {"stability": 45, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "Activate MTP + TXA and call cardiothoracic/trauma surgeon STAT for **emergent anterolateral thoracotomy** (*≥1,500 mL initial = thoracotomy!*)",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 25, "trust": 25, "clockMin": 5},
                                    "feedback": "Textbook ATLS! **≥1,500 mL immediate output** (or ≥200 mL/h × 2–4 h) is a hard trigger for **emergent thoracotomy** — blood continues pumping inside the chest!"
                                },
                                {
                                    "label": "Clamp the chest tube tightly to 'tamponade the bleeding' and wait 2 hours",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -40, "trust": -30, "clockMin": 30},
                                    "feedback": "Lethal! Clamping a bleeding chest tube causes **tension hemothorax, mediastinal shift, and concealed exsanguination**!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Same trauma bay next hour: 58M tearing interscapular pain | Left BP 192/108, Right BP 154/90 | CTA: **ascending aorta intimal flap**",
                            "prompt": "CTA confirms a **Stanford Type A acute aortic dissection**. Best immediate dual plan?",
                            "choices": [
                                {
                                    "label": "**IV β-blocker FIRST** (target HR ≤60, SBP 100–120) + **emergent cardiothoracic surgery** (ascending aorta replacement!)",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 20, "trust": 25, "clockMin": 10},
                                    "feedback": "Exact! **Stanford Type A** = surgical emergency (~1–2% mortality per hour untreated!). **IV β-blockade first** slashes aortic wall shear stress (`dP/dt`)."
                                },
                                {
                                    "label": "Give IV thrombolysis (alteplase) for presumed STEMI immediately",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -40, "trust": -35, "clockMin": 15},
                                    "feedback": "Catastrophic! Thrombolysis in aortic dissection causes **instant fatal aortic rupture/tamponade**!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Thoracic Emergencies Handled Perfectly!",
                            "teachingPoint": "Massive hemothorax (**≥1,500 mL** or **≥200 mL/h × 2–4 h**) → **thoracotomy** (NEVER clamp!). **Stanford A dissection** → **IV β-blocker FIRST + emergent surgery**."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Fatal Thoracic Mistake.",
                            "teachingPoint": "Never clamp a briskly draining hemothorax tube; never thrombolyse a tearing aortic dissection."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-tho-q01",
                    "type": "mcq",
                    "prompt": "What is the **MOST important underlying cause of hypoxia** in a patient with a traumatic **flail chest**?",
                    "options": [
                        "Pain-free paradoxical breathing alone",
                        "Underlying pulmonary contusion (and pain-induced splinting/atelectasis)",
                        "Esophageal perforation",
                        "Pneumomediastinum"
                    ],
                    "answerIndex": 1,
                    "rationale": "The blunt force severe enough to break ≥2–3 ribs in ≥2 places **bruises the underlying lung (pulmonary contusion)** — causing shunting & edema! Avoid fluid overload!"
                },
                {
                    "id": "v12-tho-q02",
                    "type": "mcq",
                    "prompt": "Which **stage of thoracic empyema** displays a **thick inelastic fibrous peel ('trapped lung')** requiring **surgical decortication**?",
                    "options": ["Stage 1 — Exudative", "Stage 2 — Fibrinopurulent", "Stage 3 — Organizing", "Transudative pleural effusion"],
                    "answerIndex": 2,
                    "rationale": "**Stage 3 (organizing)** forms a rigid visceral/parietal peel (classic CT **split-pleura sign**) that prevents lung re-expansion — requires **decortication** (open or VATS)."
                },
                {
                    "id": "v12-tho-q03",
                    "type": "mcq",
                    "prompt": "Which is the **most common type of Esophageal Atresia / Tracheoesophageal Fistula (EA/TEF)** (~85%) and its classic babygram finding?",
                    "options": [
                        "Pure EA (no fistula) — gasless abdomen",
                        "Type C (proximal blind pouch + distal TEF) — coiled NG tube + GAS in stomach/bowel!",
                        "H-type fistula — double bubble sign",
                        "Type B (proximal TEF) — free air under diaphragm"
                    ],
                    "answerIndex": 1,
                    "rationale": "**Type C (~85%)** = blind upper esophageal pouch (**coiled NG tube**) + **distal fistula** connecting trachea to lower esophagus (**air IS present in the stomach/bowel!**)."
                },
                {
                    "id": "v12-tho-q04",
                    "type": "mcq",
                    "prompt": "Which **4 classic masses** occupy the **anterior mediastinum** (the **4 Ts**)?",
                    "options": [
                        "Tuberculosis, Tumor, Thrombosis, Torsion",
                        "Thymoma, Teratoma (germ cell), Terrible lymphoma, Thyroid (retrosternal)",
                        "Trachea, Thyroid, Tonsil, Thymus",
                        "Thoracic duct, Teratoma, Trauma, Thrombus"
                    ],
                    "answerIndex": 1,
                    "rationale": "Always memorize the **4 Ts** of the anterior mediastinum — screen **myasthenia gravis** (thymoma) and **AFP/β-hCG** (germ cell teratoma) before planning biopsy/resection!"
                },
                {
                    "id": "v12-tho-q05",
                    "type": "mcq",
                    "prompt": "In **acute Stanford Type A aortic dissection**, what drug class must be started **FIRST**?",
                    "options": [
                        "IV Nitroprusside alone",
                        "IV β-blocker (e.g., esmolol or labetalol) to cut HR ≤60 & shear stress (dP/dt)",
                        "IV Thrombolytic (streptokinase/alteplase)",
                        "IV Aspirin + Heparin drip"
                    ],
                    "answerIndex": 1,
                    "rationale": "Always blunt **HR & `dP/dt` FIRST with β-blockade**, then add a vasodilator only if SBP remains >120 mmHg. Call cardiothoracic surgery STAT for **Type A**!"
                },
                {
                    "id": "v12-tho-l01",
                    "type": "loadout",
                    "prompt": "Match each **pleural fluid result** or **thoracic triad** to its diagnosis.",
                    "slots": [
                        {"key": "emp", "label": "pH <7.2 + glucose <40 + pus", "options": ["Complicated parapneumonic / Empyema", "Cardiac tamponade", "Type C EA/TEF"]},
                        {"key": "tamp", "label": "↓BP + ↑JVP + muffled sounds", "options": ["Complicated parapneumonic / Empyema", "Cardiac tamponade", "Type C EA/TEF"]},
                        {"key": "tef", "label": "Coiled NG tube + stomach gas", "options": ["Complicated parapneumonic / Empyema", "Cardiac tamponade", "Type C EA/TEF"]}
                    ],
                    "answerMap": {
                        "emp": "Complicated parapneumonic / Empyema",
                        "tamp": "Cardiac tamponade",
                        "tef": "Type C EA/TEF"
                    },
                    "rationale": "Three high-yield rapid-recognition thoracic signatures!"
                },
                {
                    "id": "v12-tho-f01",
                    "type": "flashcard",
                    "front": "What is **Pulsus Paradoxus** in cardiac tamponade?",
                    "back": "Exaggerated **fall in SBP >10 mmHg during normal inspiration** (septum bows left into LV limiting filling inside fixed pericardial sac!). Confirmed with manual BP cuff or arterial line."
                },
                {
                    "id": "v12-tho-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **Massive Hemothorax vs Tension Pneumothorax** at the bedside.",
                    "stages": [
                        {"q": "One quick **percussion** clue separating Tension PTX from Massive Hemothorax?", "a": "**Hyper-resonant** = Tension PTX; **Dull** = Massive Hemothorax! (Both have ↓breath sounds + shock + deviated trachea!)"},
                        {"q": "Why should you check **neck veins (JVP)** carefully?", "a": "Classically **distended** in Tension PTX & Tamponade — may be **flat** in Massive Hemothorax due to hypovolemia!"},
                        {"q": "3 classic **ATLS thoracotomy triggers** for hemothorax?", "a": "**≥1,500 mL** initial output, **≥200 mL/h for 2–4 hours**, or **persistent hemodynamic instability / need for ongoing blood transfusion**."}
                    ]
                }
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 8. SOFT TISSUE SARCOMAS & RETROPERITONEAL MASSES
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-sarcomas-retroperitoneal",
            "title": "Soft Tissue Sarcomas, Retroperitoneal Masses & GIST",
            "subject": "General Surgery — Oncology",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 16,
            "cheatCard": [
                "**STS Red Flags (UK NICE 'Rule of 5' / Urgent MRI)**: lump **>5 cm**, **deep to deep fascia**, **rapidly growing**, or **painful** → **MRI BEFORE biopsy**, **NEVER shell out!**",
                "**Biopsy Tract Rule**: ALWAYS orient **extremity sarcoma biopsy incision LONGITUDINALLY** (along limb axis!) so the entire biopsy tract can be **excised en-bloc** during definitive resection!",
                "**Retroperitoneal Sarcoma**: **liposarcoma** (#1 adult); painless huge mass → **CT Chest/Abdomen + Core biopsy (retroperitoneal approach)** → **en-bloc resection** (often sacrifices ipsilateral kidney/colon if encased).",
                "**GIST (Gastrointestinal Stromal Tumor)**: stomach (~60%), **c-KIT (CD117+) / DOG1+**. **NO routine lymphadenectomy!** (**hematogenous spread!**). **Imatinib** (tyrosine kinase inhibitor) for high-risk/metastatic!",
            ],
            "abbreviations": ["STS", "MRI", "GIST", "CNB", "RT", "WLE"],
            "briefing": [
                {
                    "id": "v12-sar-b01",
                    "title": "Soft Tissue Sarcoma Biopsy Rules, Limb Salvage & GIST",
                    "body": "The #1 deadly mistake a junior makes with soft tissue sarcoma is treating a deep >5 cm limb mass like a benign **lipoma** and performing an unplanned **'shell-out' excision** (*'whoops procedure'*). Sarcomas have a **pseudocapsule** infiltrated by microscopic tumor cells — shelling out leaves tumor behind in EVERY plane!\n\n**Staging:** Extremity STS → **MRI limb** (gold standard local extent) + **CT Chest** (#1 distant metastasis site = **lungs**, hematogenous!). **Grade** is the strongest driver of metastatic risk and AJCC 8e stage.",
                    "table": {
                        "headers": ["Tumor / Concept", "Key Biology / Marker", "Core Surgical Rule"],
                        "rows": [
                            ["Extremity Soft Tissue Sarcoma", "Liposarcoma / undifferentiated pleomorphic / synovial; spreads to **lungs**", "**MRI → longitudinal CNB** → **wide en-bloc limb-salvage resection** + **RT** (never shell out!)"],
                            ["Retroperitoneal Sarcoma", "**Liposarcoma** (#1) > leiomyosarcoma; asymptomatic until huge", "CT C/A/P + image-guided retroperitoneal **CNB**; **complete R0/R1 en-bloc resection**"],
                            ["GIST", "Interstitial cells of Cajal; **CD117 (c-KIT)+ / DOG1+**; **stomach #1 (60%)**", "**Wedge resection (avoid capsule rupture!)**, **NO lymphadenectomy**, **imatinib** for high risk"],
                            ["Desmoid (Fibromatosis)", "**Gardner syndrome (FAP / APC)**; β-catenin+; locally aggressive, **never metastasizes**", "**Active surveillance first** for asymptomatic; surgery/systemic if progressive"],
                            ["Marjolin Ulcer", "Chronic burn scar / venous ulcer / osteomyelitis sinus → **SCC**", "Biopsy **any non-healing chronic scar**; aggressive WLE + nodal evaluation"],
                        ],
                    },
                    "seniorTrap": "A **transverse incision** for an extremity sarcoma biopsy contaminates multiple compartments and forces an unnecessarily huge skin defect (or amputation!) during definitive resection — **ALWAYS place extremity biopsy incisions LONGITUDINALLY** (and put the drain exit in line with the incision!).",
                    "sources": [
                        {"citation": "NCCN Soft Tissue Sarcoma & GIST Guidelines", "badge": "Guideline", "verified": True},
                        {"citation": "Bailey & Love 28e — Soft Tissue Tumors & Retroperitoneum", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-sar-c01",
                    "title": "Deep 8 cm Thigh Lump — Avoiding the 'Whoops' Excision!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 74 | BP 118/74 | 44M | Firm painless **8 cm thigh mass deep to fascia**, growing over 6 months",
                            "prompt": "A colleague labels this deep 8 cm thigh mass a **'big lipoma'** and books a quick local-anesthetic shell-out excision in minor OT. What is the **correct specialist pathway**?",
                            "meters": {"stability": 95, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "STOP the 'whoops' excision! Order **contrast MRI thigh + CT chest**, then refer for **LONGITUDINAL image-guided core needle biopsy** in sarcoma MDT",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 5, "trust": 25, "clockMin": 15},
                                    "feedback": "Life- and limb-saving! Masses **>5 cm, deep to fascia, or growing** are **soft tissue sarcoma until proven otherwise** — MRI + CT chest + longitudinal CNB!"
                                },
                                {
                                    "label": "Shell it out through a transverse incision today and send for histopathology",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -10, "trust": -35, "clockMin": 30},
                                    "feedback": "Classic **'whoops procedure'**! Violates tumor pseudocapsule, seeds fascia planes transversely, and risks local recurrence or unnecessary amputation!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Pathology: High-grade liposarcoma | No lung mets on CT chest | Sciatic nerve abutted, not encased",
                            "prompt": "Core biopsy confirms **high-grade extremity liposarcoma (M0)**. Standard modern curative treatment?",
                            "choices": [
                                {
                                    "label": "**Limb-sparing wide en-bloc resection** (including the **biopsy tract**) + **radiotherapy** (pre-op or post-op)",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 10, "trust": 25, "clockMin": 15},
                                    "feedback": "Exact! Randomized trials show **limb-salvage + RT achieves equivalent survival to amputation** with far better function — **no routine lymphadenectomy** (sarcomas spread hematogenously to lungs!)."
                                },
                                {
                                    "label": "Immediate high hip disarticulation + bilateral inguinal lymphadenectomy",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -20, "trust": -25, "clockMin": 20},
                                    "feedback": "Over-treatment! Amputation is reserved only when neurovascular encasement prevents functional limb salvage, and **routine nodal dissection is NOT indicated** for most STS."
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Limb-Salvage Sarcoma Care Nailed!",
                            "teachingPoint": "Red flags (**>5 cm / deep / growing / painful**) → **MRI + CT chest + longitudinal CNB** (no 'whoops' shell-out!). Cure = **en-bloc limb salvage (excising biopsy tract) + RT**."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Sarcoma Biopsy / Excision Error.",
                            "teachingPoint": "Never shell out a deep >5 cm mass blindly; avoid transverse biopsy scars on extremity sarcomas."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-sar-q01",
                    "type": "mcq",
                    "prompt": "In which direction MUST an **extremity soft tissue sarcoma biopsy incision** be placed?",
                    "options": ["Transverse (along Langer's lines)", "Longitudinal (parallel to the long axis of the limb!)", "Circular punch anywhere", "Diagonal zig-zag"],
                    "answerIndex": 1,
                    "rationale": "**Always LONGITUDINAL** (in line with the planned definitive incision) so the entire contaminated biopsy tract can be **removed en-bloc** without sacrificing excessive width!"
                },
                {
                    "id": "v12-sar-q02",
                    "type": "mcq",
                    "prompt": "Which immunohistochemical marker confirms **GIST** (Gastrointestinal Stromal Tumor), and what is its targeted oral drug?",
                    "options": ["HER2 / trastuzumab", "CD117 (c-KIT) & DOG1 / Imatinib", "S100 / dabrafenib", "PSA / bicalutamide"],
                    "answerIndex": 1,
                    "rationale": "**GIST** arises from **interstitial cells of Cajal** (`c-KIT/CD117+`, `DOG1+`). Treat with **wedge resection (avoid tumor rupture!)** — **NO routine lymphadenectomy!** — and **imatinib**."
                },
                {
                    "id": "v12-sar-q03",
                    "type": "mcq",
                    "prompt": "What is the **#1 site of distant metastasis** for extremity soft tissue sarcoma?",
                    "options": ["Lungs (hematogenous)", "Inguinal lymph nodes", "Brain", "Thyroid"],
                    "answerIndex": 0,
                    "rationale": "Sarcomas spread predominantly **hematogenously to the LUNGS** — always stage with **CT chest**! *(Rare exceptions with nodal spread: synovial, rhabdomyosarcoma, epithelioid, angiosarcoma, clear cell.)*"
                },
                {
                    "id": "v12-sar-q04",
                    "type": "mcq",
                    "prompt": "Which is the **most common adult retroperitoneal sarcoma**?",
                    "options": ["Liposarcoma", "Osteosarcoma", "Kaposi sarcoma", "Ewing sarcoma"],
                    "answerIndex": 0,
                    "rationale": "**Liposarcoma** (~40–50%) followed by leiomyosarcoma — presents late as a massive painless abdominal lump; complete **en-bloc surgical resection** is the only curative therapy."
                },
                {
                    "id": "v12-sar-q05",
                    "type": "mcq",
                    "prompt": "Why does **FAP (Familial Adenomatous Polyposis) / Gardner syndrome** carry a classic link to **Desmoid tumors**?",
                    "options": [
                        "APC/β-catenin mutation drives benign-histology but locally infiltrative myofibroblastic tumors (often abdominal wall/mesentery)",
                        "H. pylori infection",
                        "EBV latency",
                        "RET mutation"
                    ],
                    "answerIndex": 0,
                    "rationale": "**Desmoids** never metastasize, frequently recur if hastily excised, and are classically triggered by **prior abdominal surgery** in FAP patients — **active surveillance first**!"
                },
                {
                    "id": "v12-sar-l01",
                    "type": "loadout",
                    "prompt": "Match each **sarcoma / stromal tumor** to its **signature rule**.",
                    "slots": [
                        {"key": "sts", "label": "Extremity STS biopsy", "options": ["Longitudinal incision", "CD117+ + no lymphadenectomy", "Chronic scar → SCC"]},
                        {"key": "gist", "label": "Gastric GIST", "options": ["Longitudinal incision", "CD117+ + no lymphadenectomy", "Chronic scar → SCC"]},
                        {"key": "marj", "label": "Marjolin ulcer", "options": ["Longitudinal incision", "CD117+ + no lymphadenectomy", "Chronic scar → SCC"]}
                    ],
                    "answerMap": {
                        "sts": "Longitudinal incision",
                        "gist": "CD117+ + no lymphadenectomy",
                        "marj": "Chronic scar → SCC"
                    },
                    "rationale": "Three rapid-fire surgical oncology viva anchors!"
                },
                {
                    "id": "v12-sar-f01",
                    "type": "flashcard",
                    "front": "What are the **4 clinical red flags** (*'Rule of 5'*) that make a soft-tissue lump suspicious for **sarcoma**?",
                    "back": "1. Size **>5 cm** (golf ball+)\n2. **Deep to deep fascia**\n3. **Increasing in size**\n4. **Painful / recurrent** after prior excision\n→ **MRI FIRST, never shell out!**"
                },
                {
                    "id": "v12-sar-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **Why avoid GIST rupture during surgery?**",
                    "stages": [
                        {"q": "What happens if a GIST capsule ruptures intra-op?", "a": "Dramatically increases **peritoneal seeding & recurrence** — upgrades patient immediately to **high-risk requiring prolonged adjuvant imatinib (≥3 yr)**!"},
                        {"q": "Do we perform formal gastrectomy + D2 lymphadenectomy for GIST?", "a": "**No!** Negative-margin **wedge resection** is sufficient because GIST **rarely spreads to lymph nodes**."},
                        {"q": "Which rare sarcoma subgroup *does* spread to lymph nodes?", "a": "Mnemonic **SCARE**: **S**ynovial, **C**lear cell, **A**ngiosarcoma, **R**habdomyosarcoma, **E**pithelioid."}
                    ]
                }
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 9. RECONSTRUCTIVE SURGERY DEEP DIVE
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-reconstructive-deep",
            "title": "Reconstructive Surgery — Flaps, Z-Plasty & Pressure Ulcers",
            "subject": "General Surgery — Plastic & Reconstructive",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 18,
            "cheatCard": [
                "**Reconstructive Ladder**: Secondary intention → Primary closure → Skin graft (STSG/FTSG) → Local flap → Regional pedicled flap → **Free microvascular flap** *(modern = **Elevator**, jump straight to best functional/cosmetic rung!)*.",
                "**Z-Plasty (60° angle)**: **75% scar lengthening** (30° = 25%, 45° = 50%, 60° = 75%, 75° = 100%, 90° = 120%) — breaks linear contracture bands!",
                "**Classic Pedicled Flaps & Arteries**: **PMMC** (*pectoral br. thoracoacromial*), **LD** (*thoracodorsal*), **TRAM** (*superior epigastric*), **DIEP** (*deep inferior epigastric — spares muscle!*), **Radial Forearm** (*radial a.* — check **Allen test!**).",
                "**Keloid vs Hypertrophic Scar**: **Keloid** grows **BEYOND original wound borders** (earlobe, sternum, deltoid; darker skin; high recurrence). **Hypertrophic** stays **WITHIN borders** and often regresses!",
            ],
            "abbreviations": ["STSG", "FTSG", "PMMC", "LD", "TRAM", "DIEP", "ALT"],
            "briefing": [
                {
                    "id": "v12-rec-b01",
                    "title": "Flap Vascularity, Z-Plasty Math, Pressure Ulcers & Scars",
                    "body": "A **flap** carries its **own intrinsic blood supply** (unlike a graft, which depends on the wound bed!). Flaps are classified by **circulation**: **Random** (subdermal plexus — e.g., Z-plasty, Limberg rhomboid; *length:width safe ratio ~1:1–1.5:1 on trunk/limbs, up to 3:1 on face*) vs **Axial** (named artery — e.g., PMMC, LD, forehead flap, radial forearm).\n\n**Pressure Ulcer Staging (NPUAP/EPUAP):**\n- **Stage 1:** Non-blanchable erythema, intact skin\n- **Stage 2:** Partial-thickness dermis loss / blister\n- **Stage 3:** Full-thickness skin loss (**fat visible**, NO bone/muscle)\n- **Stage 4:** **Exposed bone, tendon, or muscle** *(requires debridement + **myocutaneous flap**, e.g., gluteus maximus / V-Y / TFL — NOT STSG!)*",
                    "table": {
                        "headers": ["Flap / Procedure", "Named Vascular Pedicle", "Classic Use"],
                        "rows": [
                            ["PMMC Flap", "Thoracoacromial artery (pectoral branch)", "Indian workhorse: **oral / buccal / pharynx / neck defects**"],
                            ["Latissimus Dorsi (LD)", "Thoracodorsal artery", "Breast reconstruction, chest wall, large back/head-neck defects"],
                            ["TRAM (pedicled) vs DIEP (free)", "Sup. epigastric (TRAM) · **Deep inf. epigastric (DIEP)**", "Autologous **breast reconstruction** (DIEP spares rectus muscle!)"],
                            ["Radial Forearm Free Flap", "Radial artery (**MUST do Allen test!**)", "Thin pliable lining for **tongue/oral cavity**"],
                            ["ALT Free Flap", "Descending branch of **lateral circumflex femoral**", "Large thigh/H&N/limb defects; low donor morbidity"],
                            ["Z-Plasty (60°)", "Random transposition (two equal triangular flaps)", "Releases burn/joint **contractures** (**+75% length**, rotates scar 90°)"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/derm_pressure_ulcer_s4.webp",
                            "alt": "Stage 4 sacral pressure ulcer with deep tissue exposure",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Decubitus_ulcer_stage_4.jpg",
                        },
                        {
                            "src": "./images/keloid_earlobe.webp",
                            "alt": "Keloid scar extending beyond original piercing borders on earlobe",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Keloid_earlobe.jpg",
                        },
                    ],
                    "seniorTrap": "Before harvesting a **Radial Forearm Free Flap**, ALWAYS perform **Allen's test** (confirming intact **ulnar artery + palmar arch**!) — otherwise you risk **acute hand ischemia**!",
                    "sources": [
                        {"citation": "Bailey & Love 28e — Principles of Plastic & Reconstructive Surgery", "badge": "Textbook", "verified": True},
                        {"citation": "NPUAP/EPUAP Pressure Injury Staging Guideline", "badge": "Guideline", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-rec-c01",
                    "title": "Stage 4 Sacral Pressure Ulcer + Flap Selection",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 84 | BP 114/70 | Paraplegic 38M | Deep sacral sore with **exposed necrotic bone**, albumin 2.2 g/dL, Hb 8.4",
                            "prompt": "A paraplegic patient has a **Stage 4 sacral pressure ulcer** with exposed bone and **malnutrition (albumin 2.2)**. Should you operate with a flap **today**?",
                            "meters": {"stability": 80, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "Defer definitive flap! First **debride slough/osteomyelitis, control infection, optimize nutrition/protein/Hb, offloading & spasticity** — plan flap only when clean & optimized!",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 15, "trust": 25, "clockMin": 15},
                                    "feedback": "Gold-standard plastic surgery judgment! Operating on a dirty wound with **albumin 2.2** guarantees **dehiscence and flap failure** — **optimize first!**"
                                },
                                {
                                    "label": "Place a thin STSG straight over exposed sacral bone today",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -15, "trust": -30, "clockMin": 25},
                                    "feedback": "Double error: **STSG cannot survive on bare bone** AND fails immediately under weight-bearing shear & malnutrition!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "4 weeks later: Clean granulating base | Albumin 3.6 g/dL | Hb 11.2 | Culture negative",
                            "prompt": "The sacral defect is clean and optimized. Which **reconstruction rung** provides durable padded coverage over bone?",
                            "choices": [
                                {
                                    "label": "**Gluteus maximus myocutaneous flap** (or V-Y advancement fasciocutaneous flap) — padded, vascularized, durable over bony prominence!",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 15, "trust": 25, "clockMin": 20},
                                    "feedback": "Textbook! **Sacral** → gluteus maximus flap · **Ischial** → posterior thigh / hamstring / SGAP · **Trochanteric** → **Tensor Fasciae Latae (TFL)** flap!"
                                },
                                {
                                    "label": "Leave exposed sacral bone completely dry to 'granulate by air'",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -15, "trust": -25, "clockMin": 30},
                                    "feedback": "Leads to bone desiccation, chronic osteomyelitis, sepsis, and Marjolin degeneration!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Pressure Ulcer Reconstruction Nailed!",
                            "teachingPoint": "Optimize **nutrition, Hb, infection & offloading** BEFORE closing a Stage 4 sore. **Sacral** = Gluteus max · **Trochanteric** = TFL · **Ischial** = Posterior thigh/hamstring."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Failed Reconstruction Decision.",
                            "teachingPoint": "Never skin-graft bare bone or close a malnourished infected pressure ulcer prematurely."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-rec-q01",
                    "type": "mcq",
                    "prompt": "How much **theoretical scar lengthening** does a classic **60° Z-plasty** achieve?",
                    "options": ["25%", "50%", "75%", "100%"],
                    "answerIndex": 2,
                    "rationale": "Memorize the Z-plasty table: **30° = 25% · 45° = 50% · 60° = 75% (most commonly used!) · 75° = 100% · 90° = 120%**!"
                },
                {
                    "id": "v12-rec-q02",
                    "type": "mcq",
                    "prompt": "Which **pedicled/regional flap** uses the **thoracodorsal artery**?",
                    "options": ["PMMC flap", "Latissimus Dorsi (LD) flap", "DIEP flap", "Forehead flap"],
                    "answerIndex": 1,
                    "rationale": "**LD** = *thoracodorsal a.* · **PMMC** = *pectoral br. of thoracoacromial a.* · **TRAM** = *superior epigastric a.* · **DIEP** = *deep inferior epigastric a.*"
                },
                {
                    "id": "v12-rec-q03",
                    "type": "mcq",
                    "prompt": "Which **key bedside test** is mandatory BEFORE harvesting a **radial forearm free flap**?",
                    "options": ["Trendelenburg test", "Allen's test (confirming ulnar artery collateral flow)", "Homan's sign", "Phalen's test"],
                    "answerIndex": 1,
                    "rationale": "Taking the radial artery requires an intact **ulnar artery + palmar arch** via **Allen's test** (or Doppler) to prevent acute ischemic hand loss!"
                },
                {
                    "id": "v12-rec-q04",
                    "type": "mcq",
                    "prompt": "Which clinical feature **definitively distinguishes a KELOID from a hypertrophic scar**?",
                    "options": [
                        "Red color",
                        "Presence of itching",
                        "Extension BEYOND the original wound margins!",
                        "Development after surgery"
                    ],
                    "answerIndex": 2,
                    "rationale": "**Keloid** invades **BEYOND original wound edges** (earlobe/sternum/deltoid; rarely regresses; treat with intralesional **triamcinolone** / silicone / pressure; excision alone recurs >50%!). **Hypertrophic** stays **WITHIN margins**."
                },
                {
                    "id": "v12-rec-q05",
                    "type": "mcq",
                    "prompt": "What is the **classic flap of choice** for a **Stage 4 trochanteric pressure ulcer**?",
                    "options": ["Tensor Fasciae Latae (TFL) flap", "Abbe lip flap", "Nasolabial flap", "Thin STSG"],
                    "answerIndex": 0,
                    "rationale": "**Sacral** → Gluteus maximus · **Trochanteric** → **TFL** · **Ischial** → Posterior thigh / hamstring / V-Y!"
                },
                {
                    "id": "v12-rec-l01",
                    "type": "loadout",
                    "prompt": "Match each **flap** to its **arterial pedicle**.",
                    "slots": [
                        {"key": "pmmc", "label": "PMMC", "options": ["Thoracoacromial (pectoral br.)", "Thoracodorsal artery", "Deep inferior epigastric"]},
                        {"key": "ld", "label": "Latissimus Dorsi", "options": ["Thoracoacromial (pectoral br.)", "Thoracodorsal artery", "Deep inferior epigastric"]},
                        {"key": "diep", "label": "DIEP", "options": ["Thoracoacromial (pectoral br.)", "Thoracodorsal artery", "Deep inferior epigastric"]}
                    ],
                    "answerMap": {
                        "pmmc": "Thoracoacromial (pectoral br.)",
                        "ld": "Thoracodorsal artery",
                        "diep": "Deep inferior epigastric"
                    },
                    "rationale": "Three high-yield reconstructive pedicles tested every year in surgery vivas!"
                },
                {
                    "id": "v12-rec-f01",
                    "type": "flashcard",
                    "front": "**Arterial vs Venous Flap Failure** — 4 bedside signs?",
                    "back": "**Arterial:** Pale, cool, flat/wrinkled, **slow/absent bleed** on pinprick.\n**Venous (more common & deadlier!):** **Purple/dusky blue**, tense/swollen, **brisk dark bleed** (<1 s)!"
                },
                {
                    "id": "v12-rec-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **Keloid prevention & management**.",
                    "stages": [
                        {"q": "First-line non-surgical treatment for keloid?", "a": "**Intralesional triamcinolone acetonide** (every 4–6 wks) + **silicone gel sheeting / pressure therapy**."},
                        {"q": "Why should you NOT simply excise a keloid alone?", "a": "Simple surgical excision alone carries **50–100% recurrence**, often **larger** than the original! Always pair with **steroid injection or post-op low-dose radiation/brachytherapy**."},
                        {"q": "Histologic collagen difference (keloid vs hypertrophic)?", "a": "**Keloid:** thick, disorganized, hypocellular **hyalinized collagen bundles** (type III & I). **Hypertrophic:** flatter nodules aligned parallel to surface."}
                    ]
                }
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 10. CLASSIC OPERATIVE & LAPAROSCOPIC STEP-BY-STEPS
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-operative-steps",
            "title": "Classic Operative & Laparoscopic Step-by-Steps",
            "subject": "General Surgery — Operative OT",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 22,
            "cheatCard": [
                "**Strasberg's Critical View of Safety (CVS)** (Lap Chole — 3 criteria): (1) **Clear hepatocystic triangle** of fat/fibrous tissue, (2) **Lower 1/3 of GB dissected off cystic plate**, (3) **ONLY TWO structures entering gallbladder!** *If unclear → **BAIL OUT** (subtotal chole / cholecystostomy / IOC / call HPB!)*",
                "**Lichtenstein Hernia Repair**: fix mesh **medially 2 cm overlapping pubic tubercle**, inferiorly to **inguinal ligament (continuous non-absorbable!)**, superiorly to conjoint tendon/IO — **protect ilioinguinal, iliohypogastric, genitofemoral nerves!**",
                "**Modified Radical Mastectomy (Auchincloss)**: preserves **BOTH pectoralis major AND minor** *(Patey divides pec minor; Halsted Radical removes both + breast + skin + levels I–III!)*. Protect **long thoracic** (*winged scapula!*) & **thoracodorsal** nerves!",
                "**Damage Control Laparotomy** (Lethal Triad: **Acidosis, Hypothermia, Coagulopathy**): **(1) Control bleed/contamination + pack & temporary closure** → **(2) ICU rewarm/resuscitate/correct coagulopathy** → **(3) Definitive re-operation 24–48 h!**",
            ],
            "abbreviations": ["CVS", "IOC", "CBD", "MRM", "DCS", "RLN"],
            "briefing": [
                {
                    "id": "v12-op-b01",
                    "title": "Essential JR1 OT Blueprints — Lap Chole, Lichtenstein, Appendicectomy, MRM & DCS",
                    "body": "Before scrubbing in as first assistant, know the **exact critical safety step** of the 5 core General Surgery operations! Every senior tests **anatomy + bailout rules** right across the drapes.\n\n**Lap Chole Port Placement (Standard 4-Port):** 10 mm umbilical (camera), 10 mm epigastric (working right hand), 5 mm RUQ mid-clavicular (left hand), 5 mm anterior axillary (fundal retraction toward right shoulder). **Never clip or cut anything until Strasberg CVS is met!**",
                    "table": {
                        "headers": ["Operation", "Must-Know Critical Safety Step", "Classic Complication / Nerve"],
                        "rows": [
                            ["Lap Cholecystectomy", "**Critical View of Safety (CVS)**: hepatocystic triangle cleared, lower 1/3 GB off liver bed, **only 2 structures** entering GB", "**CBD injury** (mistaking CBD for cystic duct!) → bail out to **subtotal fenestrating/reconstituting chole**!"],
                            ["Open Appendicectomy", "Gridiron/Lanz incision → follow **taeniae coli** to base → ligate mesoappendix (**appendicular a.**) → double-tie base", "**Stump appendicitis** (leave >0.5 cm), wound infection, pelvic abscess"],
                            ["Lichtenstein Hernia Repair", "Overlap **pubic tubercle by ≥1.5–2 cm** (*#1 site of medial recurrence!*); slack mesh prevents tension; split tails recreate **internal ring**", "Chronic inguinodynia (**ilioinguinal / iliohypogastric / genitofemoral**), **ischemic orchitis** (avoid distal sac excision!)"],
                            ["MRM (Auchincloss)", "Preserve **pec major & pec minor**; clear **Level I & II** axillary nodes *(+III if Patey/bulky)*", "**Long thoracic n.** (*winged scapula!*), **Thoracodorsal n.** (weak shoulder adduction), **Intercostobrachial** (inner arm numbness)"],
                            ["Damage Control Surgery", "**Lethal triad** (*acidosis + hypothermia + coagulopathy*): **fast bleed/sepsis control + pack + Bogota/VAC**, ICU fix, re-look 24–48 h", "**Abdominal compartment syndrome** if closed under tension (IAP >20 + organ failure!)"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/gen_laparoscopy_diagram.webp",
                            "alt": "Diagram of laparoscopic port setup and intra-abdominal access",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Laparoscopic_surgery.svg",
                        },
                        {
                            "src": "./images/inguinal_hernia_diagram.webp",
                            "alt": "Anatomy diagram of inguinal canal landmarks for hernia repair",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 4.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Inguinal_hernia.svg",
                        },
                    ],
                    "seniorTrap": "In **Lichtenstein repair**, the **#1 cause of medial recurrence** is failing to overlap the mesh **1.5–2 cm medial to the pubic tubercle**! And NEVER place sutures directly into the **periosteum** of the pubic tubercle (causes debilitating chronic **osteitis pubis** pain!).",
                    "sources": [
                        {"citation": "SAGES Safe Cholecystectomy Program — Critical View of Safety", "badge": "Guideline", "verified": True},
                        {"citation": "Sabiston / Bailey & Love 28e — Operative Core Procedures", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-op-c01",
                    "title": "Frozen Calot's Triangle in Lap Chole — Bail Out Safely!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "Intra-op Lap Chole | Acute gangrenous cholecystitis | Dense woody fibrosis obscuring hepatocystic triangle | CVS **NOT** achieved!",
                            "prompt": "After 30 minutes of careful dissection in a **frozen Calot's triangle**, you **CANNOT achieve the Critical View of Safety (CVS)** — anatomy is unclear. Best safe surgical action?",
                            "meters": {"stability": 90, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "**STOP & BAIL OUT!** Call senior/HPB if available, consider **cholangiography/fundus-first**, or perform **subtotal cholecystectomy** (do NOT clip/cut an unidentified duct!)",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 10, "trust": 25, "clockMin": 15},
                                    "feedback": "Life-saving maturity! **Bile duct injury (BDI)** ruins a patient's life forever — **subtotal cholecystectomy** (fenestrating or reconstituting) or **cholecystostomy tube** prevents catastrophic CBD transection!"
                                },
                                {
                                    "label": "Apply titanium clips across the largest tubular structure you see and cut it quickly to finish laparoscopically",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -30, "trust": -35, "clockMin": 15},
                                    "feedback": "Classic cause of **major Strasberg E CBD transection** — often mistaking the common bile duct for a short dilated cystic duct!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Next case: Trauma laparotomy | Temp 33.8°C | pH 7.14 | INR 2.4 | oozing diffusely despite suture hemostasis",
                            "prompt": "A severe blunt trauma patient develops **hypothermia (33.8°C), acidosis (pH 7.14), and coagulopathy (INR 2.4)** — the **Lethal Triad**. What should you do?",
                            "choices": [
                                {
                                    "label": "**Damage Control Surgery (DCS)**: pack liver/bleeders, staple/tie injured bowel (no anastomosis yet!), place **temporary abdominal closure**, transfer to ICU to rewarm & resuscitate",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 25, "trust": 25, "clockMin": 10},
                                    "feedback": "Exact! Continuing a 3-hour definitive reconstruction in the **lethal triad** guarantees death on the table. **Fix physiology in ICU**, return for definitive repair in **24–48 h**!"
                                },
                                {
                                    "label": "Spend 2 more hours performing a formal colon resection + hand-sewn anastomosis + tight fascial closure",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -35, "trust": -30, "clockMin": 90},
                                    "feedback": "Fatal! Prolonged cold OT time, acidosis, coagulopathy, and high IAP cause **irreversible arrest / abdominal compartment syndrome**."
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Safe OT Judgment Certified!",
                            "teachingPoint": "Unclear Calot's = **never clip**, **bail out (subtotal chole)**! Trauma **lethal triad** (acidosis, hypothermia, coagulopathy) = **Damage Control Surgery**!"
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Catastrophic OT Judgment Error.",
                            "teachingPoint": "Never cut without CVS; never prolong definitive anastomoses inside the trauma lethal triad."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-op-s01",
                    "type": "sequence",
                    "prompt": "Order **Strasberg's 3-step Critical View of Safety (CVS)** verification before clipping the cystic duct/artery.",
                    "orderedItems": [
                        "Clear the hepatocystic (Calot's) triangle of all fat and fibrous tissue",
                        "Separate the lower 1/3 of the gallbladder off the liver bed (cystic plate)",
                        "Confirm ONLY TWO tubular structures enter the gallbladder (no 3rd structure!)",
                        "Only THEN clip and divide cystic artery & cystic duct (bail out if unclear!)"
                    ]
                },
                {
                    "id": "v12-op-q01",
                    "type": "mcq",
                    "prompt": "What is the **#1 anatomical cause of MEDIAL recurrence** after open **Lichtenstein inguinal hernia mesh repair**?",
                    "options": [
                        "Using monofilament polypropylene mesh",
                        "Failing to overlap the mesh 1.5–2 cm medial to the pubic tubercle!",
                        "Leaving a 2 cm slit for the spermatic cord",
                        "Using local anesthesia"
                    ],
                    "answerIndex": 1,
                    "rationale": "Inadequate **medial overlap over the pubic tubercle** leaves a weak triangle where direct hernias recur — overlap by **1.5–2 cm**, anchoring to soft tissue (**avoid periosteum**!)."
                },
                {
                    "id": "v12-op-q02",
                    "type": "mcq",
                    "prompt": "Injury to the **long thoracic nerve (nerve of Bell, C5–C7)** during **Modified Radical Mastectomy (MRM)** causes:",
                    "options": [
                        "Inability to abduct beyond 15°",
                        "Winged scapula (serratus anterior paralysis!)",
                        "Numbness of medial upper arm",
                        "Wrist drop"
                    ],
                    "answerIndex": 1,
                    "rationale": "**Long thoracic n.** → *serratus anterior* (**winged scapula!**) · **Thoracodorsal n.** → *latissimus dorsi* · **Intercostobrachial n.** → *sensory loss medial upper arm*."
                },
                {
                    "id": "v12-op-q03",
                    "type": "mcq",
                    "prompt": "Which **3 structures** form the **trauma 'Lethal Triad'** triggering **Damage Control Surgery (DCS)**?",
                    "options": [
                        "Fever, leukocytosis, tachycardia",
                        "Hypothermia, Acidosis, Coagulopathy",
                        "Hypokalemia, alkalosis, hypertension",
                        "Anemia, jaundice, ascites"
                    ],
                    "answerIndex": 1,
                    "rationale": "**Hypothermia (<35°C) + Acidosis (pH <7.2) + Coagulopathy** feed on each other viciously — stop definitive surgery, **pack + control sepsis + temporary closure + ICU rewarm!**"
                },
                {
                    "id": "v12-op-q04",
                    "type": "mcq",
                    "prompt": "In **Auchincloss** vs **Patey** Modified Radical Mastectomy, what is the key difference?",
                    "options": [
                        "Auchincloss preserves BOTH pectoralis major & minor; Patey divides/removes pectoralis minor",
                        "Patey removes pectoralis major",
                        "Auchincloss removes the clavicle",
                        "There is no difference"
                    ],
                    "answerIndex": 0,
                    "rationale": "**Halsted (Radical):** removes both pec major & minor · **Patey (MRM):** divides pec minor for Level III clearance · **Auchincloss (most common MRM):** preserves **both** pec major & minor!"
                },
                {
                    "id": "v12-op-l01",
                    "type": "loadout",
                    "prompt": "Match each **axillary nerve at risk in MRM** to its **injured muscle/deficit**.",
                    "slots": [
                        {"key": "lt", "label": "Long thoracic n. (Bell)", "options": ["Serratus anterior → winged scapula", "Latissimus dorsi → weak adduction", "Medial upper arm numbness"]},
                        {"key": "td", "label": "Thoracodorsal n.", "options": ["Serratus anterior → winged scapula", "Latissimus dorsi → weak adduction", "Medial upper arm numbness"]},
                        {"key": "icb", "label": "Intercostobrachial n.", "options": ["Serratus anterior → winged scapula", "Latissimus dorsi → weak adduction", "Medial upper arm numbness"]}
                    ],
                    "answerMap": {
                        "lt": "Serratus anterior → winged scapula",
                        "td": "Latissimus dorsi → weak adduction",
                        "icb": "Medial upper arm numbness"
                    },
                    "rationale": "Every general surgery examiner asks all 3 nerves during breast case vivas!"
                },
                {
                    "id": "v12-op-f01",
                    "type": "flashcard",
                    "front": "What are the **3 surgical anatomical landmarks** to find a **retrocecal appendix** during open appendicectomy?",
                    "back": "Follow the **anterior taenia coli** of the cecum distally — **all 3 taeniae converge** directly at the **base of the appendix**! *(Ligate the appendicular artery inside the mesoappendix.)*"
                },
                {
                    "id": "v12-op-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **Difference between Fenestrating vs Reconstituting Subtotal Cholecystectomy**.",
                    "stages": [
                        {"q": "What is **Reconstituting** subtotal cholecystectomy?", "a": "Lower gallbladder wall is **closed (sutured/stapled)** leaving a tiny remnant pouch — **lower bile leak**, but small risk of **recurrent gallstones**."},
                        {"q": "What is **Fenestrating** subtotal cholecystectomy?", "a": "Remnant gallbladder is **left open** (posterior wall on liver bed ablated; cystic duct orifice closed from inside if visible + **drain placed**) — **higher early bile leak** (usually self-limiting), but **lower stone recurrence**!"},
                        {"q": "When do you NEVER hesitate to convert/bail out?", "a": "Whenever you **cannot clearly identify CVS**, feel hard **suspected malignancy**, or hit **uncontrollable portal/arterial bleeding**."}
                    ]
                }
            ]
        }
    ]
}

def main() -> int:
    OUT.write_text(json.dumps(PACK, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {OUT.name}: {len(PACK['modules'])} modules, "
          f"{sum(len(m['cases']) for m in PACK['modules'])} cases, "
          f"{sum(len(m['drills']) for m in PACK['modules'])} drills")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
