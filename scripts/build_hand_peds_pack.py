#!/usr/bin/env python3
"""Generate public/data/new/pack_new_hand_peds_extras.json (Option A — Final 2 SRB/Bailey & Love gaps)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "data" / "new" / "pack_new_hand_peds_extras.json"

PACK = {
    "schemaVersion": "1.0",
    "packId": "pack_new_hand_peds_extras",
    "packVersion": "1.2.1",
    "title": "Hand Infections, Peripheral Nerves & Pediatric Surgery Extras",
    "priority": "P5",
    "origin": "new",
    "modules": [
        # ─────────────────────────────────────────────────────────────
        # 1. HAND INFECTIONS & PERIPHERAL NERVE INJURIES
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-hand-nerves",
            "title": "Hand Infections & Peripheral Nerve Injuries",
            "subject": "General Surgery — Hand & Nerves",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 20,
            "cheatCard": [
                "**Kanavel's 4 Cardinal Signs** of **Pyogenic Flexor Tenosynovitis**: (1) **Flexed resting posture**, (2) **Fusiform swelling**, (3) **Tenderness along flexor tendon sheath**, (4) **Exquisite pain on passive extension** → **EMERGENCY IV abx + tendon-sheath washout!**",
                "**Felon** (tense pulp-space abscess with fibrous septa) = **mid-lateral or volar longitudinal incision** *(never fish-mouth!)*. **Fight bite** (clenched fist over tooth!) = ***Eikenella corrodens*** → **open washout + amoxicillin-clavulanate** *(never suture shut!)*.",
                "**3 Classic Nerve Deformities**: **Radial** = *wrist drop* (`cock-up splint`) · **Median** = *ape hand / hand of benediction* (`Phalen / OK sign — AIN!`) · **Ulnar** = *claw hand* (**Froment sign** — *adductor pollicis*, `knuckle-bender splint`).",
                "**Ulnar Paradox**: **HIGH ulnar palsy** (elbow) causes **LESS clawing** than **LOW ulnar palsy** (wrist) because **FDP to ring/little is also paralyzed!**",
            ],
            "abbreviations": ["CTS", "FDS", "FDP", "PIN", "AIN", "DIP", "PIP", "MCP"],
            "briefing": [
                {
                    "id": "v12-hand-b01",
                    "title": "Hand Space Infections, Fight Bites & Radial / Median / Ulnar Nerves",
                    "body": "Always evaluate hand injuries in a systematic **'T-N-V'** sequence: **Tendons** (**FDS** = flex PIP with other fingers held straight; **FDP** = flex DIP alone!), **Nerves** (radial/median/ulnar sensory + motor), and **Vascular** (capillary refill, Allen test). **Splint the hand in the 'Position of Safety' (Edinburgh / intrinsic-plus)**: **wrist 20–30° extended, MCP 70–90° flexed, IP fully extended!**\n\n**Paronychia vs Felon vs Tenosynovitis:**\n- **Paronychia** (nail fold — *S. aureus*): drain lifting eponychium / lateral fold if abscess; warm soaks if early cellulitis.\n- **Felon** (distal finger pulp — compartmentalized vertical septa → severe throbbing pain + osteomyelitis/necrosis risk!): release all septa via **volar longitudinal or high mid-lateral incision**.\n- **Horseshoe Abscess:** **Thumb (radial bursa)** communicates with **little finger (ulnar bursa)** in **Space of Parona**!",
                    "table": {
                        "headers": ["Nerve / Condition", "Signature Test / Deformity", "Key Splint / Treatment"],
                        "rows": [
                            ["Radial Nerve (C5–T1)", "**Wrist drop** + loss of MCP extension + 1st dorsal web numbness (*mid-shaft humerus / Saturday night palsy*)", "**Cock-up splint**; PIN palsy spares wrist extension (radial deviation)"],
                            ["Median Nerve (C6–T1)", "**Ape hand**, **Phalen/Tinel (CTS)**, **OK sign failure (AIN = FPL + FDP index)**, volar 3½ digits sensory", "**Carpal tunnel decompression** (transverse carpal ligament) if refractory"],
                            ["Ulnar Nerve (C8–T1)", "**Claw hand (4th–5th)**, **Froment sign** (IP thumb flexion via FPL!), **Card test** (interossei), volar 1½ digits", "**Knuckle-bender splint**; *high lesion = LESS clawing (ulnar paradox)*"],
                            ["Flexor Tenosynovitis", "**Kanavel's 4 signs** (flexed, fusiform, sheath tenderness, **pain on passive extension!**)", "**IV antibiotics + urgent surgical sheath irrigation** (no delay!)"],
                            ["Mallet Finger", "Dropped **DIP** (terminal extensor tendon rupture / bony avulsion)", "**Continuous DIP extension splint 6–8 weeks** (ORIF if large/subluxed joint!)"],
                            ["Dupuytren Contracture", "Palmar fascia myofibroblast nodules/cords → **ring & little MCP/PIP flexion**", "Collagenase / needle aponeurotomy / fasciectomy when **tabletop test positive**"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/derm_paronychia.webp",
                            "alt": "Acute paronychia involving the lateral nail fold of a digit",
                            "sourceName": "Wikimedia Commons (Hellerhoff)",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Paronychia_akut.jpg",
                        },
                        {
                            "src": "./images/clin_dupuytren.webp",
                            "alt": "Dupuytren contracture showing palmar cord and flexion contracture of ulnar digits",
                            "sourceName": "Wikimedia Commons (Frank C. Müller)",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Dupuytren_contracture.jpg",
                        },
                    ],
                    "seniorTrap": "NEVER close a **'fight bite'** (knuckle laceration from hitting a tooth!) primarily with sutures — as the fist opens, the tooth inoculum retracts deep into the **MCP joint & extensor tendon**! Treat with **joint washout, tetanus, leave open, and IV/PO amoxicillin-clavulanate** (covers ***Eikenella corrodens*** + *Strep* + *Staph* + anaerobes!).",
                    "sources": [
                        {"citation": "Green's Operative Hand Surgery / Bailey & Love 28e — Hand & Nerves", "badge": "Textbook", "verified": True},
                        {"citation": "SRB's Manual of Surgery — Hand Infections & Peripheral Nerves", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-hand-c01",
                    "title": "Throbbing Index Finger + Kanavel Signs at 11 PM",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 96 | Temp 38.0°C | 32M thorn prick 36 h ago | Index finger **sausage-swollen, held flexed**, agony on **gentle passive extension**",
                            "prompt": "A 32M carpenter pricked his volar index finger yesterday and now has **all 4 Kanavel signs**. What is your immediate management?",
                            "meters": {"stability": 85, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "Diagnose **pyogenic flexor tenosynovitis** — give **IV broad-spectrum antibiotics + tetanus + splinting + URGENT hand surgery consult for tendon sheath irrigation**",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 10, "trust": 25, "clockMin": 10},
                                    "feedback": "Spot on! Pus trapped inside the closed synovial flexor sheath rapidly destroys the **avascular tendon** (ischemic necrosis + permanent stiffness) within 24–48 h — urgent surgical washout saves the finger!"
                                },
                                {
                                    "label": "Prescribe oral cephalexin + warm water soaks and review in OPD next week",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -25, "trust": -30, "clockMin": 120},
                                    "feedback": "Disastrous! Untreated flexor tenosynovitis leads to **flexor tendon rupture, horseshoe abscess, osteomyelitis, or amputation!**"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Next ER bay: 21M 'fight bite' 2 cm laceration over 3rd MCP knuckle after punching someone's mouth",
                            "prompt": "A young man has a small puncture right over the **3rd MCP knuckle** from striking another person's teeth. **Single safest antibiotic & closure choice?**",
                            "choices": [
                                {
                                    "label": "**Leave OPEN** after thorough washout (X-ray for tooth fragment!), tetanus, splint in intrinsic-plus, and **amoxicillin-clavulanate** (*covers Eikenella!*)",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 10, "trust": 25, "clockMin": 10},
                                    "feedback": "Textbook! **Primary closure traps *Eikenella corrodens*, *Staph*, *Strep*, and oral anaerobes inside the MCP joint!** Always X-ray for retained tooth fragments and give amoxicillin-clavulanate."
                                },
                                {
                                    "label": "Close tightly with 4-0 nylon sutures and send home on clindamycin alone",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -20, "trust": -30, "clockMin": 15},
                                    "feedback": "Double error: suturing traps oral flora in the joint AND ***Eikenella* is intrinsically resistant to clindamycin** (and 1st-gen cephalosporins)!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Hand Emergencies Saved!",
                            "teachingPoint": "**Kanavel's 4 signs** = surgical emergency (**IV abx + sheath washout**). **Fight bite** = **X-ray, leave OPEN, washout, amoxicillin-clavulanate** (covers *Eikenella*!)."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Preventable Hand Disability.",
                            "teachingPoint": "Never send Kanavel+ tenosynovitis home on oral abx; never suture shut a clenched-fist human bite!"
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-hand-q01",
                    "type": "mcq",
                    "prompt": "Which of the following is the **SINGLE earliest & most sensitive Kanavel sign** of pyogenic flexor tenosynovitis?",
                    "options": [
                        "Exquisite pain on passive extension of the digit",
                        "Numbness of the fingernail tip",
                        "Black gangrenous eschar",
                        "Heberden node"
                    ],
                    "answerIndex": 0,
                    "rationale": "All 4 Kanavel signs: **flexed posture, fusiform swelling, volar sheath tenderness, and pain on passive extension** (often earliest/most sensitive!)."
                },
                {
                    "id": "v12-hand-q02",
                    "type": "mcq",
                    "prompt": "Why does a **HIGH ulnar nerve lesion** (at the elbow) produce **LESS clawing** of the ring and little fingers than a **LOW ulnar lesion** (at the wrist)?",
                    "options": [
                        "Median nerve compensates completely",
                        "Ulnar paradox — FDP (flexor digitorum profundus) to 4th & 5th digits is also paralyzed in high lesions!",
                        "Radial nerve takes over lumbricals",
                        "Skin fibrosis straightens fingers"
                    ],
                    "answerIndex": 1,
                    "rationale": "**Ulnar paradox**: clawing needs intact **FDP** pulling IP joints flexed against paralyzed lumbricals. High lesions knock out **FDP** too, so the fingers actually **look straighter!**"
                },
                {
                    "id": "v12-hand-q03",
                    "type": "mcq",
                    "prompt": "A patient attempting to pinch a piece of paper between thumb and index finger **flexes the thumb IP joint** (**Froment's sign**). Which muscle & nerve are paralyzed?",
                    "options": [
                        "Abductor pollicis brevis — Median nerve",
                        "Adductor pollicis — Ulnar nerve (deep branch)",
                        "Flexor pollicis longus — AIN (Median)",
                        "Extensor pollicis longus — PIN (Radial)"
                    ],
                    "answerIndex": 1,
                    "rationale": "With **adductor pollicis (ulnar nerve)** paralyzed, the patient substitutes **FPL (median/AIN)** to grip the paper → flexing the thumb IP joint (**Froment's sign+**)."
                },
                {
                    "id": "v12-hand-q04",
                    "type": "mcq",
                    "prompt": "Which **classic pathogen** in clenched-fist human bite wounds (*'fight bites'*) is **resistant to clindamycin and 1st-gen cephalosporins**?",
                    "options": ["Pseudomonas aeruginosa", "Eikenella corrodens", "Clostridium tetani", "Vibrio vulnificus"],
                    "answerIndex": 1,
                    "rationale": "***Eikenella corrodens*** (fastidious Gram-negative oral rod) — treat with **amoxicillin-clavulanate** (or ampicillin-sulbactam IV) + **washout + leave open!**"
                },
                {
                    "id": "v12-hand-q05",
                    "type": "mcq",
                    "prompt": "Which **splint position** prevents permanent joint stiffness (**Edinburgh / Position of Safety**)?",
                    "options": [
                        "Wrist flexed 45°, MCP extended 0°, IP flexed 90°",
                        "Wrist extended 20–30°, MCP flexed 70–90°, IP fully extended (0°)",
                        "Flat wooden paddle with thumb taped out",
                        "Tight fist position"
                    ],
                    "answerIndex": 1,
                    "rationale": "**Intrinsic-plus (safe) position**: **MCP collateral ligaments** are longest in **flexion** (prevents stiffness!), and **IP volar plates** stay taut in **extension**!"
                },
                {
                    "id": "v12-hand-q06",
                    "type": "mcq",
                    "prompt": "A softball hits the tip of a patient's extended finger; the **DIP joint droops** and cannot actively extend, though passive extension is full (**Mallet finger**). First-line uncomplicated treatment?",
                    "options": [
                        "Continuous DIP extension splinting (Stack splint) for 6–8 weeks!",
                        "Emergency amputation",
                        "Immediate wrist fusion",
                        "Flexion buddy taping"
                    ],
                    "answerIndex": 0,
                    "rationale": "Most closed **mallet fingers** heal with **strict continuous DIP extension splinting (6–8 wks)** — if the finger flexes even once, the clock resets! *(Surgery if large articular fracture >30% or volar subluxation.)*"
                },
                {
                    "id": "v12-hand-l01",
                    "type": "loadout",
                    "prompt": "Match each **upper-limb nerve palsy** to its **classic splint & sign**.",
                    "slots": [
                        {"key": "rad", "label": "Radial nerve", "options": ["Wrist drop · Cock-up splint", "Ape hand · Phalen/OK sign", "Claw hand · Froment sign"]},
                        {"key": "med", "label": "Median nerve", "options": ["Wrist drop · Cock-up splint", "Ape hand · Phalen/OK sign", "Claw hand · Froment sign"]},
                        {"key": "uln", "label": "Ulnar nerve", "options": ["Wrist drop · Cock-up splint", "Ape hand · Phalen/OK sign", "Claw hand · Froment sign"]}
                    ],
                    "answerMap": {
                        "rad": "Wrist drop · Cock-up splint",
                        "med": "Ape hand · Phalen/OK sign",
                        "uln": "Claw hand · Froment sign"
                    },
                    "rationale": "Every surgery OSCE & viva tests radial, median, and ulnar deformities side-by-side!"
                },
                {
                    "id": "v12-hand-s01",
                    "type": "sequence",
                    "prompt": "Order the **4 cardinal steps** of managing an acute **flexor tendon sheath infection**.",
                    "orderedItems": [
                        "Recognize Kanavel's 4 signs & confirm no foreign body / osteomyelitis on X-ray",
                        "Start IV broad-spectrum antibiotics + tetanus prophylaxis immediately",
                        "Arrange urgent surgical tendon-sheath drainage & irrigation (Bruner/mid-axial)",
                        "Splint in intrinsic-plus position, elevate, and begin early controlled rehab"
                    ]
                },
                {
                    "id": "v12-hand-f01",
                    "type": "flashcard",
                    "front": "What is a **Horseshoe Abscess** of the hand?",
                    "back": "Infection of the **radial bursa (thumb/FPL)** tracking proximally via **Space of Parona** into the **ulnar bursa (little finger)** — creating a U-shaped communicating swelling across wrist & palm!"
                },
                {
                    "id": "v12-hand-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **How do you test FDS vs FDP separately at the bedside?**",
                    "stages": [
                        {"q": "How do you isolate **FDS (Flexor Digitorum Superficialis)**?", "a": "Hold all **adjacent fingers flat in full extension** (blocks FDP's shared belly!) and ask patient to **flex the PIP joint**."},
                        {"q": "How do you isolate **FDP (Flexor Digitorum Profundus)**?", "a": "Hold the patient's **PIP joint straight** and ask them to **flex the DIP joint**."},
                        {"q": "Why should a **felon incision** avoid a 'fish-mouth' tip incision?", "a": "Fish-mouth incisions **destabilize the fingertip pad, create painful scars, and risk skin necrosis** — use a **volar longitudinal** or **high mid-lateral** incision dividing fibrous septa!"}
                    ]
                }
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 2. PEDIATRIC SURGERY EXTRAS
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-peds-extras",
            "title": "Pediatric Surgery Extras — Hirschsprung, Malrotation, CDH & Masses",
            "subject": "General Surgery — Pediatric",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 20,
            "cheatCard": [
                "**Bilious (GREEN) vomiting in a neonate = Malrotation with Midgut Volvulus** until proven otherwise! → **Upper GI contrast** (*corkscrew sign*, DJ junction right of midline) → **EMERGENCY Ladd procedure!**",
                "**Hirschsprung Disease**: failure of **neural crest migration** → **absent ganglion cells** (*Auerbach & Meissner plexuses*) in distal colon/rectum! Delayed meconium **>48 h**, **squirt/blast sign** on PR, **full-thickness rectal biopsy** confirms!",
                "**CDH (Bochdalek ~85–90% posterolateral LEFT)**: **bowel loops in chest, scaphoid abdomen** → **NEVER bag-mask ventilate!** (**Immediate endotracheal intubation + NG tube decompression + gentle ventilation**!).",
                "**Omphalocele** (*midline, **covered by sac**, cord inserts ON sac, **associated trisomies/Beckwith-Wiedemann!**) vs **Gastroschisis** (**RIGHT of intact cord**, **NO sac**, mat edematous bowel, **few chromosomal anomalies!**).",
            ],
            "abbreviations": ["CDH", "HD", "LFT", "UGI", "WT1", "VMA", "HVA"],
            "briefing": [
                {
                    "id": "v12-peds-b01",
                    "title": "Classic Neonatal Emergencies, Abdominal Wall Defects & Pediatric Masses",
                    "body": "Beyond acute intussusception and hypertrophic pyloric stenosis (covered in Legacy), every surgery resident must instantly spot **5 surgical newborn red flags**: **(1) Bilious vomiting** (malrotation!), **(2) Failure to pass meconium >48 h** (Hirschsprung / imperforate anus / meconium ileus), **(3) Scaphoid abdomen + respiratory distress** (CDH!), **(4) Drooling/choking on 1st feed** (EA/TEF), and **(5) Abdominal wall defect** (omphalocele vs gastroschisis).\n\n**Wilms Tumor vs Neuroblastoma (Classic Exam Table!):**\n- **Wilms (Nephroblastoma):** *2–5 yr*, **does NOT cross midline**, smooth firm, **healthy-looking child**, painless, **calcification RARE**, *WT1* gene (11p13) / WAGR / Beckwith-Wiedemann. **Do NOT biopsy routinely / avoid rupture!**\n- **Neuroblastoma:** *<2 yr*, **CROSSES midline**, irregular/nodular, **sick/irritable child** (*dancing eyes–dancing feet / opsoclonus-myoclonus*, raccoon eyes!), **calcification COMMON**, **↑urine VMA/HVA**, *N-MYC* amplification.",
                    "table": {
                        "headers": ["Condition", "Key Anatomy / Sign", "First / Definitive Action"],
                        "rows": [
                            ["Malrotation + Volvulus", "**Bilious (green) vomiting**; UGI **corkscrew** / abnormal DJ flexure", "**Emergency Ladd procedure** (detorse **counterclockwise!**, divide Ladd bands, widen mesentery, **appendicectomy**)"],
                            ["Hirschsprung Disease", "Delayed meconium **>48 h**, **squirt/blast sign** PR; transition zone on enema", "**Rectal suction/full-thickness biopsy** (no ganglion cells, **↑AChE fibers!**) → pull-through"],
                            ["CDH (Bochdalek)", "**Left posterolateral**, bowel in thorax, **scaphoid abdomen**; pulmonary hypoplasia", "**Immediate ETT + NG decompression** (*NEVER bag-mask!*); stabilize PPHN → delayed repair"],
                            ["Omphalocele", "**Midline**, **SAC present**, cord inserts **ON sac**; high **cardiac/chromosomal (T13/18/21)** risk", "Echo + karyotype + wrap moist sterile sac + staged closure / paint-wait"],
                            ["Gastroschisis", "**RIGHT of umbilicus**, **NO sac**, intact cord; **isolated** (rare trisomies!)", "Bowel bag/moist warm wrap, NG, fluids (**high evaporative loss!**) → silo/primary closure"],
                            ["Meckel Diverticulum", "**Rule of 2s**: 2% pop, **2 ft from IC valve**, 2 in long, **2 ectopic tissues** (gastric/pancreatic)", "Painless bleeding (**Tc-99m pertechnetate Meckel scan**); resection if symptomatic"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/diag_meckel_diverticulum.webp",
                            "alt": "Anatomical diagram of Meckel diverticulum on the antimesenteric border of the ileum",
                            "sourceName": "Wikimedia Commons (BruceBlaus)",
                            "license": "CC BY 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Meckel's_Diverticulum.png",
                        }
                    ],
                    "seniorTrap": "In **neonatal malrotation**, a **shocked newborn with bilious vomiting + peritonitis** goes **straight to OT** (skip contrast!) — and **detorse the bowel COUNTERCLOCKWISE** (*'turn back the hands of time'*, because volvulus twists clockwise!).",
                    "sources": [
                        {"citation": "Bailey & Love 28e — Pediatric Surgery Essentials", "badge": "Textbook", "verified": True},
                        {"citation": "SRB's Manual of Surgery — Pediatric Surgical Emergencies", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-peds-c01",
                    "title": "Newborn Distress + Scaphoid Abdomen — Bag-Mask Trap!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "Newborn 2 min post-delivery | SpO2 76% | Cyanotic | **Barrel chest + SCAPHOID abdomen** | Bowel sounds heard in left chest",
                            "prompt": "Delivery room alarm! A newborn is cyanotic with a **scaphoid abdomen and shifted right heart sounds** (left **Bochdalek CDH**). What is the **CRITICAL airway rule**?",
                            "meters": {"stability": 50, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "**DO NOT bag-mask ventilate!** Immediately **intubate (ETT)** + place **large NG/OG tube** to decompress stomach & avoid high airway pressures",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 25, "trust": 25, "clockMin": 2},
                                    "feedback": "Life-saving! Bag-mask ventilation pumps air straight into the **herniated stomach & bowel inside the chest**, catastrophically crushing the hypoplastic lungs & heart!"
                                },
                                {
                                    "label": "Give vigorous high-pressure bag-mask ventilation with 100% O2 for 5 minutes",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -40, "trust": -30, "clockMin": 5},
                                    "feedback": "Fatal error! Gastric distension inside the left hemithorax precipitates instant **cardiorespiratory collapse & pneumothorax!**"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Next call: 6-day-old neonate | Sudden **bright GREEN bilious vomiting** | Distension | Peritonitis developing",
                            "prompt": "A 6-day-old baby has **bilious vomiting** and early peritoneal signs. Classic **surgical emergency** & **operative detorsion direction**?",
                            "choices": [
                                {
                                    "label": "**Malrotation with midgut volvulus** → **emergent laparotomy (Ladd procedure)**, detorsing **COUNTERCLOCKWISE**!",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 25, "trust": 25, "clockMin": 10},
                                    "feedback": "Textbook! Midgut volvulus infarcts the entire **SMA-supplied bowel** in hours — **counterclockwise detorsion + Ladd bands + widen mesentery + appendicectomy!**"
                                },
                                {
                                    "label": "Reassure mother it's normal reflux and check stools next week",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -40, "trust": -35, "clockMin": 60},
                                    "feedback": "Catastrophic! Delayed volvulus causes **total midgut necrosis** (short bowel / fatal sepsis)."
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Neonatal Surgical Emergencies Mastered!",
                            "teachingPoint": "**CDH**: **NO bag-mask** → **ETT + NG immediately**. **Neonatal bilious vomiting** = **malrotation/volvulus** → **Ladd procedure (counterclockwise detorsion)**!"
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Critical Neonatal Surgery Error.",
                            "teachingPoint": "Never bag-mask CDH; never dismiss bright green bilious vomiting in a newborn!"
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-peds-q01",
                    "type": "mcq",
                    "prompt": "Which **gold-standard diagnostic test** confirms **Hirschsprung disease** (aganglionic megacolon)?",
                    "options": [
                        "Plain abdominal X-ray alone",
                        "Rectal biopsy showing **absent ganglion cells** in Auerbach/Meissner plexuses (+ hypertrophied AChE nerve fibers)",
                        "Serum alpha-fetoprotein",
                        "Urine VMA/HVA"
                    ],
                    "answerIndex": 1,
                    "rationale": "Contrast enema shows the **transition zone** (narrow aganglionic distal segment → dilated proximal normal colon!), but **rectal biopsy** is the **gold-standard confirmation**!"
                },
                {
                    "id": "v12-peds-q02",
                    "type": "mcq",
                    "prompt": "Which **abdominal wall defect** lies **RIGHT of an intact umbilical cord**, has **NO covering sac**, and has **LOW rates of associated chromosomal trisomies**?",
                    "options": ["Omphalocele", "Gastroschisis", "Umbilical hernia", "Urachal cyst"],
                    "answerIndex": 1,
                    "rationale": "**Gastroschisis** = *to the **RIGHT**, **NO sac**, matted exposed bowel, isolated defect (watch intestinal atresia & fluid/heat loss!)* · **Omphalocele** = ***midline, SAC covers**, cord **ON** sac, high **trisomy 13/18/21 & cardiac** anomalies!*"
                },
                {
                    "id": "v12-peds-q03",
                    "type": "mcq",
                    "prompt": "Which **abdominal mass** in a **1-year-old** is **ill-appearing, CROSSES the midline, shows stippled calcifications**, and secretes **↑urine VMA / HVA**?",
                    "options": ["Wilms tumor (nephroblastoma)", "Neuroblastoma", "Meckel diverticulum", "Choledochal cyst"],
                    "answerIndex": 1,
                    "rationale": "**Neuroblastoma** (adrenal medulla, neural crest): **crosses midline**, **calcifications common**, **ill child**, **↑VMA/HVA**, *N-MYC* · **Wilms**: **smooth, does NOT cross midline**, well child, *WT1*."
                },
                {
                    "id": "v12-peds-q04",
                    "type": "mcq",
                    "prompt": "In **Ladd's procedure** for **midgut volvulus**, which **4 key steps** are performed (classic viva)?",
                    "options": [
                        "Clockwise twist, splenectomy, pyloromyotomy, gastrectomy",
                        "Detorse **counterclockwise**, divide **Ladd bands**, broaden mesenteric base, **appendicectomy** (place cecum in LUQ, small bowel right!)",
                        "Primary resection of entire small bowel",
                        "Insert PEG tube only"
                    ],
                    "answerIndex": 1,
                    "rationale": "Always remove the **appendix** during Ladd's procedure because the cecum ends up in the **left upper quadrant** — otherwise future appendicitis would present completely atypically!"
                },
                {
                    "id": "v12-peds-q05",
                    "type": "mcq",
                    "prompt": "Which **site and side** accounts for **~85–90% of Congenital Diaphragmatic Hernias (CDH)**?",
                    "options": ["Right anterior (Morgagni)", "Left posterolateral (Bochdalek)", "Central esophageal hiatus", "Subxiphoid"],
                    "answerIndex": 1,
                    "rationale": "Mnemonic: **B**ochdalek = **B**ack & **L**eft (posterolateral left, ~85–90%, severe distress!) · **M**orgagni = **M**iddle/anterior (right retrosternal, often presents later)."
                },
                {
                    "id": "v12-peds-q06",
                    "type": "mcq",
                    "prompt": "Why does **Meckel's diverticulum** cause **painless lower GI bleeding** in toddlers, and which scan detects it?",
                    "options": [
                        "Ectopic **gastric mucosa** secreting acid → ileal ulcer; **Tc-99m pertechnetate (Meckel) scan**",
                        "Portal hypertension; MRCP",
                        "Rotavirus; stool culture",
                        "Bile acid leak; HIDA scan"
                    ],
                    "answerIndex": 0,
                    "rationale": "True diverticulum (all 3 layers!) — remnant of **vitelline / omphalomesenteric duct**. **Ectopic gastric mucosa** takes up **Tc-99m pertechnetate** (*enhanced by PPI/H₂ blocker or pentagastrin*)."
                },
                {
                    "id": "v12-peds-l01",
                    "type": "loadout",
                    "prompt": "Match each **pediatric surgical condition** to its **signature diagnostic clue**.",
                    "slots": [
                        {"key": "hd", "label": "Hirschsprung disease", "options": ["Squirt/blast sign + aganglionic biopsy", "Corkscrew sign on UGI contrast", "Midline mass? No — crosses midline!"]},
                        {"key": "mal", "label": "Malrotation / Volvulus", "options": ["Squirt/blast sign + aganglionic biopsy", "Corkscrew sign on UGI contrast", "Midline mass? No — crosses midline!"]},
                        {"key": "nb", "label": "Neuroblastoma", "options": ["Squirt/blast sign + aganglionic biopsy", "Corkscrew sign on UGI contrast", "Midline mass? No — crosses midline!"]}
                    ],
                    "answerMap": {
                        "hd": "Squirt/blast sign + aganglionic biopsy",
                        "mal": "Corkscrew sign on UGI contrast",
                        "nb": "Midline mass? No — crosses midline!"
                    },
                    "rationale": "Three rapid-fire pediatric surgery OSCE triggers!"
                },
                {
                    "id": "v12-peds-s01",
                    "type": "sequence",
                    "prompt": "Order the **immediate delivery-room management** of **left Bochdalek CDH**.",
                    "orderedItems": [
                        "DO NOT bag-mask ventilate (prevents gastric distension inside thorax)",
                        "Perform immediate endotracheal intubation (gentle low-pressure ventilation)",
                        "Insert large-bore NG/OG tube for continuous gastric decompression",
                        "Stabilize pulmonary hypertension (PPHN) in NICU before delayed surgical repair"
                    ]
                },
                {
                    "id": "v12-peds-f01",
                    "type": "flashcard",
                    "front": "**Undescended Testis (Cryptorchidism)** — **optimal age** for orchidopexy & **2 main reasons**?",
                    "back": "**Age:** **6–12 months** (by 18 mo max!).\n**Reasons:** (1) Preserve **fertility/spermatogenesis**, (2) Easier **physical exam surveillance** for testicular cancer (*germ cell tumor risk ~4–6× higher — orchidopexy aids early detection!*), plus repairs coexisting hernia & cuts torsion risk."
                },
                {
                    "id": "v12-peds-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **Omphalocele vs Gastroschisis — 4 differences**.",
                    "stages": [
                        {"q": "Position relative to the umbilical cord?", "a": "**Omphalocele:** **Midline** (cord inserts **on top of sac**). **Gastroschisis:** **RIGHT** of intact cord!"},
                        {"q": "Presence of protective sac?", "a": "**Omphalocele:** **YES** (amnion + peritoneum). **Gastroschisis:** **NO** (exposed edematous bowel!)."},
                        {"q": "Which requires urgent **echo + chromosomal screening** before surgery?", "a": "**Omphalocele** (~30–50% have **trisomy 13/18/21, cardiac anomalies, Beckwith-Wiedemann!**). Gastroschisis is usually isolated (but screen for **intestinal atresia**!)."}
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
