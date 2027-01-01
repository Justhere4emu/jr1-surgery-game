#!/usr/bin/env python3
"""Add 10 rich branching clinical cases to existing New modules that currently have 0 cases."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "public" / "data" / "new"

CASES_BY_PACK_MOD: dict[str, dict[str, dict]] = {
    "pack_new_core_surgery.json": {
        "mod-new-thyroid": {
            "id": "new-thyroid-c01",
            "title": "Post-Thyroidectomy Tense Neck Hematoma at 1 AM",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "HR 124 | BP 148/92 | RR 28 | SpO2 90% on 4 L O2 | 4 h post total thyroidectomy",
                    "prompt": "A 42F develops rapid **neck swelling, tight dressing, stridor, and agitation** 4 hours after total thyroidectomy. What is your **FIRST bedside action**?",
                    "meters": {"stability": 55, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "SCOOP/open the bedside wound immediately (cut skin clips/sutures AND strap muscle sutures) to evacuate clot, give 100% O2, call senior + OT",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 25, "trust": 25, "clockMin": 2},
                            "feedback": "Life-saving! **SCOOP** (Swelling, Clear wound, Open skin & **deep strap muscles**, O2, Prepare OT) relieves tracheal compression immediately — never wait for OT transfer if stridor is present!"
                        },
                        {
                            "label": "Give IV hydrocortisone + nebulized adrenaline and send for urgent USG neck first",
                            "nextNode": "n_bad",
                            "fatal": True,
                            "delta": {"stability": -35, "trust": -30, "clockMin": 20},
                            "feedback": "Fatal delay! Post-thyroidectomy arterial hematoma compresses the trachea/laryngeal veins rapidly; imaging or steroids waste the rescue window."
                        }
                    ]
                },
                "n2": {
                    "vitals": "HR 98 | BP 126/78 | SpO2 97% | Stridor relieved; dark clot evacuated at bedside",
                    "prompt": "Her airway opens immediately after releasing both skin and **deep strap sutures**. On POD 2 later, she develops **perioral tingling and Carpopedal spasm** (Trousseau+). Corrected Ca²⁺ = **6.8 mg/dL**. Next urgent treatment?",
                    "choices": [
                        {
                            "label": "Slow IV 10% Calcium Gluconate (10 mL over 10 min on cardiac monitor) + check Mg²⁺ + start oral Ca/calcitriol",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 15, "clockMin": 10},
                            "feedback": "Correct! Symptomatic post-thyroidectomy hypocalcemia requires **IV calcium gluconate** (less thrombophlebitic than CaCl₂ via peripheral line) plus **Mg²⁺ check** (hypomagnesemia blocks PTH & Ca correction)."
                        },
                        {
                            "label": "Give rapid undiluted IV Calcium Chloride push via peripheral cannula and ignore Mg²⁺",
                            "nextNode": "n_bad",
                            "delta": {"stability": -20, "trust": -20, "clockMin": 10},
                            "feedback": "High risk of arrhythmia and severe extravasation necrosis! Always use slow monitored **10% calcium gluconate** peripherally."
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Airway & Hypocalcemia Saved!",
                    "teachingPoint": "Post-thyroidectomy stridor = **open skin AND strap muscles at bedside (SCOOP)** before moving to OT. Symptomatic hypocalcemia = **slow IV 10% calcium gluconate on monitor + check Mg²⁺**."
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "Critical Post-Thyroidectomy Error.",
                    "teachingPoint": "Never delay bedside clot evacuation for imaging in stridor; never push rapid undiluted CaCl₂ peripherally."
                }
            }
        },
        "mod-new-hernias": {
            "id": "new-hernia-c01",
            "title": "Strangulated Inguinal Hernia — Never Force Taxis!",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "HR 118 | BP 96/62 | Temp 38.4°C | Lactate 4.6 mmol/L | Bilious vomiting × 12 h",
                    "prompt": "A 56M arrives with a **tense, exquisitely tender, erythematous, irreducible right inguinoscrotal swelling** and guarding. The nurse asks if you want to sedate him and try firm manual reduction (**taxis**). What do you do?",
                    "meters": {"stability": 60, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "CONTRAINDICATE taxis! Resuscitate (LR, NG tube, Foley, IV broad-spectrum antibiotics) and book EMERGENT exploration",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 20, "clockMin": 15},
                            "feedback": "Textbook! **Overlying erythema, fever, peritonitis, or high lactate = strangulation** — taxis risks reducing gangrenous bowel into the abdomen ('reduction en masse' / perforation)."
                        },
                        {
                            "label": "Give IV diazepam and attempt firm sustained manual taxis",
                            "nextNode": "n_bad",
                            "fatal": True,
                            "delta": {"stability": -35, "trust": -30, "clockMin": 30},
                            "feedback": "Dangerous! Forcing taxis on a strangulated hernia pushes ischemic/perforated bowel back into the peritoneal cavity causing fatal fecal peritonitis."
                        }
                    ]
                },
                "n2": {
                    "vitals": "Intra-op: 12 cm dusky gangrenous ileum resected; gross contamination in hernia sac",
                    "prompt": "You resect non-viable ileum with **gross enteric contamination**. Which hernia repair should you perform NOW?",
                    "choices": [
                        {
                            "label": "Primary tissue repair (e.g., Modified Bassini / Shouldice / Desarda) — avoid permanent synthetic polypropylene mesh",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 20, "clockMin": 20},
                            "feedback": "Correct! In **frankly contaminated/perforated fields (CDC Class III/IV)**, perform a **native tissue repair** to prevent devastating chronic prosthetic mesh infection."
                        },
                        {
                            "label": "Place a large heavyweight polypropylene mesh directly over the contaminated field",
                            "nextNode": "n_bad",
                            "delta": {"stability": -20, "trust": -25, "clockMin": 15},
                            "feedback": "High risk of deep mesh sepsis, enterocutaneous fistula, and re-operation for mesh explantation!"
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Strangulated Hernia Managed Safely!",
                    "teachingPoint": "**Never attempt taxis** with signs of strangulation (erythema, fever, guarding, high lactate). Avoid permanent synthetic mesh in **grossly contaminated/perforated** fields — choose **tissue repair** (Bassini/Shouldice)."
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "Unsafe Hernia Decision.",
                    "teachingPoint": "Forced taxis risks reduction of gangrenous bowel; synthetic mesh in frank contamination causes refractory mesh infection."
                }
            }
        },
        "mod-new-upper-gi": {
            "id": "new-ugi-c01",
            "title": "Perforated Peptic Ulcer — Boey Score & Graham Patch",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "HR 122 | BP 88/54 | RR 26 | Rigid board-like abdomen | Onset 28 h ago | Upright CXR: free air under diaphragm",
                    "prompt": "A 49M chronic NSAID user presents with **sudden epigastric pain 28 h ago**, **BP 88/54**, and free subdiaphragmatic air. What is his **Boey score** (shock + delay >24 h + severe comorbidity)?",
                    "meters": {"stability": 55, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "Boey ≥2 (shock + >24 h delay) — high mortality; resuscitate STAT, IV PPI + broad-spectrum antibiotics, NG, Foley, emergent repair",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 20, "clockMin": 10},
                            "feedback": "Exact! Boey gives 1 point each for **shock (SBP <100)**, **delay >24 h**, and **major medical comorbidity** — score 2–3 predicts very high operative mortality and mandates rapid resuscitation + simple repair."
                        },
                        {
                            "label": "Boey 0 — try non-operative conservative management with oral PPI for 48 hours",
                            "nextNode": "n_bad",
                            "fatal": True,
                            "delta": {"stability": -35, "trust": -30, "clockMin": 60},
                            "feedback": "Never manage generalized peritonitis with hemodynamic instability non-operatively! Delayed laparotomy sharply raises mortality."
                        }
                    ]
                },
                "n2": {
                    "vitals": "Intra-op: 1.2 cm anterior duodenal perforation, friable edematous edges, purulent peritonitis",
                    "prompt": "In OT you find a 1.2 cm **anterior duodenal ulcer perforation** with dirty peritonitis in a shocked patient. Best operative choice?",
                    "choices": [
                        {
                            "label": "Modified Graham omental patch repair + thorough peritoneal lavage (no routine vagotomy/resection) + H. pylori eradication post-op",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 20, "trust": 20, "clockMin": 15},
                            "feedback": "Textbook! Unstable/delayed duodenal perforations get a **fast, safe Graham omental patch** + warm saline lavage + **post-op PPI & *H. pylori* eradication**. *(Biopsy gastric ulcer perforations to exclude malignancy!)*"
                        },
                        {
                            "label": "Perform a 3-hour formal distal gastrectomy + truncal vagotomy despite septic shock",
                            "nextNode": "n_bad",
                            "delta": {"stability": -25, "trust": -25, "clockMin": 60},
                            "feedback": "Prolonged definitive acid-reducing surgery in a shocked Boey ≥2 patient dramatically increases intra-op mortality."
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Perforated Duodenal Ulcer Saved!",
                    "teachingPoint": "**Boey score** (shock, >24 h delay, severe comorbidity) stratifies PPU risk. Unstable duodenal perforations get **Graham omental patch** + lavage + post-op *H. pylori* eradication. **Always biopsy gastric ulcers** to rule out cancer!"
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "Critical PPU Management Error.",
                    "teachingPoint": "Generalized peritonitis with shock needs prompt resuscitation and a quick Graham patch — never prolonged resection or oral conservative care."
                }
            }
        },
        "mod-new-colorectal": {
            "id": "new-crc-c01",
            "title": "Obstructing Left-Sided Colon Cancer — Safe OT Choice",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "HR 114 | BP 94/60 | Temp 38.2°C | Massive distension | CECT: apple-core sigmoid mass + cecal diameter 12.5 cm",
                    "prompt": "A 66M presents with **complete obstipation × 4 days**, septic tachycardia, and a **competent ileocecal valve** causing a **12.5 cm dilated cecum** (impending cecal perforation — Laplace's law!). Best initial step?",
                    "meters": {"stability": 60, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "Resuscitate (IV LR, NG, Foley, IV antibiotics), mark stoma site, and prepare for EMERGENT laparotomy",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 20, "clockMin": 15},
                            "feedback": "Spot on! Cecum >10–12 cm with a competent IC valve carries high **imminent perforation risk** (largest diameter = highest wall tension by Laplace's law)."
                        },
                        {
                            "label": "Give oral polyethylene glycol bowel prep overnight to clear the colon before tomorrow's scope",
                            "nextNode": "n_bad",
                            "fatal": True,
                            "delta": {"stability": -35, "trust": -30, "clockMin": 90},
                            "feedback": "NEVER give oral laxatives or bowel prep in complete mechanical large bowel obstruction — triggers acute cecal blowout!"
                        }
                    ]
                },
                "n2": {
                    "vitals": "Intra-op: Perforated sigmoid tumor with feculent peritonitis, on low-dose norepinephrine",
                    "prompt": "You resect the obstructing perforated sigmoid segment. Patient is **vasopressor-dependent with feculent peritonitis**. Safest reconstruction?",
                    "choices": [
                        {
                            "label": "Hartmann procedure (end colostomy + stapled/closed rectal stump) — avoid high-risk primary anastomosis",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 20, "trust": 20, "clockMin": 20},
                            "feedback": "Classic damage-control safety! Unstable/perforated/vasopressor-dependent patients get a **Hartmann procedure**; avoid primary anastomosis when leak risk is prohibitive."
                        },
                        {
                            "label": "Single-stage primary colorectal anastomosis without diversion",
                            "nextNode": "n_bad",
                            "delta": {"stability": -30, "trust": -25, "clockMin": 25},
                            "feedback": "Unacceptable anastomotic leak rate in septic shock + unprepared edematous bowel + vasopressors!"
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Left-Sided Obstruction Handled Safely!",
                    "teachingPoint": "Closed-loop LBO with **cecum >10–12 cm** = emergent surgery (Laplace's law). Never give oral bowel prep. In shock/feculent peritonitis, choose **Hartmann procedure**."
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "High-Risk Colorectal Error.",
                    "teachingPoint": "Oral bowel prep in complete LBO causes cecal perforation; primary anastomosis in shock leads to catastrophic leak."
                }
            }
        },
        "mod-new-hpb-vascular": {
            "id": "new-hpb-c01",
            "title": "Acute Cholangitis — TG18 Severe Decompression",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "HR 126 | BP 84/50 | Temp 39.2°C | SpO2 94% | Confused | Bilirubin 6.8 | WBC 21,000 | CBD 12 mm w/ stone",
                    "prompt": "A 61F has **fever, RUQ pain, jaundice, hypotension, and confusion** (*Reynolds pentad* = Grade III severe acute cholangitis, TG18). After LR bolus & IV piperacillin-tazobactam, what is the **definitive life-saving intervention**?",
                    "meters": {"stability": 50, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "URGENT biliary decompression via ERCP (or PTBD if ERCP unavailable/fails) — do NOT delay for elective cholecystectomy",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 25, "trust": 25, "clockMin": 20},
                            "feedback": "Exact! **TG18 Grade III acute cholangitis** is pus under pressure — antibiotics alone cannot cure it. **Urgent ERCP decompression** is mandatory (PTBD is the rescue option)."
                        },
                        {
                            "label": "Continue IV antibiotics alone for 5 days and schedule laparoscopic cholecystectomy next week",
                            "nextNode": "n_bad",
                            "fatal": True,
                            "delta": {"stability": -35, "trust": -30, "clockMin": 90},
                            "feedback": "Fatal delay! Refractory septic shock from obstructive cholangitis rapidly progresses to multi-organ failure without drainage."
                        }
                    ]
                },
                "n2": {
                    "vitals": "Post-ERCP: Pus drained, CBD stent placed; afebrile by POD 2, BP 120/76 off pressors",
                    "prompt": "Patient recovers well after ERCP stenting & stone clearance. What follow-up surgical plan reduces recurrent biliary events?",
                    "choices": [
                        {
                            "label": "Interval/index cholecystectomy once sepsis resolves (and plan stent removal per endoscopist)",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 15, "clockMin": 10},
                            "feedback": "Correct! Removing the gallbladder prevents recurrent cholangitis/pancreatitis, and tracking **CBD stent removal** prevents 'forgotten stent' stone formation."
                        },
                        {
                            "label": "Discharge without gallbladder removal or stent follow-up instructions",
                            "nextNode": "n_bad",
                            "delta": {"stability": -15, "trust": -20, "clockMin": 10},
                            "feedback": "High recurrence of cholangitis and risk of a forgotten occluded biliary stent!"
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Severe Cholangitis Decompressed!",
                    "teachingPoint": "**Reynolds pentad** (Charcot triad + shock + altered sensorium) = **TG18 Grade III**. Resuscitate + IV antibiotics + **urgent ERCP/PTBD decompression**, then cholecystectomy & stent removal plan."
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "Missed Biliary Decompression.",
                    "teachingPoint": "Obstructive cholangitis with shock requires urgent biliary drainage — antibiotics alone fail."
                }
            }
        }
    },
    "pack_new_general_principles.json": {
        "mod-gen-energy-drains-stomas": {
            "id": "gen-eds-c01",
            "title": "High-Output Ileostomy & Electrosurgery Safety",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "HR 112 | BP 94/62 | Ileostomy output: 2,600 mL/24 h | Creatinine 2.1 (baseline 0.9) | Na 129 | Mg 1.2",
                    "prompt": "A 52M on POD 9 after emergency **end ileostomy** is dizzy with **2.6 L/day watery stoma output**. What is the key bedside fluid/electrolyte principle?",
                    "meters": {"stability": 65, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "Restrict hypotonic plain water, start isotonic oral glucose-electrolyte ORS + IV LR/Mg²⁺ replacement, and start loperamide (after ruling out C. diff/obstruction)",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 20, "trust": 20, "clockMin": 15},
                            "feedback": "Textbook! Plain water **drives sodium & fluid loss** across the jejunoileal mucosa. Use **isotonic/WHO-type ORS, IV crystalloid + Mg²⁺**, exclude *C. diff*, then add antimotility agents."
                        },
                        {
                            "label": "Tell him to drink 4 liters of plain tap water daily to 'flush his kidneys'",
                            "nextNode": "n_bad",
                            "delta": {"stability": -25, "trust": -25, "clockMin": 30},
                            "feedback": "Major trap! Excess hypotonic plain water worsens high-output ileostomy flux, hyponatremia, and AKI."
                        }
                    ]
                },
                "n2": {
                    "vitals": "Pre-op check in OT: Patient has a permanent cardiac pacemaker & monopolar pad needed",
                    "prompt": "Next day in OT, a patient with an **implanted cardiac pacemaker** needs dissection near a vessel. Which **electrosurgery setup** is safest?",
                    "choices": [
                        {
                            "label": "Prefer **bipolar forceps** (or harmonic/ultrasonic); if monopolar is required, place return pad **away from the pacemaker** so current doesn't cross the chest + check cardiology/magnet plan",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 20, "clockMin": 5},
                            "feedback": "Exact! **Bipolar** confines current between the two tips (no return pad needed), avoiding electromagnetic interference across the pacemaker."
                        },
                        {
                            "label": "Use high-wattage monopolar coagulation with the dispersive pad placed directly over the chest beside the pacemaker",
                            "nextNode": "n_bad",
                            "fatal": True,
                            "delta": {"stability": -30, "trust": -30, "clockMin": 5},
                            "feedback": "Dangerous! Current crossing the device can cause pacemaker inhibition, inappropriate shock, or myocardial lead burn."
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Stoma & OT Energy Safety Mastered!",
                    "teachingPoint": "High-output ileostomy (>1.5–2 L/d): **restrict plain water**, use **isotonic ORS + IV LR + Mg²⁺**, exclude *C. diff*, then loperamide. Prefer **bipolar/ultrasonic** around pacemakers."
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "Stoma / Electrosurgery Hazard.",
                    "teachingPoint": "Plain water worsens ileostomy losses; monopolar current across a pacemaker risks arrhythmia/inhibition."
                }
            }
        },
        "mod-gen-grafts-flaps-transplant": {
            "id": "gen-gft-c01",
            "title": "Why Skin Grafts Fail & Acute Transplant Rejection",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "HR 82 | BP 122/78 | Chronic tibial wound with exposed bare cortical bone (NO periosteum) & positive beta-hemolytic Strep swab",
                    "prompt": "A resident proposes placing a **split-thickness skin graft (STSG)** directly over **exposed bare tibial bone without periosteum** while *Strep pyogenes* is active. Why will it fail?",
                    "meters": {"stability": 80, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "Cancel STSG! Bare bone lacks vascular bed (needs a **flap**), AND *Group A Strep* destroys grafts — treat infection first!",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 10, "trust": 25, "clockMin": 10},
                            "feedback": "Gold-standard answer! Skin grafts survive by plasmatic imbibition → inosculation → revascularization, so **bare bone/tendon/cartilage (no periosteum/paratenon/perichondrium)** CANNOT take a graft. *Strep pyogenes* (>10⁵ CFU or ANY growth) dissolves grafts!"
                        },
                        {
                            "label": "Apply a thin meshed STSG right away and leave it uncovered to 'air dry'",
                            "nextNode": "n_bad",
                            "delta": {"stability": -15, "trust": -25, "clockMin": 20},
                            "feedback": "Guaranteed 100% graft loss from avascular bed + *Streptococcus* fibrinolysis + desiccation/shear!"
                        }
                    ]
                },
                "n2": {
                    "vitals": "10 days post-deceased-donor kidney transplant | Fever 38.1°C | Tender swollen graft | Creatinine jumped 1.3 → 2.6 | Oliguria",
                    "prompt": "A renal transplant recipient on **POD 10** develops graft tenderness, rising creatinine, and oliguria. Doppler rules out vascular thrombosis; USG rules out obstruction. Most likely diagnosis?",
                    "choices": [
                        {
                            "label": "Acute rejection (usually T-cell mediated) — confirm with **graft biopsy** and treat per transplant team (high-dose IV steroids)",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 20, "clockMin": 15},
                            "feedback": "Correct! **Days–weeks** post-transplant = **acute rejection** (typically cellular, reversible with pulse steroids). Contrast with **minutes–hours** hyperacute (preformed ABO/HLA antibodies) vs **months–years** chronic allograft nephropathy."
                        },
                        {
                            "label": "Hyperacute ABO rejection — perform immediate emergency nephrectomy without Doppler or biopsy",
                            "nextNode": "n_bad",
                            "delta": {"stability": -30, "trust": -25, "clockMin": 30},
                            "feedback": "Hyperacute rejection occurs **intra-operatively within minutes to hours**; removing a salvageable kidney with POD-10 acute rejection is a catastrophic error!"
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Graft Bed & Rejection Timing Nailed!",
                    "teachingPoint": "Grafts need a **vascular bed** (never bare bone without periosteum — use a **flap**) and **no *Group A Strep***. Transplant rejection: **Hyperacute** (min–hr), **Acute** (days–mo, biopsy + steroids), **Chronic** (mo–yr)."
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "Graft / Transplant Timing Error.",
                    "teachingPoint": "Never graft avascular bone or active *Strep pyogenes*; distinguish hyperacute (minutes) from acute (days–weeks) rejection."
                }
            }
        },
        "mod-gen-lap-onco-palliative": {
            "id": "gen-lop-c01",
            "title": "CO₂ Pneumoperitoneum Collapse & WHO Pain Ladder",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "Laparoscopy insufflation pressure 15 mmHg | HR drops 84 → 42 | BP crashes 116/72 → 68/40 | SpO2 94%",
                    "prompt": "Immediately after starting **CO₂ pneumoperitoneum** at 15 mmHg, the patient develops **sudden bradycardia + hypotension** (vasovagal/IVC compression or gas embolism). What is your **INSTANT FIRST MOVE**?",
                    "meters": {"stability": 50, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "DESUFFLATE the abdomen immediately, stop CO₂, place head-down left lateral (Durant) if embolism suspected, give 100% O2 + atropine/IV fluid",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 25, "trust": 25, "clockMin": 1},
                            "feedback": "Spot on! **Instant desufflation** reverses both vagal peritoneal stretch and IVC compression (and halts CO₂ entrainment in gas embolism). Resume later at lower pressure (8–10 mmHg) if stable."
                        },
                        {
                            "label": "Increase CO₂ insufflation pressure to 20 mmHg so you can see the vessels better",
                            "nextNode": "n_bad",
                            "fatal": True,
                            "delta": {"stability": -35, "trust": -30, "clockMin": 5},
                            "feedback": "Fatal mistake! Raising IAP worsens IVC collapse, cardiac output drop, and CO₂ embolism."
                        }
                    ]
                },
                "n2": {
                    "vitals": "Palliative clinic: 64M metastatic pancreatic Ca | Severe constant epigastric pain 9/10 | eGFR 24 mL/min",
                    "prompt": "A metastatic cancer patient with **CKD (eGFR 24)** has severe 9/10 pain uncontrolled by tramadol. Which **WHO Step-3 strong opioid** is **SAFEST** in severe renal impairment?",
                    "choices": [
                        {
                            "label": "Fentanyl (or low-dose methadone/buprenorphine under palliative specialist) — avoid routine morphine/codeine due to active toxic metabolites",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 20, "clockMin": 10},
                            "feedback": "Exact! **Morphine-6-glucuronide (M6G)** and **morphine-3-glucuronide** accumulate in renal failure causing narcosis, myoclonus, and respiratory depression. **Fentanyl** has no active renal metabolites!"
                        },
                        {
                            "label": "High-dose scheduled IV morphine + oral codeine every 4 hours with no renal adjustment",
                            "nextNode": "n_bad",
                            "delta": {"stability": -20, "trust": -25, "clockMin": 15},
                            "feedback": "High risk of severe **M6G-induced sedation, respiratory arrest, and neurotoxicity** in eGFR <30!"
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Laparoscopy & Palliative Care Safe!",
                    "teachingPoint": "Sudden hypotension/bradycardia on insufflation = **DESUFFLATE IMMEDIATELY**. In **CKD (eGFR <30)**, prefer **fentanyl** over morphine (avoids **M6G** accumulation)."
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "Laparoscopy / Opioid Safety Error.",
                    "teachingPoint": "Always desufflate first on CO₂ collapse; adjust opioids for renal failure to avoid M6G toxicity."
                }
            }
        }
    },
    "pack_new_p4_p6_deep.json": {
        "mod-new-p4-safety-deep": {
            "id": "new-safe-c01",
            "title": "Samira Kohli Consent & MCCD Form-4 Sequence",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "Intra-op: Diagnostic laparoscopy (consented for diagnostic scope + ovarian cystectomy only)",
                    "prompt": "During a **non-emergent** diagnostic laparoscopy, the surgeon discovers an unexpected benign-appearing **fibroid uterus** and asks to proceed immediately with **total hysterectomy** without waking the patient. Under **Samira Kohli v. Dr. Prabha Manchanda (SC India, 2008)**, what is the legal rule?",
                    "meters": {"stability": 90, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "DO NOT perform unconsented hysterectomy! Complete only the consented procedure — additional non-life-saving surgery needs prior valid consent (wake & discuss)",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 5, "trust": 25, "clockMin": 10},
                            "feedback": "Exact Indian medicolegal law! Under **Samira Kohli (2008)**, consent for one procedure is **NOT blanket consent** for additional non-emergent organ removal — only immediate life-saving measures are excepted."
                        },
                        {
                            "label": "Take a quick signature from the patient's husband outside OT and remove the uterus now",
                            "nextNode": "n_bad",
                            "delta": {"stability": -5, "trust": -35, "clockMin": 20},
                            "feedback": "Invalid! When a competent adult patient can be awakened and asked, **proxy family consent does NOT override Samira Kohli** for non-emergent procedures."
                        }
                    ]
                },
                "n2": {
                    "vitals": "Ward documentation: Completing MCCD (Form 4) after a hospital death",
                    "prompt": "A 68M dies of **septic shock (1 d)** secondary to **perforated duodenal ulcer (3 d)**; background **Type 2 DM (10 yr)**. Which line goes on **Part I(a) (Immediate cause)** of MCCD Form 4?",
                    "choices": [
                        {
                            "label": "Part I(a): Septic shock → I(b): Perforated duodenal ulcer; Part II: Type 2 Diabetes Mellitus (never write 'cardiopulmonary arrest'!)",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 5, "trust": 20, "clockMin": 5},
                            "feedback": "Textbook **ORGI / WHO MCCD Form 4**! Part I traces the causal chain **backward** (immediate → antecedent → underlying), Part II lists contributing conditions, and **'cardiopulmonary arrest'** is a mode of dying — never a valid cause!"
                        },
                        {
                            "label": "Part I(a): Cardiopulmonary arrest; leave Part I(b) and Part II blank",
                            "nextNode": "n_bad",
                            "delta": {"stability": 0, "trust": -25, "clockMin": 10},
                            "feedback": "Rejected! 'Cardiopulmonary arrest' / 'natural death' is a **mode of dying**, not a valid medical cause of death under RBD Act / MCCD rules."
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Indian Consent & MCCD Certified!",
                    "teachingPoint": "**Samira Kohli (2008):** no unconsented non-emergent extra surgery — proxy consent does not suffice if patient can be woken. **MCCD Form 4:** never write 'cardiopulmonary arrest'; order Part I immediate → underlying."
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "Medicolegal Documentation Error.",
                    "teachingPoint": "Respect patient autonomy under Samira Kohli; fill true causal chain in MCCD Form 4."
                }
            }
        }
    },
    "pack_new_ward_and_specialties.json": {
        "mod-new-onc-plastics-uro": {
            "id": "new-opu-c01",
            "title": "2 AM Congested Free Flap — Save the Reconstruction!",
            "startNode": "n1",
            "nodes": {
                "n1": {
                    "vitals": "HR 88 | BP 118/72 | 18 h post free anterolateral thigh flap | Flap: violaceous blue, swollen, brisk dark pinprick bleeding (<1 s)",
                    "prompt": "A post-op **free flap** turns **dusky purple/blue, tense, with hyper-rapid dark bleeding on pinprick**. What is happening?",
                    "meters": {"stability": 75, "trust": 65, "clockMin": 0},
                    "choices": [
                        {
                            "label": "Acute **VENOUS outflow thrombosis/congestion**! Call plastic/reconstructive senior IMMEDIATELY, remove tight constricting dressings/sutures at bedside, prep urgent OT re-exploration",
                            "nextNode": "n2",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 25, "clockMin": 5},
                            "feedback": "Exact! **Blue, tense, fast dark bleed** = **venous congestion** (most common & deadliest flap failure; worse than arterial insufficiency). Immediate senior alert + releasing tight ties saves flaps!"
                        },
                        {
                            "label": "Diagnose arterial spasm, apply ice packs on the flap, and reassess at 8 AM rounds",
                            "nextNode": "n_bad",
                            "fatal": True,
                            "delta": {"stability": -25, "trust": -30, "clockMin": 120},
                            "feedback": "Catastrophic! **Arterial insufficiency** is pale, cool, sluggish/absent bleed. Cooling vasoconstricts further, and waiting 6 hours guarantees irreversible flap necrosis!"
                        }
                    ]
                },
                "n2": {
                    "vitals": "Senior arriving in 10 min | Neck positioning flexed | External suture line tight over pedicle",
                    "prompt": "While waiting 10 minutes for OT, which **bedside maneuver** can relieve pedicle compression without harming the anastomosis?",
                    "choices": [
                        {
                            "label": "Check/neutralize head/limb positioning (avoid kinking pedicle), loosen tight circumferential tapes/dressings, keep patient warm & normotensive",
                            "nextNode": "n_good",
                            "optimal": True,
                            "delta": {"stability": 15, "trust": 20, "clockMin": 5},
                            "feedback": "Textbook bedside salvage! Eliminating external compression, warming the room, and optimizing MAP buys precious minutes before OT venous re-anastomosis *(medicinal leeches are only for selected non-re-explorable venous congestion)*."
                        },
                        {
                            "label": "Apply a tight compressive elastic bandage over the flap pedicle to 'reduce swelling'",
                            "nextNode": "n_bad",
                            "delta": {"stability": -30, "trust": -25, "clockMin": 10},
                            "feedback": "Crushes the low-pressure venous pedicle instantly — total flap loss!"
                        }
                    ]
                },
                "n_good": {
                    "isEnd": True,
                    "outcomeType": "win",
                    "outcome": "Free Flap Venous Salvage Initiated!",
                    "teachingPoint": "**Arterial failure** = pale, cool, empty, sluggish/no bleed. **Venous congestion** = dusky purple, swollen, brisk **dark** bleed (most common!). Urgent senior call + loosen ties + neutralize position + OT re-exploration."
                },
                "n_bad": {
                    "isEnd": True,
                    "outcomeType": "fail",
                    "outcome": "Missed Flap Compromise.",
                    "teachingPoint": "A purple, tense, fast-bleeding flap is **venous thrombosis** — an acute surgical emergency, never 'observe till morning' or compress!"
                }
            }
        }
    }
}


def main() -> int:
    added = 0
    for pack_file, mod_map in CASES_BY_PACK_MOD.items():
        fp = DATA / pack_file
        pack = json.loads(fp.read_text(encoding="utf-8"))
        for mod in pack.get("modules", []):
            mid = mod["id"]
            if mid not in mod_map:
                continue
            new_case = mod_map[mid]
            cases = mod.setdefault("cases", [])
            if any(c["id"] == new_case["id"] for c in cases):
                print(f"SKIP existing {new_case['id']} in {mid}")
                continue
            cases.append(new_case)
            added += 1
            print(f"ADDED {new_case['id']} -> {pack_file} :: {mid}")
        fp.write_text(json.dumps(pack, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Total new branching cases added: {added}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
