#!/usr/bin/env python3
"""Generate public/data/new/pack_new_jr1_jr2_gems.json — Complete JR1/JR2 Missing & Light Gems (4 Modules)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "data" / "new" / "pack_new_jr1_jr2_gems.json"

PACK = {
    "schemaVersion": "1.0",
    "packId": "pack_new_jr1_jr2_gems",
    "packVersion": "1.3.0",
    "title": "JR1/JR2 Missing & Light Gems — Ward/ICU, GI, Trauma/Stone & Paperwork",
    "priority": "P5",
    "origin": "new",
    "modules": [
        # ─────────────────────────────────────────────────────────────
        # 1. DAILY WARD & ICU MICRO-SKILLS
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-jr2-ward-icu-skills",
            "title": "Daily Ward & ICU Skills — ICD/CVC Removal, LA Doses, Trach, NPWT & Vent",
            "subject": "JR1/JR2 Ward & ICU Mastery",
            "wing": "JR1 Ward Ops",
            "priority": "P4",
            "origin": "new",
            "estMinutes": 24,
            "cheatCard": [
                "**Local Anesthetic Max Doses**: **Lignocaine plain** = **3–4.5 mg/kg** (max ~300 mg) · **with adrenaline** = **7 mg/kg** (max ~500 mg) · **Bupivacaine plain** = **2–2.5 mg/kg** (with epi **3 mg/kg**). *1% = 10 mg/mL!* (LAST → **20% Lipid Emulsion!**)",
                "**Tracheostomy Dislodgement**: **<7 days** (*immature tract!*) = **DO NOT force tube blindly** (creates false pretracheal passage!) → **oral ETT intubation!** **≥7–10 days** (*mature tract*) = carefully reinsert same/1-size-smaller tube!",
                "**ICD Removal**: output **<100–200 mL/24 h**, **NO air leak (no bubbling)**, **lung expanded on CXR** → pull swiftly at **full expiration / Valsalva** + occlusive dressing! **CVC Removal**: **supine / Trendelenburg**, pull during **expiration/hum**, firm pressure + **occlusive dressing** (*prevents air embolism!*).",
                "**NPWT / VAC (`−125 mmHg`)** — **4 Absolute Contraindications**: **exposed major vessel/nerve/unprotected bowel** (fistula!), **untreated osteomyelitis**, **malignancy in wound**, **necrotic eschar** (debride first!).",
            ],
            "abbreviations": ["NPWT", "VAC", "ICD", "CVC", "CLABSI", "PBW", "PEEP", "LAST", "C. diff"],
            "briefing": [
                {
                    "id": "jr2-wicu-b01",
                    "title": "Tracheostomy Care, Line/Tube Removal, LA Max Doses, NPWT, ARDSnet & C. diff",
                    "body": "These are the **exact high-stakes bedside micro-skills** JR1s and JR2s execute every single week — where one tiny error (blindly jamming a Day-3 tracheostomy, pulling a CVC upright, exceeding lignocaine max dose, or putting VAC on bare bowel) causes sudden death.\n\n**Local Anesthetic Concentration Trick (Daily Minor OT Math):**\n- **1% solution = 10 mg/mL** · **2% = 20 mg/mL** · **0.5% = 5 mg/mL** · **0.25% = 2.5 mg/mL**.\n- Example: **60 kg adult**, **2% lignocaine plain** (`4.5 mg/kg` = 270 mg max → **`13.5 mL` max**!). *(With adrenaline `7 mg/kg` = 420 mg → **`21 mL` max**! Never use adrenaline on end-arteries? Modern hand/digit blocks with low-dose epi are safe in non-ischemic digits per evidence, though avoid in severe PVD/vasospasm/penis per local SOP.)*",
                    "table": {
                        "headers": ["Bedside Skill / Topic", "Key Numbers & Safety Rule", "Never-Miss Trap"],
                        "rows": [
                            ["Tracheostomy Care & Decannulation", "Cuff pressure **20–30 cmH₂O**; clean inner cannula; **downsize → capping trial** (deflated cuff!) → decannulate", "**<7 days dislodgement**: **NO blind reinsertion** → **intubate orally!**"],
                            ["ICD (Chest Tube) Removal", "**Zero bubbling/air leak**, serous **<100–200 mL/24 h**, expanded CXR → pull on **full expiration / Valsalva**", "Seal immediately with petroleum/occlusive gauze (watch PTX recurrence!)"],
                            ["CVC Removal & CLABSI", "**Trendelenburg / supine**, pull on **expiration/hum**, pressure **5–10 min** + airtight dressing; **stay supine 30 min**", "Sitting upright while pulling → **lethal venous air embolism** (left lateral Trendelenburg — *Durant maneuver*!)"],
                            ["NPWT / VAC Therapy", "Continuous/intermittent **−125 mmHg**; change foam every **48–72 h**", "**NEVER** place over **malignancy, exposed vessel/nerve/bowel, necrotic eschar, or untreated osteomyelitis**"],
                            ["ARDSnet Ventilator Basics", "**Low TV = 6 mL/kg PBW**, **Pplat <30 cmH₂O**, **driving pressure <15**, titrate PEEP/FiO₂, SpO₂ 88–95%", "High TV (10–12 mL/kg) causes **volutrauma / barotrauma**!"],
                            ["*C. difficile* Colitis", "Post-abx watery diarrhea + leukocytosis; **toxin EIA / NAAT**", "**1st-line: Oral Vancomycin or Fidaxomicin** (stop offending abx!). **Fulminant/toxic megacolon**: **subtotal colectomy + end ileostomy!**"],
                        ],
                    },
                    "media": [],
                    "qualifiers": [
                        "Verify exact lignocaine/bupivacaine limits (3 vs 4.5 mg/kg plain) and tracheostomy decannulation steps with your anesthesia/ENT hospital SOP."
                    ],
                    "seniorTrap": "If a **CVC removal** patient suddenly coughs, turns hypoxic, and develops a classic **'mill-wheel' murmur**, suspect **venous air embolism** → immediately clamp/occlude hole, give **100% O₂**, place **LEFT lateral decubitus + Trendelenburg (*Durant's position*)** to trap air in the RV apex!",
                    "sources": [
                        {"citation": "BTS Pleural Procedures 2023 / National Tracheostomy Safety Project", "badge": "Guideline", "verified": True},
                        {"citation": "ARDSnet Low-Tidal-Volume Protocol / IDSA C. difficile Guideline", "badge": "Guideline", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "jr2-wicu-c01",
                    "title": "Day-3 Dislodged Tracheostomy + CVC Air Embolism Alert",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 132 | BP 90/58 | SpO2 plummeting 94% → 72% | POD 3 fresh surgical tracheostomy — tube sitting on chest!",
                            "prompt": "A restless ICU patient pulls out his **3-day-old tracheostomy tube** (*immature tract!*). SpO2 is dropping fast. What is the **SAFEST immediate airway move**?",
                            "meters": {"stability": 45, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "Apply **100% O₂ to face AND stoma**, **cover stoma briefly if patent upper airway**, call ENT/anesthesia STAT, and prepare for **ORAL endotracheal intubation** (*DO NOT blindly jam tube back into fresh <7d tract!*)",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 25, "trust": 25, "clockMin": 2},
                                    "feedback": "Life-saving! Before **day 7–10**, the tracheocutaneous tract has **NOT matured** — blindly pushing the tube shoves it into the **false pretracheal plane**, causing tension pneumomediastinum & death!"
                                },
                                {
                                    "label": "Forcefully push the tracheostomy tube straight back into the neck hole with no guide and bag vigorously",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -40, "trust": -35, "clockMin": 3},
                                    "feedback": "Fatal false-passage error! Bagging air into the pretracheal mediastinum causes massive subcutaneous emphysema and complete airway loss!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Next morning ward round: Nurse removes IJ CVC with patient **sitting upright at 60°** → sudden cough, chest pain, SpO2 78%, BP 74/42!",
                            "prompt": "Classic **acute venous air embolism** during upright CVC removal! Immediate life-saving positioning?",
                            "choices": [
                                {
                                    "label": "Seal neck site with airtight gauze, give **100% O₂**, place **LEFT lateral decubitus + Trendelenburg (*Durant maneuver*)** to trap air bubble in RV apex away from pulmonary outflow!",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 25, "trust": 25, "clockMin": 1},
                                    "feedback": "Textbook! **Left side down + head down** floats the air embolus back into the **RV apex** so blood can exit the RVOT while high-flow O₂ accelerates bubble resorption!"
                                },
                                {
                                    "label": "Sit the patient bolt upright at 90° and take a portable chest X-ray first",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -35, "trust": -30, "clockMin": 10},
                                    "feedback": "Sitting upright drives the air bubble straight into the **pulmonary artery outflow tract** → obstructive shock & cardiac arrest!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Airway & Air Embolism Mastered!",
                            "teachingPoint": "Fresh **<7-day trach dislodgement** = **oral ETT** (no blind pushing!). **CVC removal** = **supine/Trendelenburg + expiration**; air embolism = **left lateral Trendelenburg (Durant)** + 100% O₂!"
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Preventable ICU Airway/Line Error.",
                            "teachingPoint": "Never force a Day-3 tracheostomy blindly; never pull a CVC sitting upright!"
                        }
                    }
                }
            ],
            "drills": [
                {"id": "jr2-wicu-q01", "type": "mcq", "prompt": "What is the **MAXIMUM safe volume of 2% lignocaine PLAIN** (*without* adrenaline; max **4.5 mg/kg**, capped ~300 mg) for a **60 kg adult**? (*Hint: 2% = 20 mg/mL!*)", "options": ["3.5 mL", "13.5 mL (270 mg)", "30 mL (600 mg)", "50 mL (1,000 mg)"], "answerIndex": 1, "rationale": "`60 kg × 4.5 mg/kg = 270 mg`. Since **2% = 20 mg/mL**, `270 ÷ 20 = 13.5 mL`! Exceeding max dose risks **LAST** (metallic taste, tinnitus, seizures, arrest → **20% Intralipid!**)."},
                {"id": "jr2-wicu-q02", "type": "mcq", "prompt": "In **ARDSnet lung-protective ventilation**, what is the target **tidal volume (TV)** and **plateau pressure (Pplat)**?", "options": ["10–12 mL/kg actual weight · Pplat <45", "6 mL/kg Predicted Body Weight (PBW) · Pplat <30 cmH₂O", "3 mL/kg actual weight · Pplat <10", "15 mL/kg ideal weight · ignore Pplat"], "answerIndex": 1, "rationale": "Calculate **PBW from HEIGHT** (never obese actual weight!) → **6 mL/kg PBW**, **Pplat <30 cmH₂O**, **driving pressure (Pplat − PEEP) <15**!"},
                {"id": "jr2-wicu-q03", "type": "mcq", "prompt": "Which of the following is an **ABSOLUTE contraindication** to applying **NPWT / VAC wound dressing**?", "options": ["Clean granulating diabetic foot ulcer after debridement", "Exposed femoral artery / untreated enteric fistula / wound malignancy", "Open laparotomy wound healing over mesh", "Split-thickness skin graft bolster"], "answerIndex": 1, "rationale": "Never apply suction foam directly over **exposed blood vessels, nerves, organs, unexplored fistulae, malignancy, untreated osteomyelitis, or dry necrotic eschar**!"},
                {"id": "jr2-wicu-q04", "type": "mcq", "prompt": "What is the **FIRST-LINE antibiotic** for an initial episode of non-fulminant ***Clostridioides difficile* colitis** (*IDSA modern guideline*)?", "options": ["IV cefazolin", "Oral Vancomycin (125 mg QID) or Oral Fidaxomicin", "Oral clindamycin", "IV piperacillin-tazobactam"], "answerIndex": 1, "rationale": "**Stop offending antibiotic** → **oral vancomycin or fidaxomicin** (metronidazole is now fallback only!). Note: **IV vancomycin does NOT reach the colonic lumen**!"},
                {"id": "jr2-wicu-q05", "type": "mcq", "prompt": "When removing a **chest tube (ICD)**, during which **respiratory maneuver** should you pull the tube swiftly?", "options": ["Deep sharp inspiration", "Full expiration / gentle Valsalva (positive intrathoracic pressure!)", "During coughing fit only", "While connected to suction"], "answerIndex": 1, "rationale": "Pulling at **end-expiration / Valsalva** prevents negative pleural suction from **drawing room air back inside**! Immediately cover with **occlusive dressing**!"},
                {"id": "jr2-wicu-q06", "type": "mcq", "prompt": "Which **single most effective step** prevents **CLABSI** (Central Line-Associated Bloodstream Infection) during insertion?", "options": ["Daily routine line swaps over wire", "Full maximal sterile barrier + 2% chlorhexidine-70% alcohol skin prep + daily necessity check (remove ASAP!)", "Leaving femoral lines in for 3 weeks", "Prophylactic vancomycin drip"], "answerIndex": 1, "rationale": "IHI/CDC bundle: **hand hygiene, maximal barrier, CHG skin prep, optimal site (avoid femoral if possible), and daily review for early removal**!"},
                {"id": "jr2-wicu-s01", "type": "sequence", "prompt": "Order the **safe bedside removal steps** for an **Internal Jugular CVC**.", "orderedItems": [
                    "Place patient supine or slight Trendelenburg (head-down) — NEVER sitting upright",
                    "Clean site, cut sutures, turn patient head slightly away & disconnect infusions",
                    "Ask patient to exhale gently / hum (avoid inhaling!) while withdrawing catheter smoothly",
                    "Apply firm sterile pressure 5–10 min, inspect tip intact, seal with airtight dressing & keep flat 30 min"
                ]},
                {"id": "jr2-wicu-l01", "type": "loadout", "prompt": "Match the **local anesthetic** to its **approximate plain max dose**.", "slots": [
                    {"key": "lig", "label": "Lignocaine (plain)", "options": ["3–4.5 mg/kg", "7 mg/kg", "2–2.5 mg/kg"]},
                    {"key": "lige", "label": "Lignocaine (+ adrenaline)", "options": ["3–4.5 mg/kg", "7 mg/kg", "2–2.5 mg/kg"]},
                    {"key": "bup", "label": "Bupivacaine (plain)", "options": ["3–4.5 mg/kg", "7 mg/kg", "2–2.5 mg/kg"]},
                ], "answerMap": {"lig": "3–4.5 mg/kg", "lige": "7 mg/kg", "bup": "2–2.5 mg/kg"}, "rationale": "Always check patient weight + concentration (`1% = 10 mg/mL`) before infiltrating large wounds!"},
                {"id": "jr2-wicu-f01", "type": "flashcard", "front": "**Tracheostomy Decannulation Readiness** — 4 quick prerequisites?", "back": "1. Original **indication resolved** & patent upper airway (mirror/laryngoscopy).\n2. **Minimal secretions** + strong **effective cough** (rare suctioning).\n3. **Cuff deflated** + **tolerates downsizing & 24–48 h capping / speaking valve** without stridor/desat.\n4. Safe **SpO₂ on low/room air** + emergency kit at bedside!"},
                {"id": "jr2-wicu-v01", "type": "viva", "prompt": "Oral Viva: **LAST (Local Anesthetic Systemic Toxicity)**.", "stages": [{"q": "Early CNS warning symptoms?", "a": "**Circumoral numbness, metallic taste, tinnitus, slurred speech, agitation → seizures!** (Late = bradycardia, VF, cardiac arrest!)."}, {"q": "Exact **life-saving antidote**?", "a": "**20% Lipid Emulsion (Intralipid)** — `1.5 mL/kg` bolus over 1 min followed by `0.25 mL/kg/min` infusion!"}, {"q": "Which drug must you **reduce/avoid** in LAST cardiac arrest?", "a": "Avoid **lidocaine/propofol/vasopressin/large adrenaline (>1 mcg/kg) boluses**; use **benzodiazepine** for seizures!"}]},
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 2. GI, HERNIA & HPB GEMS
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-jr2-gi-hernia-hpbgems",
            "title": "GI, Hernia & HPB Gems — Ochsner-Sherren, Prolapse, Rare Hernias, GERD & BCLC",
            "subject": "General Surgery — GI & HPB",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 22,
            "cheatCard": [
                "**Ochsner-Sherren Regimen** (**appendiceal mass/phlegmon** — NO abscess/peritonitis!): **NPO/IV fluids, IV antibiotics, analgesia, mark mass edges daily, chart HR/Temp/WBC/size**. *Abort → OT if rising HR/fever/spreading tenderness/enlarging mass!*",
                "**Rectal Prolapse**: **Fit/young** → **Abdominal rectopexy** (*Wells / ventral mesh rectopexy*). **Frail elderly** → **Perineal** (*Altemeier proctosigmoidectomy* [full-thickness] or *Delorme mucosal sleeve*!).",
                "**Obturator Hernia** (*'Little old lady hernia'*): elderly thin cachectic woman, medial thigh/knee pain on **hip extension/abduction/IR** = **Howship-Romberg sign!** (Look for SBO without visible groin lump!)",
                "**BCLC / Milan Criteria (HCC)**: **1 lesion ≤5 cm** OR **up to 3 lesions each ≤3 cm**, NO vascular invasion/mets → **Liver Transplant eligible!** (*AFP >400 + arterial wash-in / portal venous washout on triphasic CT = diagnostic — no biopsy needed!*).",
            ],
            "abbreviations": ["HCC", "BCLC", "TACE", "RFA", "GERD", "RYGB", "SBO"],
            "briefing": [
                {
                    "id": "jr2-gi-b01",
                    "title": "Ochsner-Sherren, Rectal Prolapse, Rare Hernias, Pilonidal, GERD, BCLC & Bariatrics",
                    "body": "Every single one of these topics is a **classic Indian MS/DNB JR2 ward & viva favorite** — especially **Ochsner-Sherren**, **Howship-Romberg sign**, **Altemeier vs Delorme**, **Limberg vs Karydakis**, and **Milan criteria for HCC**!\n\n**Hiatus Hernia (Types I–IV):** **Type I (Sliding, ~95%)**: GE junction slides into thorax (GERD). **Type II (Paraesophageal)**: fundus rolls alongside fixed GEJ (volvulus/strangulation risk!). **Type III**: mixed sliding + paraesophageal. **Type IV**: other organs (colon/spleen) inside sac. **Surgical repair:** **Nissen (360° complete wrap)** for normal motility; **Toupet (270° posterior partial wrap)** for weak esophageal motility (less dysphagia/gas-bloat!).",
                    "table": {
                        "headers": ["Topic", "Classic Clue / Classification", "Key Surgical Rule"],
                        "rows": [
                            ["Appendiceal Mass (*Ochsner-Sherren*)", "Tender RIF mass **>48–72 h**, stable, no peritonitis", "Conservative IV abx + **mark mass daily**! **Drain abscess >3–4 cm**; *colonoscopy in >40 y* after recovery (rule out cecal Ca!)"],
                            ["Rectal Prolapse", "Concentric full-thickness mucosal rings (*vs radial hemorrhoids!*)", "**Fit:** abdominal **ventral mesh / Wells rectopexy** · **Frail:** perineal **Altemeier / Delorme**"],
                            ["Pilonidal Sinus Flaps", "Midline sacrococcygeal pits + tuft of hair", "Avoid tight midline primary closure! Use **off-midline flaps**: **Karydakis**, **Limberg rhomboid**, or **Bascom cleft lift**"],
                            ["Rare Hernias", "**Spigelian** (*semilunaris/arcuate line*) · **Obturator** (*Howship-Romberg!*) · **Lumbar** (*Petit inf. / Grynfeltt sup.*)", "CT confirms **Spigelian & Obturator** (often incarcerated SBO!)"],
                            ["BCLC / HCC", "Triphasic CT: **arterial hyper-enhancement + portal venous washout**", "**0/A (Milan: 1≤5 or 3≤3 cm):** Resection/RFA/Transplant · **B:** **TACE** · **C:** systemic (atezo-bev) · **D:** BSC"],
                            ["Bariatric Intro (Sleeve vs RYGB)", "BMI ≥40 (or ≥35 w/ comorbidity; **Indian cutoffs lower: ≥37.5 / ≥32.5!**)", "**Sleeve:** leak at angle of His, GERD worsens · **RYGB:** best for GERD/T2DM; **internal hernia, marginal ulcer, B1/B12/iron/Ca deficiency!**"],
                        ],
                    },
                    "media": [],
                    "seniorTrap": "In a **>40–50-year-old** who successfully recovers from **Ochsner-Sherren** conservative management of a RIF mass, **ALWAYS perform a follow-up colonoscopy** 6–8 weeks later — an **occult cecal carcinoma** can mimic an appendiceal phlegmon! *(Routine interval appendicectomy is controversial/selective — often reserved for recurrent symptoms or appendicolith.)*",
                    "sources": [
                        {"citation": "Bailey & Love 28e — Appendix, Anorectal, Hernia, Esophagus & Liver", "badge": "Textbook", "verified": True},
                        {"citation": "BCLC 2022 HCC Strategy / SAGES GERD & Bariatric Guidelines", "badge": "Guideline", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "jr2-gi-c01",
                    "title": "Failing Ochsner-Sherren Mass & Thin Elderly Woman's Knee Pain!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "34M | Day 3 Ochsner-Sherren for appendiceal phlegmon | **HR climbs 84 → 118 · Temp 38.9°C · Mass border expanding past skin marker!**",
                            "prompt": "You are tracking an **appendiceal mass** conservatively. On Day 3, **tachycardia worsens, fever spikes, and tenderness crosses your ink line**. Next move?",
                            "meters": {"stability": 65, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "**ABORT conservative trial!** Order urgent **CECT abdomen** to check for drainable abscess (→ **percutaneous drain**) vs perforation/peritonitis (→ **OT!**)",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 20, "trust": 25, "clockMin": 15},
                                    "feedback": "Textbook **Ochsner-Sherren failure criteria**: rising **HR**, persistent/spiking **fever**, **spreading peritonitis**, **enlarging mass**, or vomiting/obstruction → act immediately!"
                                },
                                {
                                    "label": "Ignore the ink line and continue oral antibiotics alone for 10 more days",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -35, "trust": -30, "clockMin": 120},
                                    "feedback": "Missed ruptured appendiceal abscess / generalized fecal peritonitis!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Next ER bay: **82F, BMI 16 kg/m²** | SBO, bilious vomiting | **NO visible groin lump** | Sharp pain inner thigh on hip extension/IR!",
                            "prompt": "Classic **Howship-Romberg sign** in a frail cachectic elderly woman with small bowel obstruction! Diagnosis & best confirming test?",
                            "choices": [
                                {
                                    "label": "**Strangulated Obturator Hernia** (*'little old lady hernia'*) → urgent **CT Abdomen/Pelvis** + emergent surgical repair!",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 20, "trust": 25, "clockMin": 15},
                                    "feedback": "Exact! Compression of the **obturator nerve** inside the obturator canal causes **medial thigh/knee pain (Howship-Romberg)** — CT makes the diagnosis early before gangrene!"
                                },
                                {
                                    "label": "Send her to Orthopedics for knee osteoarthritis physiotherapy",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -30, "trust": -30, "clockMin": 60},
                                    "feedback": "Classic fatal miss — occult strangulated **Richter-type obturator hernia** carries ~30–40% mortality if delayed!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Ochsner-Sherren & Obturator Hernia Nailed!",
                            "teachingPoint": "Abort **Ochsner-Sherren** if **HR ↑, fever ↑, mass enlarges, or peritonitis** spreads. Elderly thin woman + **SBO + inner-thigh pain** = **Obturator hernia (*Howship-Romberg*)**!"
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Missed Surgical Progression.",
                            "teachingPoint": "Always chart & obey Ochsner-Sherren failure signs; think obturator hernia in frail women with unexplained SBO!"
                        }
                    }
                }
            ],
            "drills": [
                {"id": "jr2-gi-q01", "type": "mcq", "prompt": "Which **single bedside clue** distinguishes **full-thickness rectal prolapse** from **prolapsing Grade IV hemorrhoids**?", "options": ["Bright red bleeding", "Concentric circular mucosal folds (vs radial cushions in hemorrhoids!)", "Pain on defecation", "Itching"], "answerIndex": 1, "rationale": "**Rectal prolapse** = **concentric rings** (full-thickness wall!). **Hemorrhoids** = **radial grooves/cushions** (usually 3, 7, 11 o'clock)!"},
                {"id": "jr2-gi-q02", "type": "mcq", "prompt": "Which **perineal operation** for **rectal prolapse** in a frail elderly patient performs a **full-thickness transanal proctosigmoidectomy** (vs *Delorme* mucosal stripping)?", "options": ["Wells rectopexy", "Altemeier procedure", "Lichtenstein repair", "Hartmann procedure"], "answerIndex": 1, "rationale": "**Altemeier** = perineal **full-thickness** rectosigmoidectomy + levatorplasty · **Delorme** = **mucosal sleeve** excision + muscular plication · **Wells / Ventral mesh** = **abdominal** (lowest recurrence in fit patients!)."},
                {"id": "jr2-gi-q03", "type": "mcq", "prompt": "What are the **Milan Criteria** for **liver transplantation** in **Hepatocellular Carcinoma (HCC)**?", "options": ["Any single tumor up to 15 cm", "1 lesion ≤5 cm OR up to 3 lesions each ≤3 cm, NO vascular invasion/extrahepatic spread", "Diffuse bilobar mets", "Only AFP >5,000"], "answerIndex": 1, "rationale": "**Milan (1×≤5 or 3×≤3 cm)** achieves excellent post-transplant survival (>70% 5-year)! **BCLC Stage B** (multinodular) gets **TACE**!"},
                {"id": "jr2-gi-q04", "type": "mcq", "prompt": "Which **rare abdominal wall hernia** occurs along the **linea semilunaris** (typically at/below the arcuate line of Douglas) and often hides beneath intact external oblique?", "options": ["Spigelian hernia", "Petit lumbar hernia", "Bochdalek hernia", "Littre hernia"], "answerIndex": 0, "rationale": "**Spigelian hernia** = lateral border of rectus (**semilunaris**), **high strangulation risk**, diagnose with **USG/CT**! (**Petit** = inferior lumbar triangle; **Grynfeltt** = superior lumbar triangle!)"},
                {"id": "jr2-gi-q05", "type": "mcq", "prompt": "Why do surgeons choose **off-midline flaps (Karydakis / Limberg rhomboid / Bascom cleft lift)** over simple **midline primary closure** for chronic **pilonidal sinus**?", "options": ["Lower hair-follicle recurrence by flattening the natal cleft & moving the scar OFF the deep midline!", "Cheaper sutures", "Avoids anesthesia", "Midline closure is always best"], "answerIndex": 0, "rationale": "Flattening the **deep intergluteal cleft** eliminates shear/suction/hair entry — dramatically **cutting recurrence** vs midline closure!"},
                {"id": "jr2-gi-q06", "type": "mcq", "prompt": "Which **bariatric procedure** is most likely to **worsen severe pre-existing GERD** vs improve it?", "options": ["Sleeve gastrectomy worsens GERD; RYGB improves GERD!", "RYGB always worsens GERD", "Both worsen GERD equally", "Neither affects reflux"], "answerIndex": 0, "rationale": "**Sleeve gastrectomy** creates a high-pressure tube (worsens **GERD/Barrett's**; watch **staple-line leak near angle of His!**). **RYGB** diverts acid & bile (**best for GERD + T2DM**; watch **internal hernia / marginal ulcer / Peterson's space!**)."},
                {"id": "jr2-gi-l01", "type": "loadout", "prompt": "Match each **rare/specialty GI term** to its **key anatomical landmark**.", "slots": [
                    {"key": "spig", "label": "Spigelian hernia", "options": ["Linea semilunaris / arcuate line", "Obturator canal (medial thigh pain)", "Angle of His (sleeve leak site)"]},
                    {"key": "obt", "label": "Obturator hernia", "options": ["Linea semilunaris / arcuate line", "Obturator canal (medial thigh pain)", "Angle of His (sleeve leak site)"]},
                    {"key": "slv", "label": "Sleeve gastrectomy leak", "options": ["Linea semilunaris / arcuate line", "Obturator canal (medial thigh pain)", "Angle of His (sleeve leak site)"]},
                ], "answerMap": {"spig": "Linea semilunaris / arcuate line", "obt": "Obturator canal (medial thigh pain)", "slv": "Angle of His (sleeve leak site)"}, "rationale": "Three rapid-fire JR2 abdominal viva facts!"},
                {"id": "jr2-gi-f01", "type": "flashcard", "front": "**Nissen (360°) vs Toupet (270°) Fundoplication** — when do you choose Toupet?", "back": "**Nissen (360° complete):** normal esophageal motility.\n**Toupet (270° posterior partial):** **weak/impaired esophageal motility** (reduces post-op **dysphagia & gas-bloat** while still controlling GERD!)."},
                {"id": "jr2-gi-v01", "type": "viva", "prompt": "Oral Viva: **Why do we follow up a 55M after Ochsner-Sherren recovery?**", "stages": [{"q": "Mandatory investigation **6–8 weeks after** recovery in >40–50 y?", "a": "**Colonoscopy** (or CT colonography) to exclude **underlying cecal/appendiceal neoplasm** mimicking phlegmon!"}, {"q": "What is the **difference between appendiceal phlegmon vs abscess**?", "a": "**Phlegmon** = solid inflamed mass of matted bowel/omentum (IV abx + observe). **Abscess** (>3–4 cm liquefied collection) = **IV abx + image-guided percutaneous drainage!**"}, {"q": "Which **triphasic CT signature** confirms **HCC** without biopsy?", "a": "**Arterial-phase hyperenhancement** + **portal venous / delayed washout** in a cirrhotic liver!"}]},
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 3. TRAUMA, VASCULAR & UROLITHIASIS GEMS
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-jr2-trauma-vasc-uro",
            "title": "Trauma, Vascular & Stone Gems — C-Spine, AAST, Wagner/WIfI, Buerger & PCNL",
            "subject": "General Surgery — Trauma, Vasc & Uro",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 22,
            "cheatCard": [
                "**NEXUS C-Spine Clearance** (ALL 5 must be ABSENT to skip C-spine XR/CT!): **N**euro deficit · **E**xtreme intoxication · **X**-tra distracting injury · **U**nusual alertness (GCS<15) · **S**pinal midline tenderness (*NSAID*). **Age ≥65** or dangerous mechanism → **CT!** (*Canadian rule!*)",
                "**Diabetic Foot — Wagner 0–5**: **0** intact high-risk · **1** superficial · **2** deep tendon/joint (no abscess/OM) · **3** **deep abscess/osteomyelitis** · **4** **localized forefoot/toe gangrene** · **5** **extensive whole-foot gangrene**! (*Modern **WIfI** = **W**ound, **I**schemia, **f**oot **I**nfection!*)",
                "**Buerger's Disease (TAO)**: **young male heavy smoker (<45–50 y)**, infrapopliteal distal vessels, **migratory thrombophlebitis**, **corkscrew collaterals**. **#1 treatment = COMPLETE TOBACCO CESSATION** *(not bypass!)*.",
                "**Renal/Ureteric Stones**: **<5 mm** = spontaneous passage (~80%) · **5–10 mm ureteric** = **MET (tamsulosin)** · **1–2 cm renal** = **ESWL / RIRS** · **>2 cm or staghorn** = **PCNL!** · **Infected obstructed stone (pyonephrosis) = EMERGENT DJ stent / PCN!**",
            ],
            "abbreviations": ["NEXUS", "AAST", "TAO", "ESWL", "URS", "RIRS", "PCNL", "MET", "PCN"],
            "briefing": [
                {
                    "id": "jr2-tvu-b01",
                    "title": "C-Spine Rules, AAST Liver/Kidney, Wagner/WIfI, Buerger/Raynaud & Stone Ladder",
                    "body": "Remember **Charcot foot (neuropathic)** in diabetics: swollen, hot, erythematous rocker-bottom foot **with intact bounding pulses** (*mimics cellulitis/osteomyelitis!* — **probe-to-bone test** + MRI/X-ray!).\n\n**Raynaud's Phenomenon (Primary vs Secondary):** Classic tricolor change **White (ischemia) → Blue (deoxygenation) → Red (hyperemia)**. **Primary** = young women, symmetric, normal nailfold capillaries, no ulcers (avoid cold + **CCB nifedipine**!). **Secondary** = older/asymmetric, **digital ulcers**, **scleroderma/CREST/SLE**!",
                    "table": {
                        "headers": ["Topic", "Key Grades / Criteria", "First / Definitive Action"],
                        "rows": [
                            ["AAST **Liver** Trauma (2018)", "I <10%/<1 cm · II 10–50%/1–3 cm · III >50%/>3 cm · IV 25–75% lobe · V >75% lobe / juxtahepatic IVC", "Stable → **NOM** ± angioembolization · Unstable → **perihepatic packing** + **Pringle maneuver!**"],
                            ["AAST **Kidney** Trauma (2018)", "I contusion/hematoma · II <1 cm no collecting · III >1 cm no urine leak · IV **collecting system/vascular injury** · V **shattered/avulsed**", "Even Gr I–IV mostly **NOM** if stable! *Gross hematuria + shock/expanding hematoma = OT!*"],
                            ["Diabetic Foot (*Wagner / WIfI*)", "**W3** = abscess/OM · **W4** = forefoot gangrene · **W5** = whole foot; **WIfI** predicts **1-yr amputation risk**", "**Offloading (TCC)** + **sharp debridement** + **check vascularity (ABPI/TBI!)** + targeted abx"],
                            ["Buerger's (TAO)", "**Shionoya 5 criteria:** <50 y, **smoking**, infrapopliteal, upper-limb/phlebitis, **NO atherosclerosis risk**", "**ABSOLUTE smoking/tobacco cessation** (only proven limb-saving Rx!)"],
                            ["Urolithiasis Ladder", "Ureteric ≤5–10 mm · Renal 1–2 cm · **>2 cm / staghorn** · **Lower pole >1 cm**", "Ureter: **MET/URS** · Renal ≤2 cm: **ESWL/RIRS** · **>2 cm/staghorn: PCNL** · **Pyonephrosis: STAT DJ stent/PCN!**"],
                        ],
                    },
                    "media": [],
                    "seniorTrap": "**Pringle Maneuver** (clamping the **hepatoduodenal ligament** — portal vein, hepatic artery, CBD inside *foramen of Winslow*!): **if liver bleeding STOPS**, source is **portal vein / hepatic artery**. **If bleeding CONTINUES**, suspect **hepatic veins / retrohepatic IVC** injury!",
                    "sources": [
                        {"citation": "NEXUS / Canadian C-Spine Rules & AAST 2018 Solid Organ Scales", "badge": "Guideline", "verified": True},
                        {"citation": "EAU Urolithiasis Guideline & IWGDF/WIfI Diabetic Foot Guideline", "badge": "Guideline", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "jr2-tvu-c01",
                    "title": "Obstructed Infected Stone (Pyonephrosis) + C-Spine Trauma Clearance",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 128 | BP 82/52 | Temp 39.4°C | Flank agony | CT: 9 mm mid-ureteric stone + moderate-severe hydronephrosis | WBC 24,000",
                            "prompt": "A 45F has **septic shock from an obstructing ureteric stone** (*pus under pressure = obstructive pyonephrosis!*). After LR + IV broad-spectrum antibiotics, what is the **ONLY safe urgent intervention**?",
                            "meters": {"stability": 50, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "**EMERGENT urinary decompression** via **retrograde DJ stent OR Percutaneous Nephrostomy (PCN)** — **defer definitive stone fragmentation (URS/PCNL/ESWL)** until sepsis clears!",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 25, "trust": 25, "clockMin": 15},
                                    "feedback": "Life-saving! Trying to blast/extract a stone in active septic pyonephrosis causes **lethal bacteremia & septic shock** — **drain first, treat stone later!**"
                                },
                                {
                                    "label": "Send her straight for urgent outpatient ESWL shockwave lithotripsy tonight",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -40, "trust": -30, "clockMin": 45},
                                    "feedback": "Contraindicated! ESWL/URS in an infected obstructed kidney unleashes overwhelming urosepsis!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Next trauma bay: 70M minor rear-end collision | Alert (GCS 15), no neck pain, normal neuro exam, sober",
                            "prompt": "Under the **Canadian C-Spine Rule**, this **70-year-old** feels totally fine with zero neck tenderness. Can you clear his C-spine **clinically without imaging**?",
                            "choices": [
                                {
                                    "label": "**NO — Age ≥65 years is a HIGH-RISK factor!** Maintain collar & obtain **CT cervical spine**!",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 15, "trust": 20, "clockMin": 10},
                                    "feedback": "Exact! Under the **Canadian C-Spine Rule**, **age ≥65**, **dangerous mechanism**, or **paresthesias in extremities** mandate imaging even if the patient has no midline neck pain!"
                                },
                                {
                                    "label": "Yes — remove collar immediately and ask him to shake his head hard side-to-side",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -25, "trust": -25, "clockMin": 5},
                                    "feedback": "Never clear an **≥65 yr** trauma C-spine without imaging per Canadian C-Spine Rule — osteoporotic **odontoid (C2) fractures** can be painless!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Pyonephrosis & C-Spine Rules Nailed!",
                            "teachingPoint": "Infected obstructed stone = **STAT DJ stent or PCN** (never ESWL/URS acutely!). **Canadian C-Spine Rule**: **Age ≥65** = **image!**"
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Critical Urology / Trauma Error.",
                            "teachingPoint": "Decompress pyonephrosis immediately before treating stones; never skip imaging in ≥65 yr trauma C-spine!"
                        }
                    }
                }
            ],
            "drills": [
                {"id": "jr2-tvu-q01", "type": "mcq", "prompt": "Which **gold-standard minimally invasive procedure** is first-line for a **2.8 cm renal pelvic / staghorn calculus**?", "options": ["ESWL", "PCNL (Percutaneous Nephrolithotomy)", "Oral tamsulosin alone", "Watchful waiting"], "answerIndex": 1, "rationale": "**>2 cm or staghorn stone** → **PCNL** (highest single-session stone-free rate!). **1–2 cm non-lower-pole** → ESWL or RIRS."},
                {"id": "jr2-tvu-q02", "type": "mcq", "prompt": "Under **Wagner diabetic foot classification**, a **deep plantar ulcer with underlying abscess / osteomyelitis** (no forefoot gangrene yet) is **Grade**:", "options": ["Grade 1", "Grade 2", "Grade 3", "Grade 4"], "answerIndex": 2, "rationale": "**0** intact · **1** superficial · **2** deep tendon/joint · **3** **abscess/OM** · **4** localized gangrene · **5** entire foot gangrene!"},
                {"id": "jr2-tvu-q03", "type": "mcq", "prompt": "Which **single intervention** is the ONLY proven treatment that halts amputation progression in **Buerger's disease (TAO)**?", "options": ["Complete permanent **tobacco/smoking cessation**", "Routine statin + insulin", "High-dose steroids", "Routine femoropopliteal bypass"], "answerIndex": 0, "rationale": "Distal infrapopliteal corkscrew vessels rarely permit bypass — **100% tobacco cessation** drops amputation rate dramatically!"},
                {"id": "jr2-tvu-q04", "type": "mcq", "prompt": "During trauma laparotomy for massive liver hemorrhage, you apply the **Pringle maneuver** — **bleeding DOES NOT slow down at all**. Most likely source?", "options": ["Left gastric artery", "Retrohepatic IVC or hepatic veins!", "Splenic artery", "Cystic artery"], "answerIndex": 1, "rationale": "**Pringle** occludes portal vein + hepatic artery inflow. Persistent torrential bleeding = **retrohepatic IVC or hepatic veins** → pack & call HPB/trauma senior!"},
                {"id": "jr2-tvu-q05", "type": "mcq", "prompt": "All **5 NEXUS criteria** must be absent to clear a C-spine clinically **WITHOUT** imaging. Which one is **NOT** part of NEXUS?", "options": ["No focal neurologic deficit", "No intoxication", "Age <65 years (that's Canadian C-Spine Rule!)", "No midline cervical tenderness / no distracting injury / normal alertness"], "answerIndex": 2, "rationale": "**NEXUS**: **N**euro deficit, **E**xtreme intoxication, **X**-tra distracting injury, **U**nusual alertness, **S**pinal midline tenderness. **Age ≥65** is in the **Canadian C-Spine Rule**!"},
                {"id": "jr2-tvu-q06", "type": "mcq", "prompt": "What is the classic **tricolor sequence** of **Raynaud's phenomenon** triggered by cold?", "options": ["Red → White → Blue", "White (pallor/spasm) → Blue (cyanosis) → Red (hyperemia!)", "Yellow → Green → Red", "Blue → Black → White"], "answerIndex": 1, "rationale": "**W-B-R** (*Patriotic sign!*): vasospasm (**White**) → deoxygenation (**Blue**) → reperfusion (**Red**)! Primary = young female, benign; Secondary = **scleroderma/ulcers**!"},
                {"id": "jr2-tvu-l01", "type": "loadout", "prompt": "Match each **stone scenario** to its **#1 management**.", "slots": [
                    {"key": "s1", "label": "6 mm distal ureteric (no fever)", "options": ["MET (tamsulosin + hydration)", "PCNL", "Emergent DJ stent / PCN"]},
                    {"key": "s2", "label": "2.6 cm staghorn renal stone", "options": ["MET (tamsulosin + hydration)", "PCNL", "Emergent DJ stent / PCN"]},
                    {"key": "s3", "label": "Septic shock + obstructing stone", "options": ["MET (tamsulosin + hydration)", "PCNL", "Emergent DJ stent / PCN"]},
                ], "answerMap": {"s1": "MET (tamsulosin + hydration)", "s2": "PCNL", "s3": "Emergent DJ stent / PCN"}, "rationale": "Exact **EAU Urolithiasis** stone-size + infection triage!"},
                {"id": "jr2-tvu-f01", "type": "flashcard", "front": "What do the 3 letters of **WIfI** stand for in Diabetic Foot / CLTI staging?", "back": "**W**ound (ulcer depth/extent) · **I**schemia (ABPI / toe pressure / TcPO₂) · **f**oot **I**nfection (IDSA grade) → stratifies **1-year amputation risk & revascularization benefit**!"},
                {"id": "jr2-tvu-v01", "type": "viva", "prompt": "Oral Viva: **Charcot Foot vs Acute Cellulitis**.", "stages": [{"q": "Why does Charcot foot fool JR1s?", "a": "Presents **hot, red, swollen** — identical to acute infection! Check **bounding pulses, severe neuropathy, absent open ulcer**, and bilateral temp difference!"}, {"q": "Classic **probe-to-bone** sign in diabetic ulcer?", "a": "If a sterile blunt metal probe **touches gritty hard bone** inside an ulcer → high PPV for **osteomyelitis**!"}, {"q": "Single most vital vascular check before debriding/amputating a toe?", "a": "**Pedal pulses + ABPI / TBI** (never amputate an ischemic digit without assessing perfusion first — wound won't heal!)."}]},
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 4. WARD PAPERWORK & DNB LONG/SHORT CASE TEMPLATES
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-jr2-paperwork-exam",
            "title": "Ward Paperwork, Operative Notes & DNB Long/Short Case Templates",
            "subject": "JR1/JR2 Documentation & Exam",
            "wing": "Viva & OSCE",
            "priority": "P4",
            "origin": "new",
            "estMinutes": 16,
            "cheatCard": [
                "**Operative Note (Medico-Legal Golden 12)**: Patient ID, Date/Time, Pre- & Post-op Diagnosis, Procedure, Surgeons/Anesthetist, Anesthesia, **Findings**, **Incision & Steps**, **Implants/Mesh/Drains**, **EBL**, **Specimens sent (NBF!)**, **Post-op plan/VTE/abx**!",
                "**Discharge Summary Must-Haves**: Diagnosis, Brief Course & **exact procedure/findings**, **key discharge meds (duration/dose)**, **pending histopathology follow-up**, **suture/drain/stent removal date**, and **RED-FLAG return warnings**!",
                "**DNB Long Case (30 min) Flow**: ID → Chief Complaints (chronological) → **HOPI** (SOCRATES + systemic + red flags) → Past/Drug/Family/Personal → **General Exam** → **Local Exam** (Inspection → Palpation → Percussion → Auscultation + **nodes!**) → **Provisional Diagnosis + Differentials + Investigations + Treatment**!",
                "**NEWS2**: **Single parameter score = 3** OR **aggregate ≥5–6** = **urgent clinician bedside review!** **Aggregate ≥7** = **emergency critical-care / rapid-response escalation!**",
            ],
            "abbreviations": ["NEWS2", "ISBAR", "MCCD", "MLC", "NBF", "EBL", "VTE", "HOPI"],
            "briefing": [
                {
                    "id": "jr2-doc-b01",
                    "title": "Operative Note, Discharge Summary, Referral, Death Note & Long/Short Case Format",
                    "body": "Good documentation protects **both the patient and your license** (*remember in India: 'if it isn't written, it didn't happen'*). Master these **4 daily paperwork templates** plus the exact **DNB/MS General Surgery practical exam structure**.",
                    "table": {
                        "headers": ["Document / Exam", "Critical Required Elements", "Classic JR1 Mistake"],
                        "rows": [
                            ["Operative Note", "Pre/post-op dx, team, anesthesia, incision, **findings, key steps (CVS!), implants/stents, EBL, counts**, specimens, post-op orders", "Leaving out **sponge/instrument count**, **CVS confirmation**, or **CBD stent removal reminder**!"],
                            ["Discharge Summary", "Diagnosis, **exact procedure + POD**, meds w/ dose/duration, **pending biopsy/HPE tracker**, **suture/drain/stent date**, **red flags**", "Missing **anticoagulant/warfarin/insulin reconciliation**, or **no forgotten-stent follow-up**!"],
                            ["Referral Letter", "**ISBAR** format + **reason for transfer**, **current vitals**, labs/imaging **attached**, meds/fluids already given, **time contacted**", "Sending unstable patient without **prior acceptance call & handover vitals**!"],
                            ["Death Note + MCCD", "Exact **time/date death declared** (2-person check if needed), exam (*no pulse/respiration/pupils fixed*), CPR timeline, family notified, **MLC?**, **Form 4** (*no 'cardiopulmonary arrest'!)*", "Writing **'cardiopulmonary arrest'** or forgetting **MLC/police intimation** in trauma/burns/poisoning!"],
                            ["DNB Short Case (10 min)", "Focused **Inspection → Palpation → Special tests → Lymph nodes → Diagnosis** (thyroid, breast, hernia, lump, ulcer, varicose veins)", "Forgetting **regional lymph nodes**, **opposite side**, or **distal neurovascular exam**!"],
                        ],
                    },
                    "media": [],
                    "seniorTrap": "Always state **'I would like to complete my examination by checking…'** at the end of a DNB short case (e.g., *PR exam for abdominal/rectal case, contralateral breast & supraclavicular nodes, Trendelenburg/ABPI, cranial nerves VII/XII for neck*) — examiners reward completeness!",
                    "sources": [
                        {"citation": "Royal College of Surgeons Good Surgical Practice — Record Keeping", "badge": "Guideline", "verified": True},
                        {"citation": "RCP NEWS2 National Early Warning Score 2 / NBEMS Practical Format", "badge": "Guideline", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "jr2-doc-c01",
                    "title": "Documentation Audit — Forgotten Stent & Post-Trauma Death Note!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "Post-op discharge: 54M recovering from ERCP + plastic CBD stent | Discharge summary ready for your signature",
                            "prompt": "You are signing the discharge summary for a patient who had a **temporary plastic CBD stent** placed 4 days ago. Which **single critical line** prevents a disastrous medico-legal 'forgotten stent' lawsuit 2 years later?",
                            "meters": {"stability": 95, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "Explicit bold box: **'CBD STENT IN SITU — MUST return in 6–8 weeks for ERCP stent removal/exchange!'** + scheduled date + pending HPE check",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 5, "trust": 25, "clockMin": 5},
                                    "feedback": "Exact! **Forgotten DJ/CBD stents** calcify into huge obstructing stones causing severe cholangitis/renal failure — bold written removal dates save patients AND protect surgeons!"
                                },
                                {
                                    "label": "Write 'follow up SOS' with no mention of the stent inside",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -5, "trust": -30, "clockMin": 5},
                                    "feedback": "Classic preventable safety failure & malpractice claim!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Same night: 29M RTA polytrauma dies in ICU after 35 min CPR | Family crying outside",
                            "prompt": "Which **two medico-legal actions** are **MANDATORY** in this RTA trauma death note?",
                            "choices": [
                                {
                                    "label": "Document **exam confirming death + CPR timeline + family notification**, **inform police / MLC**, fill **MCCD Form 4** with exact trauma cause (*NOT 'cardiopulmonary arrest'*), and route body for **post-mortem**!",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 5, "trust": 25, "clockMin": 10},
                                    "feedback": "Complete Indian medico-legal compliance! Never hand over an RTA/unnatural death body directly without police/MLC clearance."
                                },
                                {
                                    "label": "Write 'Natural death — cardiopulmonary arrest' and release body immediately with no police intimation",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": 0, "trust": -40, "clockMin": 10},
                                    "feedback": "Serious legal violation — RTA deaths are **MLC** requiring **police intimation & post-mortem**!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Medico-Legal Documentation Bulletproof!",
                            "teachingPoint": "Always bold **stent/implant removal dates & pending HPE** on discharge summaries. For **MLC/trauma deaths**: **death exam + police intimation + MCCD causal chain + post-mortem**."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Medico-Legal Documentation Gap.",
                            "teachingPoint": "Never omit indwelling stent removal dates or police intimation in unnatural/RTA deaths!"
                        }
                    }
                }
            ],
            "drills": [
                {"id": "jr2-doc-q01", "type": "mcq", "prompt": "Which **NEWS2 total score** (or **single parameter score**) triggers **urgent immediate clinician review** at the bedside?", "options": ["Score 0", "Score 1–2", "Aggregate ≥5–6 (OR single parameter = 3!)", "Only score = 20"], "answerIndex": 2, "rationale": "**NEWS2 5–6 (or single Red score of 3)** = urgent review · **NEWS2 ≥7** = **emergency critical-care / rapid-response team**!"},
                {"id": "jr2-doc-q02", "type": "mcq", "prompt": "In a **DNB Surgery short case** (*thyroid swelling / breast lump / ulcer*), which final step do juniors **most often forget** before summarizing?", "options": ["Shaking hands", "Examining regional **lymph nodes** (+ **opposite side** / **distal neurovascular** status!)", "Asking patient's phone number", "Giving antibiotics"], "answerIndex": 1, "rationale": "Always finish every lump/ulcer/thyroid/breast/varicose short case with **regional lymph nodes, contralateral side, & systemic/distal check**!"},
                {"id": "jr2-doc-q03", "type": "mcq", "prompt": "Which item in a **laparoscopic cholecystectomy operative note** is **CRITICAL** for preventing/defending bile duct injury claims?", "options": ["Brand of surgical gloves", "Explicit statement (ideally photo/video) that **Strasberg's Critical View of Safety (CVS)** was achieved before clipping!", "Room temperature", "Color of scrub suit"], "answerIndex": 1, "rationale": "Documenting **all 3 CVS criteria** (and exact count/type of clips, specimen, drain, sponge count, EBL) is gold-standard operative safety!"},
                {"id": "jr2-doc-q04", "type": "mcq", "prompt": "In **SOCRATES** pain history for a **DNB long case**, what do **'R' and 'T'** stand for?", "options": ["Reflex & Temperature", "Radiation & Time course", "Rebound & Tenderness", "Respiratory & Tone"], "answerIndex": 1, "rationale": "**S**ite, **O**nset, **C**haracter, **R**adiation, **A**ssociations, **T**ime course, **E**xacerbating/relieving, **S**everity!"},
                {"id": "jr2-doc-s01", "type": "sequence", "prompt": "Order the **core sections** of a **DNB Surgery Long Case Presentation**.", "orderedItems": [
                    "Patient Demographics & Chronological Chief Complaints",
                    "History of Presenting Illness (HOPI — SOCRATES, red flags, systemic review)",
                    "Past / Drug / Allergy / Family / Personal History",
                    "General Physical Exam + Focused Local Exam (incl. lymph nodes)",
                    "Provisional Diagnosis, Differentials, Investigations & Management Plan"
                ]},
                {"id": "jr2-doc-l01", "type": "loadout", "prompt": "Match each **hospital form/note** to its **critical medico-legal detail**.", "slots": [
                    {"key": "op", "label": "Operative Note", "options": ["Sponge/instrument count + CVS + EBL", "Pending biopsy + stent removal date", "No 'cardiopulmonary arrest'"]},
                    {"key": "dc", "label": "Discharge Summary", "options": ["Sponge/instrument count + CVS + EBL", "Pending biopsy + stent removal date", "No 'cardiopulmonary arrest'"]},
                    {"key": "mccd", "label": "MCCD Form 4", "options": ["Sponge/instrument count + CVS + EBL", "Pending biopsy + stent removal date", "No 'cardiopulmonary arrest'"]},
                ], "answerMap": {"op": "Sponge/instrument count + CVS + EBL", "dc": "Pending biopsy + stent removal date", "mccd": "No 'cardiopulmonary arrest'"}, "rationale": "Master these 3 notes on Day 1 and seniors will trust you immediately!"},
                {"id": "jr2-doc-f01", "type": "flashcard", "front": "What **5 red-flag return symptoms** should appear on almost every **GI surgical discharge summary**?", "back": "1. **Fever / chills / rigors**\n2. **Worsening abdominal pain or distension**\n3. **Persistent vomiting / inability to tolerate fluids**\n4. **Spreading wound redness, foul pus, or 'salmon-pink' soaking**\n5. **Calf swelling/pain or sudden shortness of breath (DVT/PE!)**"},
                {"id": "jr2-doc-v01", "type": "viva", "prompt": "Oral Viva: **Safe Inter-Hospital Trauma Transfer (Referral Note)**.", "stages": [{"q": "Can you transfer an unstable bleeding patient **before** speaking to the receiving doctor?", "a": "**NO!** Direct **doctor-to-doctor ISBAR handover**, confirm receiving bed/OT readiness, stabilize ABCDE first!"}, {"q": "What MUST accompany the patient physically?", "a": "Printed referral summary, **latest vitals flowsheet**, **copies/CD of CT/CXR/labs**, **blood cross-match/records**, trained escort & O₂/airway/fluid gear!"}, {"q": "When is **'scoop-and-run'** to a higher center justified?", "a": "Only when **definitive hemorrhage control (OT/neurosurgery/interventional)** is unavailable locally — **never delay transfer for unnecessary CTs!**"}]},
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
