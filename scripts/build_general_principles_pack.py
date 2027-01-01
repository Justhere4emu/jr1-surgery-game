#!/usr/bin/env python3
"""Generate public/data/new/pack_new_general_principles.json — Complete General Principles of Surgery (A to Z)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "data" / "new" / "pack_new_general_principles.json"

PACK = {
    "schemaVersion": "1.0",
    "packId": "pack_new_general_principles",
    "packVersion": "1.0.0",
    "title": "General Principles of Surgery (A–Z Master Pack)",
    "priority": "P5",
    "origin": "new",
    "modules": [
        {
            "id": "mod-gen-metabolic-infections",
            "title": "Metabolic Response to Injury & Specific Surgical Infections",
            "subject": "General Surgery — Part I",
            "wing": "General Principles",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 16,
            "cheatCard": [
                "Cuthbertson: **Ebb** (0–24h shock, ↓CO/↓temp/↓VO2) → **Flow Catabolic** (3–10d, ↑cortisol/catecholamines, hyperglycemia, negative N2 balance) → **Flow Anabolic** (weeks, healing & protein rebuild).",
                "Gas gangrene (*C. perfringens*): **emergent radical debridement** + high-dose **IV Penicillin G + Clindamycin** (antitoxin!).",
                "Dirty wound + unknown/incomplete (<3 doses) tetanus history → **TT vaccine + TIG (250–500 IU IM, separate site!)**.",
                "Actinomycosis: **sulfur granules**, crosses fascial planes, lumpy jaw / post-appendectomy sinus → high-dose penicillin.",
            ],
            "abbreviations": ["IL-1", "IL-6", "NSTI", "SIRS", "ERAS", "TIG", "ATT", "TPN"],
            "briefing": [
                {
                    "id": "gen-meta-b01",
                    "title": "Cuthbertson Ebb & Flow Phases + Specific Surgical Infections",
                    "body": "Major surgery, burns, or trauma triggers a predictable neuroendocrine & cytokine storm (**IL-1, IL-6, TNF-α** → cortisol, glucagon, catecholamines, ADH, aldosterone). **ERAS** attenuates catabolism via early enteral feeding, multimodal analgesia, minimally invasive access, and avoiding prolonged fasting.\n\n**Sepsis Note:** Historic `SIRS` (≥2 of Temp, HR, RR/PaCO2, WBC) is sensitive but non-specific; **Sepsis-3** uses life-threatening organ dysfunction (**SOFA rise ≥2**).\n\n**Tetanus Prophylaxis (Check Wound & Immunization History):** Clean minor wound with ≥3 doses → TT only if >10 yr. Dirty/contaminated/puncture/crush wound with ≥3 doses → TT if >5 yr (NO TIG). **Dirty wound + <3 doses or unknown history → TT + TIG (250–500 IU IM, separate syringe & site!)**.",
                    "table": {
                        "headers": ["Topic / Organism", "Key Features & Classic Clue", "Core Management"],
                        "rows": [
                            [
                                "Ebb Phase (0–24 h)",
                                "Hypoperfusion/shock; **↓CO, ↓BMR, ↓temp, ↓O2 consumption**, ↑lactate & catecholamines",
                                "Resuscitate (xABCDE, restore perfusion, warm patient)",
                            ],
                            [
                                "Flow — Catabolic (3–10 d)",
                                "**↑BMR, ↑CO, ↑cortisol/glucagon**, insulin resistance, **proteolysis & negative N2 balance**, ADH/aldosterone salt-water retention",
                                "Source control, ERAS early enteral nutrition, glycemic control",
                            ],
                            [
                                "Flow — Anabolic (Weeks)",
                                "Normalizing hormones, positive N2 balance, protein & fat restoration",
                                "Rehab, high-protein diet, wound/scar follow-up",
                            ],
                            [
                                "Gas Gangrene (*C. perfringens*)",
                                "Severe pain, bronzed/dusky skin, foul thin discharge, **crepitus / muscle necrosis** (alpha-toxin = lecithinase)",
                                "**Emergent surgical debridement** + **IV Penicillin G + Clindamycin** (± hyperbaric O2 adjunct)",
                            ],
                            [
                                "Actinomycosis (*A. israelii*)",
                                "Chronic draining sinus crossing tissue planes ('lumpy jaw', ileocecal/IUD pelvic mass), **yellow sulfur granules**",
                                "Prolonged **high-dose Penicillin G → oral amoxicillin** ± drainage",
                            ],
                            [
                                "TB Cold Abscess",
                                "Fluctuant swelling **without warmth/redness/tenderness** (cervical collar-stud, psoas abscess)",
                                "Confirm via **CBNAAT/GeneXpert + AFB**; **ATT** (avoid wide open drainage → chronic TB sinus!)",
                            ],
                        ],
                    },
                    "qualifiers": [
                        "Verify hospital tetanus/TIG dosing (250 vs 500 IU) and empirical NSTI antibiotic protocol against local hospital SOP."
                    ],
                    "seniorTrap": "Never mistake a fluctuant **TB cold abscess** for a pyogenic abscess — doing a wide incision & drainage without ATT creates a lifelong non-healing TB sinus!",
                    "sources": [
                        {"citation": "SRB's Manual of Surgery — Metabolic Response & Surgical Infections", "badge": "Textbook", "verified": True},
                        {"citation": "Bailey & Love's Short Practice of Surgery 28e — Part I", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "gen-meta-c01",
                    "title": "Post-Trauma Crepitant Thigh — Gas Gangrene Alert",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 128 · BP 88/56 · RR 28 · Temp 38.9°C · SpO2 94% RA",
                            "prompt": "A 38M farm worker arrives 24 h after a muddy open thigh laceration with **agonizing pain out of proportion**, bronze skin discoloration, dishwater foul fluid, and palpable **crepitus**. What is your immediate priority?",
                            "choices": [
                                {
                                    "label": "Resuscitate (LR/cultures), start IV Penicillin/pip-tazo + Clindamycin, and call OT STAT for emergent debridement",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 15, "trust": 20, "clockMin": 10},
                                    "feedback": "Spot on! Gas gangrene / NSTI kills in hours — clindamycin halts bacterial alpha-toxin production immediately while OT preps.",
                                },
                                {
                                    "label": "Order an urgent MRI thigh first before calling the surgeon",
                                    "nextNode": "n_fail_mri",
                                    "fatal": True,
                                    "delta": {"stability": -40, "trust": -30, "clockMin": 90},
                                    "feedback": "NEVER delay emergent surgical debridement for MRI in overt crepitant gas gangrene/septic shock!",
                                },
                            ],
                        },
                        "n2": {
                            "vitals": "HR 112 · BP 98/64 · Lactate 5.8 mmol/L",
                            "prompt": "OT is ready in 15 min. Patient remembers **zero tetanus boosters since childhood**. Which tetanus prophylaxis do you order now?",
                            "choices": [
                                {
                                    "label": "Both Tetanus Toxoid (TT) vaccine AND Tetanus Immune Globulin (TIG) IM at separate sites",
                                    "nextNode": "n_win",
                                    "optimal": True,
                                    "delta": {"stability": 15, "trust": 15, "clockMin": 10},
                                    "feedback": "Correct! Dirty soil-contaminated wound + unknown/incomplete (<3 doses) history requires BOTH active (TT) and passive (TIG) immunization.",
                                },
                                {
                                    "label": "TT vaccine alone is sufficient because antibiotics are running",
                                    "nextNode": "n_fail_tig",
                                    "delta": {"stability": -15, "trust": -20, "clockMin": 10},
                                    "feedback": "Antibiotics and TT vaccine do NOT neutralize preformed toxin quickly enough — dirty wound with <3 doses needs TIG!",
                                },
                            ],
                        },
                        "n_win": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Patient Stabilized & Debrided in Time",
                            "teachingPoint": "Gas gangrene (*C. perfringens*): **emergent debridement + IV penicillin + clindamycin antitoxin** + **TT & TIG** (separate sites) for dirty unknown-status wounds.",
                        },
                        "n_fail_mri": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Delayed Diagnosis — Septic Shock Progressed",
                            "teachingPoint": "Gas gangrene / NSTI is a **clinical/operative diagnosis** — never delay OT for MRI in an unstable crepitant limb.",
                        },
                        "n_fail_tig": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Incomplete Tetanus Prophylaxis",
                            "teachingPoint": "Dirty wound + unknown or <3 lifetime TT doses mandates **BOTH TT vaccine and TIG (separate sites/syringes)**.",
                        },
                    },
                }
            ],
            "drills": [
                {
                    "id": "gen-meta-q01",
                    "type": "mcq",
                    "prompt": "Why is **Clindamycin** added to beta-lactam/penicillin therapy in **gas gangrene (*C. perfringens*) and NSTI**?",
                    "options": [
                        "It suppresses bacterial ribosomal protein & alpha-toxin synthesis regardless of inoculum phase (Eagle effect)",
                        "It reverses gangrene so surgery can be avoided",
                        "It provides superior Pseudomonas coverage",
                        "It neutralizes tetanus toxin directly",
                    ],
                    "answerIndex": 0,
                    "rationale": "Clindamycin inhibits 50S ribosomal toxin production and remains active during stationary phase when penicillins lose efficacy (Eagle effect).",
                },
                {
                    "id": "gen-meta-q02",
                    "type": "mcq",
                    "prompt": "Which finding characterizes the **Cuthbertson Ebb phase** (first ~24 hours after severe injury)?",
                    "options": [
                        "Positive nitrogen balance & muscle rebuilding",
                        "Decreased cardiac output, decreased metabolic rate, hypothermia & elevated lactate",
                        "High basal metabolic rate & peak proteolysis",
                        "Persistent fever & wound collagen cross-linking",
                    ],
                    "answerIndex": 1,
                    "rationale": "Ebb phase (0–24h) is a low-flow shock state (↓CO, ↓BMR, ↓temp); Flow phase brings hypermetabolism & catabolism (3–10d), followed by anabolism.",
                },
                {
                    "id": "gen-meta-q03",
                    "type": "mcq",
                    "prompt": "A chronic painless indurated jaw swelling discharges **yellow sulfur granules** from multiple sinuses across tissue planes. Most likely organism?",
                    "options": [
                        "Staphylococcus aureus",
                        "Actinomyces israelii",
                        "Mycobacterium tuberculosis",
                        "Pseudomonas aeruginosa",
                    ],
                    "answerIndex": 1,
                    "rationale": "Classic *Actinomyces* ('lumpy jaw', ileocecal, or pelvic IUD disease) produces sulfur granules and disregards tissue planes; treat with prolonged high-dose penicillin.",
                },
                {
                    "id": "gen-meta-q04",
                    "type": "mcq",
                    "prompt": "Which intervention is **avoided** as initial sole treatment for a painless, non-warm, fluctuant **cervical TB cold abscess**?",
                    "options": [
                        "Starting multi-drug ATT after CBNAAT/AFB confirmation",
                        "Dependent non-gravity aspiration through healthy skin (if tense/threatens rupture)",
                        "Wide dependent open incision & drainage without ATT",
                        "Sending aspirate for GeneXpert/CBNAAT and mycobacterial culture",
                    ],
                    "answerIndex": 2,
                    "rationale": "Wide open I&D of a TB cold abscess without ATT frequently leaves a persistent, non-healing tuberculous sinus.",
                },
                {
                    "id": "gen-meta-s01",
                    "type": "sequence",
                    "prompt": "Arrange the **Cuthbertson metabolic phases** after major surgery in chronological order:",
                    "orderedItems": [
                        "Ebb phase (0–24 h: hypoperfusion, ↓CO, ↓BMR, ↓temp)",
                        "Catabolic Flow phase (3–10 d: ↑cortisol, insulin resistance, negative N2 balance)",
                        "Anabolic Flow phase (weeks: positive N2 balance, tissue rebuild)",
                    ],
                    "rationale": "Resuscitation reverses the Ebb phase; ERAS protocols blunt the Catabolic Flow phase to accelerate recovery.",
                },
                {
                    "id": "gen-meta-l01",
                    "type": "loadout",
                    "scenario": "42M farmer with deep soil-contaminated shin laceration. Last tetanus shot: **unknown**.",
                    "slots": [
                        {"key": "active", "label": "Active Immunization", "options": ["None needed", "TT Vaccine (0.5 mL IM)"]},
                        {"key": "passive", "label": "Passive Immunization", "options": ["None needed", "TIG (250–500 IU IM, separate site)"]},
                        {"key": "wound", "label": "Closure Strategy", "options": ["Tight primary closure", "Irrigate + debride; delayed/loose closure"]},
                    ],
                    "answerMap": {
                        "active": "TT Vaccine (0.5 mL IM)",
                        "passive": "TIG (250–500 IU IM, separate site)",
                        "wound": "Irrigate + debride; delayed/loose closure",
                    },
                    "rationale": "Dirty wound + unknown (<3 doses) status demands TT + TIG at separate sites AND thorough irrigation/debridement (never seal soil/anaerobes inside!).",
                },
                {
                    "id": "gen-meta-f01",
                    "type": "flashcard",
                    "front": "Why does **oliguria occur physiologically** during the first 24–48 hours after major surgery even without renal failure?",
                    "back": "Surgical stress triggers **ADH (vasopressin) & aldosterone** release → free-water & Na+ retention (part of the Flow phase). Always check volume status/obstruction FIRST — do **NOT** reflexively flood with hypotonic D5W (hyponatremia/ODS risk)!",
                },
                {
                    "id": "gen-meta-q05",
                    "type": "mcq",
                    "prompt": "Which hormone/cytokine combination drives **post-op insulin resistance & muscle proteolysis** during the catabolic Flow phase?",
                    "options": [
                        "Insulin & IGF-1",
                        "Cortisol, catecholamines, glucagon & IL-1 / IL-6 / TNF-α",
                        "Calcitonin & somatostatin",
                        "Prolactin & erythropoietin",
                    ],
                    "answerIndex": 1,
                    "rationale": "Counter-regulatory hormones + pro-inflammatory cytokines mobilize amino acids (glutamine/alanine) from skeletal muscle for gluconeogenesis & acute-phase synthesis.",
                },
            ],
        },
        {
            "id": "mod-gen-ulcers-sinus-swelling",
            "title": "Ulcers, Sinuses, Fistulas & Classic Swelling Exam (SRB Viva)",
            "subject": "General Surgery — Part I",
            "wing": "General Principles",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 15,
            "cheatCard": [
                "**5 Ulcer Edges:** Sloping = **Healing** · Punched-out = **Trophic/Syphilis/Arterial** · Undermined = **TB** · Rolled/Beaded = **BCC** · Everted = **SCC**.",
                "**Sinus** = blind-ending tract (1 opening). **Fistula** = abnormal track linking **2 epithelial/endothelial surfaces**.",
                "**`FRIEND`** (why a fistula won't heal): **F**oreign body · **R**adiation · **I**nfection/TB/IBD · **E**pithelialization · **N**eoplasia · **D**istal obstruction.",
                "**Lipoma** = *slipping sign* (edges slip under finger). **Dermoid/Sebaceous cyst** = *punctum* (skin tethered, no slip).",
            ],
            "abbreviations": ["BCC", "SCC", "TB", "IBD", "DFU", "VLU", "SRB"],
            "briefing": [
                {
                    "id": "gen-ulc-b01",
                    "title": "5 Classic Ulcer Edges, Sinus vs Fistula (`FRIEND`) & Swelling Exam",
                    "body": "Examiners ask these on almost EVERY MBBS / JR1 long-case and short-case viva. **Edge** = outer rim meeting normal skin; **Floor** = exposed surface you *see*; **Base** = deep tissue you *feel* (induration = malignancy/chronicity!).\n\n**Sinus vs Fistula:** A **sinus** is a *blind* granulation-lined tract connecting a cavity to a surface (e.g., pilonidal, TB sinus). A **fistula** connects *two* epithelialized surfaces (e.g., entero-cutaneous, fistula-in-ano, AV fistula).\n\n**Non-Healing Fistula (`FRIEND` + high output/malnutrition):** **F**oreign body · **R**adiation · **I**nfection (TB / Crohn's) · **E**pithelialization of tract · **N**eoplasia · **D**istal obstruction.",
                    "table": {
                        "headers": ["Ulcer Edge / Sign", "Classic Appearance", "Signature Diagnosis"],
                        "rows": [
                            ["Sloping Edge", "Purple-blue inner rim fading into pink epithelium", "**Healing ulcer** (e.g., venous ulcer)"],
                            ["Punched-Out Edge", "Sharp vertical 90° drop", "**Trophic/neuropathic (DFU), gummatous syphilis, ischemic**"],
                            ["Undermined Edge", "Skin overhangs cavity underneath", "**Tuberculous ulcer** (also pressure ulcer / pyoderma)"],
                            ["Rolled (Beaded) Edge", "Pearly raised translucent border w/ telangiectasia", "**Basal Cell Carcinoma (BCC)** ('rodent ulcer')"],
                            ["Everted Edge", "Turned outward, heaped up, **indurated base**", "**Squamous Cell Carcinoma (SCC)** / ulcerated adenocarcinoma"],
                            ["Fluctuation (Paget's test)", "Fluid wave in 2 perpendicular planes (≥2 cm)", "**Fluid-filled cyst / abscess**"],
                            ["Transillumination", "Glows brilliantly red w/ penlight in dark room", "**Clear fluid**: hydrocele, cystic hygroma, ranula"],
                            ["Compressible vs Reducible", "Compressible empties on press & refills slowly; Reducible goes in w/ gurgle & returns on **cough**", "Compressible = **hemangioma/lymphangioma** · Reducible = **hernia**"],
                        ],
                    },
                    "seniorTrap": "A chronic **Marjolin's ulcer** is an aggressive SCC arising inside a chronic burn scar/venous ulcer/osteomyelitis sinus — ALWAYS biopsy any non-healing edge, new everted rim, or sudden foul discharge!",
                    "sources": [
                        {"citation": "SRB's Manual of Surgery — Ulcer, Sinus, Fistula & Swellings", "badge": "Textbook", "verified": True},
                        {"citation": "Das Manual on Clinical Surgery — Swelling & Ulcer Exam", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "gen-ulc-c01",
                    "title": "Persistent Low-Output Enterocutaneous Fistula",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 92 · BP 114/72 · Temp 37.1°C · Albumin 2.6 g/dL",
                            "prompt": "A 52M post-laparotomy patient has a persistent enteric sinus discharging 180 mL/day for 6 weeks despite good dressing care. Before considering surgical closure, what must you systematically rule out?",
                            "choices": [
                                {
                                    "label": "CT/fistulogram & nutrition workup checking FRIEND causes (foreign body, radiation, infection/IBD/TB, epithelialization, neoplasia, distal obstruction)",
                                    "nextNode": "n_win",
                                    "optimal": True,
                                    "delta": {"stability": 20, "trust": 20, "clockMin": 15},
                                    "feedback": "Textbook answer! Closing a fistula without fixing distal obstruction, TB/Crohn's, foreign body, or albumin malnutrition guarantees re-leak!",
                                },
                                {
                                    "label": "Schedule immediate primary skin-stitch closure at bedside tomorrow",
                                    "nextNode": "n_fail",
                                    "fatal": True,
                                    "delta": {"stability": -30, "trust": -25, "clockMin": 10},
                                    "feedback": "Stitching skin over a patent fistula causes trapped sepsis/abscess and guaranteed recurrence!",
                                },
                            ],
                        },
                        "n_win": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Fistula Workup Follows SNAP / FRIEND Principles",
                            "teachingPoint": "Remember **SNAP** (Sepsis control, Nutrition, Anatomy, Procedure) + **`FRIEND`** non-healing causes before planning definitive fistula closure.",
                        },
                        "n_fail": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Recurring Sepsis & Fistula Breakdown",
                            "teachingPoint": "Never close a fistula blindly without excluding **FRIEND** causes (especially distal obstruction, infection, foreign body, malignancy).",
                        },
                    },
                }
            ],
            "drills": [
                {
                    "id": "gen-ulc-q01",
                    "type": "mcq",
                    "prompt": "An ulcer over the medial aspect of the ankle has a **sloping purple-blue edge** transitioning to healthy pink skin. What does this edge indicate?",
                    "options": ["Tuberculous ulcer", "Healing ulcer (e.g., venous ulcer)", "Basal cell carcinoma", "Syphilitic gummatous ulcer"],
                    "answerIndex": 1,
                    "rationale": "Sloping edge = active epithelialization / **healing** ulcer. Undermined = TB; Rolled = BCC; Punched-out = trophic/syphilis; Everted = SCC.",
                },
                {
                    "id": "gen-ulc-q02",
                    "type": "mcq",
                    "prompt": "Which ulcer edge is classically **undermined** (skin overhangs the ulcer cavity)?",
                    "options": ["Healing traumatic ulcer", "Basal cell carcinoma", "Tuberculous ulcer", "Squamous cell carcinoma"],
                    "answerIndex": 2,
                    "rationale": "Mycobacterial caseation destroys subcutaneous fat faster than overlying epidermis → **undermined** edge.",
                },
                {
                    "id": "gen-ulc-q03",
                    "type": "mcq",
                    "prompt": "Which ulcer edge is classically **rolled / pearly beaded** with telangiectasia on sun-exposed face skin?",
                    "options": ["BCC (rodent ulcer)", "SCC", "TB ulcer", "Trophic DFU"],
                    "answerIndex": 0,
                    "rationale": "BCC has a pearly **rolled** edge; SCC has a heaped-up **everted** edge with indurated base.",
                },
                {
                    "id": "gen-ulc-q04",
                    "type": "mcq",
                    "prompt": "In the **`FRIEND`** mnemonic for a non-healing fistula, what do **F, R, E, D** stand for?",
                    "options": [
                        "Fever, Redness, Edema, Drainage",
                        "Foreign body, Radiation, Epithelialization, Distal obstruction",
                        "Fluid, Reflux, Embolism, Diabetes",
                        "Fat, Retraction, Erosion, Dehiscence",
                    ],
                    "answerIndex": 1,
                    "rationale": "`FRIEND`: **F**oreign body, **R**adiation, **I**nfection (TB/IBD), **E**pithelialization, **N**eoplasia, **D**istal obstruction.",
                },
                {
                    "id": "gen-ulc-q05",
                    "type": "mcq",
                    "prompt": "On clinical exam, what clearly separates a **sinus** from a **fistula**?",
                    "options": [
                        "Sinus always discharges bile; fistula always discharges pus",
                        "Sinus is a blind-ending tract (1 opening); fistula connects two epithelial/endothelial surfaces",
                        "Sinus is always malignant; fistula is always benign",
                        "Only fistulas are lined by granulation tissue",
                    ],
                    "answerIndex": 1,
                    "rationale": "Sinus = single opening blind tract; fistula = abnormal communication between two epithelial/endothelial surfaces.",
                },
                {
                    "id": "gen-ulc-l01",
                    "type": "loadout",
                    "scenario": "Match each classic bedside **swelling exam sign** to its signature diagnosis:",
                    "slots": [
                        {"key": "slip", "label": "Slipping sign (edge slips off finger)", "options": ["Lipoma", "Sebaceous cyst", "Hydrocele", "Hemangioma"]},
                        {"key": "trans", "label": "Brilliant transillumination", "options": ["Lipoma", "Sebaceous cyst", "Hydrocele", "Hemangioma"]},
                        {"key": "comp", "label": "Compressible (empties on press, refills slowly)", "options": ["Lipoma", "Sebaceous cyst", "Hydrocele", "Hemangioma"]},
                        {"key": "punc", "label": "Central punctum (skin tethered)", "options": ["Lipoma", "Sebaceous cyst", "Hydrocele", "Hemangioma"]},
                    ],
                    "answerMap": {
                        "slip": "Lipoma",
                        "trans": "Hydrocele",
                        "comp": "Hemangioma",
                        "punc": "Sebaceous cyst",
                    },
                    "rationale": "Four instant SRB viva giveaways: slipping sign = lipoma; transillumination = clear fluid (hydrocele/cystic hygroma); compressible = vascular malformation; punctum = epidermoid/sebaceous cyst.",
                },
                {
                    "id": "gen-ulc-f01",
                    "type": "flashcard",
                    "front": "Difference between **Floor** and **Base** of an ulcer (classic exam trap!)?",
                    "back": "**Floor** = the exposed inner surface you **SEE** (granulation, slough, eschar). **Base** = the deeper tissue underneath you **FEEL** (palpate for **induration** — hard/fixed base strongly suggests malignancy!).",
                },
                {
                    "id": "gen-ulc-q06",
                    "type": "mcq",
                    "prompt": "A **punched-out** painless plantar ulcer on the metatarsal head of a diabetic patient with warm foot and bounding pulses is classic for:",
                    "options": ["Venous stasis ulcer", "Neuropathic / trophic diabetic foot ulcer", "BCC", "TB ulcer"],
                    "answerIndex": 1,
                    "rationale": "High plantar pressure + sensory loss yields a callused **punched-out** trophic ulcer (always still check ABI/TBI to exclude mixed PAD!).",
                },
            ],
        },
        {
            "id": "mod-gen-energy-drains-stomas",
            "title": "Energy Devices, Surgical Drains & Stomas",
            "subject": "General Surgery — Part I",
            "wing": "General Principles",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 16,
            "cheatCard": [
                "**Monopolar:** needs return pad (watch burns & pacemakers!). **Bipolar:** current between tips only (no pad — safer near nerves/digits/pacemaker).",
                "**Harmonic:** ultrasonic 55.5 kHz, seals ≤5–7 mm, minimal lateral thermal spread. **LigaSure:** advanced bipolar feedback sealing up to 7 mm.",
                "**Drains:** Passive/open (Penrose, corrugated) vs Active/closed suction (JP, Hemovac, Redivac) — pull early once output drops & serous!",
                "**Ileostomy** = **RIF, spouted (Brooke)**, high liquid output (K+/Na+/Mg2+ loss!). **Colostomy** = **LIF, flush**, formed stool.",
            ],
            "abbreviations": ["JP", "ICD", "COAG", "CUT", "UWS", "RIF", "LLQ"],
            "briefing": [
                {
                    "id": "gen-eds-b01",
                    "title": "Electrosurgery / Energy Devices, Drains & Stoma Principles",
                    "body": "**Energy Devices in OT:** Choosing wrongly causes lateral thermal bowel/nerve injury or pacemaker failure. Remember **capacitive coupling & insulation failure** in laparoscopic monopolar instruments!\n\n**Stoma Assessment:** Always check **mucosa color** using a **clear glass test tube + torch** inside the lumen (pink = viable; dusky/black **below fascia** = emergent OT revision!).",
                    "table": {
                        "headers": ["Device / Drain / Stoma", "Mechanism / Anatomy", "Key JR1 Safety Rule"],
                        "rows": [
                            ["Monopolar (Bovie)", "Active tip → patient → **return grounding pad** (CUT = continuous low-V; COAG = interrupted high-V)", "Avoid alcohol prep pooling (fire!), place pad on clean dry muscle, **pacemaker/ICD caution**"],
                            ["Bipolar Forceps", "Current travels **only between the 2 tips** (NO return pad!)", "Safest near **facial/RLN nerves, digits, & pacemakers**"],
                            ["Harmonic (Ultrasonic)", "**55.5 kHz** mechanical vibration → hydrogen-bond protein denaturing", "Minimal lateral spread (~1–2 mm); seals vessels **≤5–7 mm**; **active blade stays HOT** (cool on tissue!)"],
                            ["LigaSure (Adv. Bipolar)", "Computer feedback impedance-controlled bipolar fusion", "Seals vessels **up to 7 mm**; minimal sticking/smoke"],
                            ["Passive Drains (Penrose / Corrugated)", "Gravity / capillary overflow (**open** system)", "Higher retrograde infection risk; pin/secure externally so it can't vanish inside!"],
                            ["Active Drains (JP / Hemovac / Redivac)", "**Closed negative-pressure** suction bulb/bottle", "Keep bulb compressed/charged; measure 24h output & color; **remove ASAP** once low/serous"],
                            ["Ileostomy (Brooke)", "**RIF**, **spouted (2–3 cm)** to protect skin from caustic alkaline effluent", "Liquid **high output (>1–1.5 L/d → dehydration, hyponatremia, hypoK/hypoMg)**"],
                            ["Colostomy (End/Loop)", "**LIF / LLQ**, **flush** with skin", "Semi-formed/formed stool; **lower fluid loss**; watch parastomal hernia & prolapse"],
                        ],
                    },
                    "seniorTrap": "If a fresh post-op stoma looks **black/dusky**, insert a lubricated **clear glass test tube with a penlight**: mucosal ischemia **above fascia** can often be observed; ischemia **below fascia** = **emergent OR revision** (perforation/peritonitis risk!).",
                    "sources": [
                        {"citation": "SAGES FUSE — Fundamental Use of Surgical Energy", "badge": "Guideline", "verified": True},
                        {"citation": "Bailey & Love's Short Practice of Surgery 28e — Stomas & Drains", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [],
            "drills": [
                {
                    "id": "gen-eds-q01",
                    "type": "mcq",
                    "prompt": "A patient with a permanent **cardiac pacemaker/ICD** needs minor bleeding control on a finger. Which energy modality is **safest**?",
                    "options": ["Monopolar coagulation mode", "Bipolar forceps", "High-voltage fulguration mode", "Grounded blend mode with pad on chest"],
                    "answerIndex": 1,
                    "rationale": "Bipolar current passes **only between the two tips** with no dispersive pad and minimal electromagnetic interference (no current traversing the chest/pacemaker!).",
                },
                {
                    "id": "gen-eds-q02",
                    "type": "mcq",
                    "prompt": "Why is an **ileostomy (Brooke)** intentionally constructed as a **2–3 cm everted spout**, unlike a flush colostomy?",
                    "options": [
                        "To increase colonic water absorption",
                        "To protect peristomal skin from caustic enzyme-rich liquid small-bowel effluent",
                        "To allow easy passage of hard feces",
                        "To prevent parastomal hernia completely",
                    ],
                    "answerIndex": 1,
                    "rationale": "Small-bowel effluent is alkaline and rich in proteolytic enzymes → rapid severe skin excoriation if the stoma sits flush.",
                },
                {
                    "id": "gen-eds-q03",
                    "type": "mcq",
                    "prompt": "A **Harmonic scalpel** seals vessels up to ~5–7 mm via:",
                    "options": [
                        "High-voltage monopolar arc through the patient",
                        "Ultrasonic (55.5 kHz) mechanical vibration causing protein denaturation",
                        "Laser photocoagulation",
                        "Cryoablation",
                    ],
                    "answerIndex": 1,
                    "rationale": "Harmonic uses mechanical ultrasonic vibration with minimal lateral thermal spread (~1–2 mm) — still keep the hot active blade away from bowel!",
                },
                {
                    "id": "gen-eds-q04",
                    "type": "mcq",
                    "prompt": "Which electrolyte/fluid disturbance is **most characteristic** of a **high-output ileostomy (>1.5 L/day)**?",
                    "options": [
                        "Hyperkalemia & water overload",
                        "Dehydration, hyponatremia, hypokalemia, hypomagnesemia & AKI",
                        "Severe metabolic alkalosis with hypercalcemia",
                        "Hypernatremic polycythemia",
                    ],
                    "answerIndex": 1,
                    "rationale": "Loss of isotonic alkaline small-bowel fluid drives volume depletion, prerenal AKI, **hypoK/hypoMg**, and hyperchloremic **normal AG metabolic acidosis**.",
                },
                {
                    "id": "gen-eds-q05",
                    "type": "mcq",
                    "prompt": "Which drain is an example of an **active closed-suction** drain vs a **passive open** drain?",
                    "options": [
                        "Penrose = active; Jackson-Pratt (JP) = passive",
                        "Jackson-Pratt (JP) / Hemovac = active closed; Penrose / corrugated sheet = passive open",
                        "Corrugated rubber = active; Redivac = passive",
                        "Both Penrose and JP are identical passive drains",
                    ],
                    "answerIndex": 1,
                    "rationale": "JP/Hemovac/Redivac maintain closed active negative pressure (lower retrograde infection than open Penrose/corrugated drains).",
                },
                {
                    "id": "gen-eds-s01",
                    "type": "sequence",
                    "prompt": "Order the bedside steps to evaluate a **POD-1 dusky/darkened stoma**:",
                    "orderedItems": [
                        "Remove pouch & gently clean peristomal skin/mucosa",
                        "Insert a lubricated clear glass test tube with a penlight into the lumen",
                        "Assess depth of ischemia (superficial mucosa above fascia vs full-thickness below fascia)",
                        "Notify Senior immediately — below-fascia necrosis requires emergent OT revision",
                    ],
                    "rationale": "Checking viability depth with a clear test tube & light distinguishes benign superficial edema/congestion from surgical emergency necrosis below fascia.",
                },
                {
                    "id": "gen-eds-l01",
                    "type": "loadout",
                    "scenario": "Match each **OT / ward scenario** to the ideal **device or drain**:",
                    "slots": [
                        {"key": "lap", "label": "Seal 6 mm mesenteric artery laparoscopically", "options": ["Monopolar CUT", "LigaSure / Harmonic", "Penrose drain"]},
                        {"key": "pacem", "label": "Fine nerve/pacemaker hemostasis", "options": ["Bipolar forceps", "Monopolar COAG", "Hemovac"]},
                        {"key": "mast", "label": "Closed suction under mastectomy flap", "options": ["Penrose open drain", "JP / Hemovac closed suction", "No tubing"]},
                    ],
                    "answerMap": {
                        "lap": "LigaSure / Harmonic",
                        "pacem": "Bipolar forceps",
                        "mast": "JP / Hemovac closed suction",
                    },
                    "rationale": "Advanced energy seals large vessels safely; bipolar protects nerves & pacemakers; closed suction prevents seroma while reducing infection.",
                },
                {
                    "id": "gen-eds-f01",
                    "type": "flashcard",
                    "front": "Why must you **NEVER** fire monopolar cautery over **wet alcohol/chlorhexidine skin prep**?",
                    "back": "**Operating room FIRE risk!** Alcohol-based prep must **dry completely** (pool-check umbilicus, hair, skin folds!) before draping or energizing any electrosurgical device.",
                },
            ],
        },
        {
            "id": "mod-gen-grafts-flaps-transplant",
            "title": "Skin Grafts, Flaps & Transplantation Immunology",
            "subject": "General Surgery — Part I",
            "wing": "General Principles",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 16,
            "cheatCard": [
                "**STSG (Thiersch)** = epidermis + *partial* dermis (donor heals spontaneously; **less primary**, **MORE secondary contraction**!). **FTSG (Wolfe)** = *full* dermis (donor closed primarily; **MORE primary**, **less secondary contraction** — best cosmesis!).",
                "**Graft Take Phases:** Plasmatic **imbibition** (0–48 h) → **Inosculation** (48–72 h) → **Neovascularization** (days 4–7).",
                "**NO graft** survives on **bare bone (no periosteum), bare cartilage (no perichondrium), bare tendon (no paratenon)** → use a **FLAP**!",
                "**Rejection:** Hyperacute (min–hr, preformed Ab/C4d) · Acute (days–mo, T-cell/Ab) · Chronic (mo–yr, fibrosis/vasculopathy).",
            ],
            "abbreviations": ["STSG", "FTSG", "RRT", "CNI", "MMF"],
            "briefing": [
                {
                    "id": "gen-gft-b01",
                    "title": "STSG vs FTSG, Flaps & Solid-Organ Transplantation Rejection",
                    "body": "A **graft** has **no** intrinsic blood supply (relies entirely on the recipient bed); a **flap** brings its **own** vascular pedicle (works over irradiated/avascular/bare bone beds!).\n\n**3 Phases of Skin Graft Take:** **(1) Plasmatic Imbibition (0–48 h):** absorbs nutrients by diffusion. **(2) Inosculation (48–72 h):** donor & recipient capillaries kiss/align. **(3) Neovascularization (days 4–7):** true ingrowth of new vessels.\n\n**Top Causes of Graft Failure:** **#1 Hematoma/Seroma** (lifts graft off bed!), **#2 Infection** (*Pseudomonas* / Group A *Strep*!), **#3 Shear/Movement**.\n\n**Core Transplant Immunosuppressants:** **Tacrolimus / Cyclosporine** (CNIs — nephrotoxicity, tremor, diabetes, ↑K+); **Mycophenolate (MMF)** (GI upset, leukopenia, **teratogenic**); **Steroids** (hyperglycemia, infection, poor healing).",
                    "table": {
                        "headers": ["Comparison", "STSG (Thiersch)", "FTSG (Wolfe)"],
                        "rows": [
                            ["Layers Taken", "Epidermis + **partial** dermis", "Epidermis + **entire** dermis"],
                            ["Donor Site", "Heals spontaneously (re-epithelializes); can reuse", "Must be **closed primarily** (limited size)"],
                            ["Primary Contraction (immediate)", "**Less**", "**MORE** (more elastin)"],
                            ["Secondary Contraction (healing)", "**MORE** (myofibroblasts!)", "**Less** (best cosmesis: face, eyelids, hands)"],
                            ["Resistance to Infection / Take", "**Higher take** (even on suboptimal bed)", "Needs pristine vascular bed"],
                            ["Typical Uses", "Large burns, chronic ulcers (can be **meshed**)", "Face, fingertip, eyelid, contracture release"],
                        ],
                    },
                    "table_secondary_note": "Rejection timing: Hyperacute (minutes–hours, preformed Ab → irreversible graft loss, remove!) · Acute (days–months, T-cell/Ab → pulse steroids/ATG) · Chronic (months–years, concentric arteriosclerosis/fibrosis).",
                    "seniorTrap": "Exam favorite: **STSG** has **MORE secondary contraction** (wrinkles/distorts over joints/eyelids), whereas **FTSG** has **MORE primary** contraction immediately after harvest but resists secondary scarring!",
                    "sources": [
                        {"citation": "Bailey & Love's Short Practice of Surgery 28e — Grafts, Flaps & Transplantation", "badge": "Textbook", "verified": True},
                        {"citation": "SRB's Manual of Surgery — Plastic Surgery & Transplantation", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [],
            "drills": [
                {
                    "id": "gen-gft-q01",
                    "type": "mcq",
                    "prompt": "Which statement correctly contrasts **STSG (Thiersch)** and **FTSG (Wolfe)** contraction?",
                    "options": [
                        "STSG has MORE secondary contraction; FTSG has MORE primary contraction",
                        "STSG has MORE primary contraction; FTSG has MORE secondary contraction",
                        "Neither graft undergoes contraction",
                        "Both donor sites must always be closed primarily",
                    ],
                    "answerIndex": 0,
                    "rationale": "FTSG has more dermis/elastin (**more primary** immediate recoil), while STSG lets myofibroblasts pull strongly during healing (**more secondary** contraction).",
                },
                {
                    "id": "gen-gft-q02",
                    "type": "mcq",
                    "prompt": "A traumatic shin defect exposes **bare cortical tibia stripped of periosteum**. Best coverage option?",
                    "options": [
                        "Meshed STSG directly over bare bone",
                        "Unmeshed FTSG directly over bare bone",
                        "Vascularized local/free muscle or fasciocutaneous FLAP",
                        "Leave exposed to dry air until bone softens",
                    ],
                    "answerIndex": 2,
                    "rationale": "Skin grafts need a vascularized bed — **NO graft takes on bare bone/cartilage/tendon** lacking periosteum/perichondrium/paratenon. Bring a **flap** with its own blood supply!",
                },
                {
                    "id": "gen-gft-q03",
                    "type": "mcq",
                    "prompt": "What is the **#1 most common cause** of skin graft failure in the first 48 hours?",
                    "options": [
                        "Vitamin C deficiency",
                        "Hematoma or seroma separating graft from recipient bed",
                        "Using a tie-over bolster dressing",
                        "Donor site itching",
                    ],
                    "answerIndex": 1,
                    "rationale": "Fluid/blood beneath a graft blocks plasmatic imbibition and inosculation — inspect/drain gently if suspected! (#2 = infection, especially GAS/*Pseudomonas*; #3 = shear).",
                },
                {
                    "id": "gen-gft-q04",
                    "type": "mcq",
                    "prompt": "Ten minutes after releasing vascular clamps on a **kidney transplant**, the graft turns **mottled, cyanotic, and flaccid**. Diagnosis & mechanism?",
                    "options": [
                        "Acute T-cell mediated rejection (treat with steroids)",
                        "Chronic allograft nephropathy (fibrosis)",
                        "Hyperacute rejection (preformed ABO/HLA antibodies + complement C4d)",
                        "Tacrolimus tremor",
                    ],
                    "answerIndex": 2,
                    "rationale": "**Hyperacute rejection** occurs within minutes–hours due to preformed recipient antibodies → widespread thrombosis & irreversible necrosis (remove graft immediately!).",
                },
                {
                    "id": "gen-gft-q05",
                    "type": "mcq",
                    "prompt": "Which classic adverse effect is shared by **calcineurin inhibitors (Tacrolimus / Cyclosporine)**?",
                    "options": [
                        "Severe bone marrow aplasia alone",
                        "Nephrotoxicity, hypertension, neurotoxicity/tremor & hyperkalemia",
                        "Hypokalemia & hypothyroidism",
                        "Pulmonary fibrosis",
                    ],
                    "answerIndex": 1,
                    "rationale": "Both tacrolimus and cyclosporine cause dose-dependent afferent arteriolar **nephrotoxicity**, HTN, tremor, hyperglycemia (more w/ tacrolimus), and hyperkalemia.",
                },
                {
                    "id": "gen-gft-s01",
                    "type": "sequence",
                    "prompt": "Arrange the **3 phases of skin graft take** in chronological order:",
                    "orderedItems": [
                        "Plasmatic imbibition (0–48 h: passive diffusion from wound bed)",
                        "Inosculation (48–72 h: alignment/kissing of donor & recipient capillaries)",
                        "Neovascularization (days 4–7: true ingrowth of new vessels)",
                    ],
                    "rationale": "Immobilizing the graft (e.g., tie-over bolster) during days 1–5 protects delicate inosculation & neovascularization from shear.",
                },
                {
                    "id": "gen-gft-f01",
                    "type": "flashcard",
                    "front": "What is the key difference between a **Random-Pattern Flap** and an **Axial-Pattern Flap**?",
                    "back": "**Random flap** relies on unnamed dermal/subdermal plexuses (strict length:width ratio limit, typically ~1:1 to 2:1 on limbs / higher on face). **Axial flap** contains a **named direct artery & vein** (allows much longer length & reliable arc!).",
                },
                {
                    "id": "gen-gft-q06",
                    "type": "mcq",
                    "prompt": "Which **organ-transplant immunosuppressant** must be stopped/switched before pregnancy because it is strongly **teratogenic**?",
                    "options": [
                        "Prednisolone",
                        "Mycophenolate mofetil (MMF)",
                        "Normal saline",
                        "Paracetamol",
                    ],
                    "answerIndex": 1,
                    "rationale": "MMF carries high risk of miscarriage and congenital malformations — transition to azathioprine under transplant team guidance pre-conception.",
                },
            ],
        },
        {
            "id": "mod-gen-lap-onco-palliative",
            "title": "Laparoscopy Principles, Oncology Staging & Palliative Care",
            "subject": "General Surgery — Part I",
            "wing": "General Principles",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 16,
            "cheatCard": [
                "**CO2 Pneumoperitoneum (12–15 mmHg):** ↑SVR, ↓CO (if >15), ↑PaCO2 (hypercapnia), ↓FRC, ↓UOP, shoulder-tip phrenic pain!",
                "**Suspected CO2 Gas Embolism** (sudden ↓EtCO2, mill-wheel murmur, shock): Stop CO2, deflate, **Durant maneuver (left lateral Trendelenburg)**, 100% O2, aspirate CVC!",
                "**Oncology Margins:** **R0** = microscopically clear · **R1** = microscopic residual · **R2** = gross/macroscopic residual! (Always **excise biopsy tract** in extremity sarcoma!)",
                "**WHO Analgesic Ladder:** Step 1 Non-opioid (PCM/NSAID) → Step 2 Weak opioid (tramadol/codeine) → Step 3 Strong opioid (**morphine; avoid in renal failure → M6G accumulates! Use fentanyl**).",
            ],
            "abbreviations": ["IAP", "PaCO2", "EtCO2", "SVR", "FRC", "TNM", "M6G", "WHO"],
            "briefing": [
                {
                    "id": "gen-lop-b01",
                    "title": "Laparoscopic Entry/CO2 Physiology, Oncology Margins & WHO Ladder",
                    "body": "**Why CO2 for Pneumoperitoneum?** Colorless, non-combustible, inexpensive, and **rapidly absorbed/buffered** in blood (lower gas-embolism lethality than air — though still fatal if large!).\n\n**Safe Port Entry:** **Hasson open technique** = safest in prior midline laparotomy! **Palmer's point** (LUQ, 3 cm below costal margin in MCL — decompress stomach with NG first!) = preferred alternative when periumbilical adhesions exist.\n\n**Surgical Oncology Rules:** **Never** shell out or contaminate a suspected **soft-tissue sarcoma** — perform **core needle biopsy** aligned along the planned definitive incision so the **biopsy tract is excised en bloc**!\n\n**WHO 3-Step Analgesic Ladder (+ adjuvants + prophylactic laxative with opioids!):** Step 1 (Mild) Paracetamol/NSAIDs → Step 2 (Moderate) Weak opioid → Step 3 (Severe) Strong opioid (Morphine/Oxycodone/Fentanyl — **in CKD/AKI, avoid morphine** because active metabolite **M6G** causes prolonged sedation/respiratory depression!).",
                    "table": {
                        "headers": ["Domain", "Key Concept / Classification", "Practical JR1 Rule"],
                        "rows": [
                            ["CO2 Pneumoperitoneum (12–15 mmHg)", "↑SVR, ↓venous return (if >15), ↑PaCO2/peak airway pressure, ↓FRC, ↓UOP", "Use lowest effective IAP; tell anesthesia before reverse Trendelenburg!"],
                            ["CO2 Gas Embolism", "Sudden **↓EtCO2**, hypotension, **mill-wheel murmur**", "Stop CO2, deflate, **Durant maneuver (left lateral Trendelenburg)**, 100% O2, aspirate via CVC"],
                            ["Oncology Margins", "**R0** (microscopically clean) · **R1** (microscopic tumor at margin) · **R2** (gross residual left behind)", "Always orient specimen w/ **long = lateral, short = superior** sutures!"],
                            ["Biopsy Types", "FNAC (cells only) vs **CNB** (architecture + IHC) vs Incisional (large mass) vs Excisional (small melanoma)", "Plan biopsy **along future incision** so tract is removed en bloc"],
                            ["Neoadjuvant vs Adjuvant vs Palliative", "Pre-op shrink/downstage vs post-op microscopic control vs symptom/QoL relief", "Include early **palliative/pain team** in incurable stage IV disease"],
                        ],
                    },
                    "seniorTrap": "Sudden crash in **EtCO2** (NOT a rise!) during laparoscopy + hypotension = **massive CO2 gas embolism** — **deflate immediately & roll LEFT side down (Durant maneuver)** to trap gas in the RV apex!",
                    "sources": [
                        {"citation": "SAGES / Bailey & Love 28e — Minimal Access & Oncology Principles", "badge": "Textbook", "verified": True},
                        {"citation": "WHO Cancer Pain Ladder & NCCN Adult Cancer Pain", "badge": "Guideline", "verified": True},
                    ],
                }
            ],
            "cases": [],
            "drills": [
                {
                    "id": "gen-lop-q01",
                    "type": "mcq",
                    "prompt": "Midway through laparoscopic cholecystectomy, **EtCO2 suddenly plummets**, BP drops to 65/40, and a **mill-wheel murmur** is heard. Next **immediate** maneuver?",
                    "options": [
                        "Increase CO2 insufflation pressure to 20 mmHg",
                        "Deflate pneumoperitoneum, stop CO2, 100% O2, & Durant maneuver (left lateral Trendelenburg)",
                        "Place patient upright (reverse Trendelenburg)",
                        "Give IV furosemide alone",
                    ],
                    "answerIndex": 1,
                    "rationale": "Sudden ↓EtCO2 + shock = **CO2 gas embolism**. Deflate immediately and position **left lateral head-down (Durant)** to keep the gas bubble in the RV apex away from the pulmonary artery!",
                },
                {
                    "id": "gen-lop-q02",
                    "type": "mcq",
                    "prompt": "Where is **Palmer's point** (alternative laparoscopic entry when periumbilical adhesions are suspected)?",
                    "options": [
                        "Right iliac fossa at McBurney's point",
                        "3 cm below the left costal margin in the mid-clavicular line (LUQ — NG tube first!)",
                        "Suprapubic midline 2 cm above symphysis",
                        "Left 5th intercostal space mid-axillary line",
                    ],
                    "answerIndex": 1,
                    "rationale": "Palmer's point (LUQ) avoids midline adhesions — ALWAYS decompress the stomach with an NG/OG tube first & avoid if splenomegaly!",
                },
                {
                    "id": "gen-lop-q03",
                    "type": "mcq",
                    "prompt": "A surgical pathology report reads **`R1 resection`**. What does this mean?",
                    "options": [
                        "Gross visible tumor left behind",
                        "Complete microscopically negative margin",
                        "Microscopic residual tumor cells present at the resection margin",
                        "Recurrent distant metastasis",
                    ],
                    "answerIndex": 2,
                    "rationale": "**R0** = microscopically clear; **R1** = microscopic margin positive; **R2** = macroscopic/gross residual tumor left behind.",
                },
                {
                    "id": "gen-lop-q04",
                    "type": "mcq",
                    "prompt": "Why must a **biopsy of a suspected extremity soft-tissue sarcoma** be placed **longitudinally along the planned excision line**?",
                    "options": [
                        "It heals faster transversely",
                        "So the entire biopsy tract can be excised en bloc at definitive resection (prevents local seeding/recurrence!)",
                        "To avoid hitting the skin",
                        "Transverse incisions cannot be sutured",
                    ],
                    "answerIndex": 1,
                    "rationale": "A poorly placed transverse biopsy forces a massive tissue sacrifice or leaves tumor-seeded tract behind!",
                },
                {
                    "id": "gen-lop-q05",
                    "type": "mcq",
                    "prompt": "Which **strong opioid** is preferred in **severe CKD / AKI** cancer pain (Step 3 WHO ladder) instead of morphine?",
                    "options": [
                        "High-dose morphine (safe in all eGFRs)",
                        "Fentanyl (minimal active renally cleared metabolites vs morphine-6-glucuronide!)",
                        "Meperidine (pethidine)",
                        "Ibuprofen 800 mg TDS",
                    ],
                    "answerIndex": 1,
                    "rationale": "Morphine-6-glucuronide (**M6G**) & normeperidine accumulate in renal failure → respiratory depression/seizures. **Fentanyl** (or hydromorphone carefully) is safer!",
                },
                {
                    "id": "gen-lop-s01",
                    "type": "sequence",
                    "prompt": "Order the steps for safe **Hasson open laparoscopic port entry**:",
                    "orderedItems": [
                        "Make small curved periumbilical incision & dissect down to linea alba/rectus sheath",
                        "Place stay sutures on each fascial edge and incise fascia cleanly",
                        "Open peritoneum under direct vision & sweep finger to confirm NO adherent bowel",
                        "Insert blunt Hasson cannula, anchor to stay sutures & begin low-flow CO2 insufflation",
                    ],
                    "rationale": "Direct-vision entry dramatically reduces blind bowel and major retroperitoneal vessel injury in patients with prior abdominal surgery.",
                },
                {
                    "id": "gen-lop-v01",
                    "type": "viva",
                    "title": "General Principles Viva — Post-Op Complications, Margins & Pain",
                    "specialty": "General Surgery — Part I",
                    "openingStem": "A 60M with Stage III extremity sarcoma (eGFR 22 mL/min) develops a dusky non-healing biopsy scar and severe pain post-op.",
                    "stages": [
                        {
                            "label": "Biopsy & Margin Planning",
                            "prompt": "How should you have biopsied this thigh mass initially, and what do R0/R1/R2 mean?",
                            "modelAnswer": "Image FIRST (MRI thigh), then **longitudinal core needle biopsy** in line with planned resection so the tract is excised en bloc. **R0** = microscopically clear margin; **R1** = microscopic residual; **R2** = gross residual.",
                            "keyPoints": ["MRI before biopsy", "Longitudinal CNB tract", "R0 / R1 / R2 definitions"],
                        },
                        {
                            "label": "Defect Coverage",
                            "prompt": "If resection leaves bare tibial cortex without periosteum, can you put an STSG? Why?",
                            "modelAnswer": "**No** — grafts (STSG/FTSG) need a vascularized recipient bed and **fail** on bare bone, cartilage, or tendon lacking periosteum/perichondrium/paratenon. Use a **vascularized flap**!",
                            "keyPoints": ["No graft on bare bone", "Periosteum required", "Vascularized flap instead"],
                        },
                        {
                            "label": "WHO Pain Ladder in CKD",
                            "prompt": "He has severe pain with eGFR 22. Which analgesic do you choose and what must you co-prescribe?",
                            "modelAnswer": "Avoid NSAIDs & morphine (**M6G** accumulates in renal failure!). Use **paracetamol + titrated fentanyl** (WHO Step 3) plus prophylactic **laxative** (opioid constipation never develops tolerance!).",
                            "keyPoints": ["Avoid NSAIDs & morphine (M6G)", "Fentanyl preferred", "Co-prescribe laxative"],
                        },
                    ],
                    "examinerTrap": "Always co-prescribe a **stimulant/osmotic laxative** whenever starting scheduled opioids — tolerance develops to nausea/sedation, **NEVER to constipation**!",
                },
                {
                    "id": "gen-lop-f01",
                    "type": "flashcard",
                    "front": "What causes **referred right shoulder-tip pain** after laparoscopic cholecystectomy?",
                    "back": "Residual **CO2 gas** irritates the diaphragm (**phrenic nerve C3–C5**), referring pain to the **supraclavicular / shoulder-tip dermatome (C3–C4)**! Reassure & give simple analgesia (also exclude bile leak/peritonitis if fever/tachycardia!).",
                },
            ],
        },
    ],
}

OUT.write_text(json.dumps(PACK, indent=2, ensure_ascii=False), encoding="utf-8")
mods = PACK["modules"]
print(
    f"[OK] Wrote {OUT.name}: {len(mods)} modules | "
    f"{sum(len(m['briefing']) for m in mods)} briefings | "
    f"{sum(len(m['cases']) for m in mods)} cases | "
    f"{sum(len(m['drills']) for m in mods)} drills"
)
