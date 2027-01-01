#!/usr/bin/env python3
"""Generate public/data/new/pack_new_organ_specialties_a.json (v1.2 Chapters 1–5)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "data" / "new" / "pack_new_organ_specialties_a.json"

PACK = {
    "schemaVersion": "1.0",
    "packId": "pack_new_organ_specialties_a",
    "packVersion": "1.2.0",
    "title": "Organ Specialties A — Head/Neck, Endocrine, Spleen & Urology (v1.2)",
    "priority": "P5",
    "origin": "new",
    "modules": [
        # ─────────────────────────────────────────────────────────────
        # 1. SALIVARY GLANDS
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-salivary",
            "title": "Salivary Gland Disorders & Tumors",
            "subject": "General Surgery — Head & Neck",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 18,
            "cheatCard": [
                "Rule of **80s** (classic): ~80% salivary tumors in **parotid**, ~80% of parotid tumors **benign**, ~80% of benign tumors **pleomorphic adenoma**. *(Smaller the gland, HIGHER the malignancy risk!)*",
                "**NEVER enucleate** a pleomorphic adenoma (pseudopods cause recurrence) → do **superficial parotidectomy** preserving **CN VII**.",
                "**Submandibular duct (Wharton)** accounts for ~80% of **sialolithiasis** (long uphill course, mucinous alkaline secretions, high Ca/PO4). **Never skip bimanual palpation!**",
                "**Adenoid cystic carcinoma**: classic **perineural invasion** (CN VII palsy / severe pain), late lung mets. **Frey syndrome** = gustatory sweating (*auriculotemporal nerve* aberrant cross-innervation).",
            ],
            "abbreviations": ["FNAC", "CN", "MRI", "USG", "WLE"],
            "briefing": [
                {
                    "id": "v12-sal-b01",
                    "title": "Parotid vs Submandibular Masses, Sialolithiasis & CN VII Landmarks",
                    "body": "Always distinguish **inflammatory/obstructive** (mealtime pain & swelling = sialolithiasis) from **neoplastic** (painless slow-growing mass; sudden growth, pain, skin fixation, hard consistency, trismus, or **facial nerve palsy** = **malignancy red flags**).\n\n**Key Rule of Gland Size vs Malignancy:** Parotid ~20% malignant, Submandibular ~40–50% malignant, Sublingual/Minor salivary glands ~70–90% malignant!\n\n**Diagnostic Workup:** High-resolution **USG + FNAC** (avoid open incisional biopsy of parotid — risks CN VII injury & tumor seeding!). Use **MRI with diffusion/contrast** for deep-lobe tumors, skull-base extension, or perineural spread.",
                    "table": {
                        "headers": ["Entity / Tumor", "Classic Location & Profile", "Key Pathology / Risk", "Core Surgical Treatment"],
                        "rows": [
                            ["Pleomorphic Adenoma", "Painless, firm, mobile lump below/behind **ear lobule** (raises lobule!)", "Biphasic epithelial + chondromyxoid stroma; **pseudopods**", "**Superficial parotidectomy** (never enucleate!)"],
                            ["Warthin Tumor", "Older male **smokers**; tail of parotid; **~10–15% bilateral**", "Papillary cystadenoma lymphomatosum; hot on **Tc-99m** scan", "Superficial/partial parotidectomy (or observation if frail)"],
                            ["Mucoepidermoid Ca", "**Most common malignant** salivary tumor overall", "Low vs high grade; mucin + epidermoid cells", "Parotidectomy ± **neck dissection** ± adjuvant RT"],
                            ["Adenoid Cystic Ca", "Submandibular / minor / palate; **painful, CN palsy**", "Cribriform 'Swiss-cheese' histology; **perineural invasion**", "Radical excision + adjuvant RT (late lung mets!)"],
                            ["Sialolithiasis", "**Submandibular (Wharton's duct ~80%)**; **mealtime colic**", "Radio-opaque **~80%** (vs parotid ~20% radio-opaque)", "Anterior duct stone: **intraoral removal**; hilar/gland stone: **submandibular excision**"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/path_pleomorphic_adenoma.webp",
                            "alt": "Histopathology of pleomorphic adenoma showing biphasic epithelial ducts and chondromyxoid stroma",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Pleomorphic_adenoma_high_mag.jpg",
                        }
                    ],
                    "seniorTrap": "During **submandibular gland excision**, always protect **3 nerves**: (1) **Marginal mandibular nerve** (branch of CN VII — incise ≥2–3 cm below mandible border / Hayes-Martin maneuver), (2) **Lingual nerve** (superior to Wharton's duct), and (3) **Hypoglossal nerve (CN XII)** (deep/medial on hyoglossus). During **parotidectomy**, identify CN VII trunk using the **tragal pointer** (1 cm deep & inferior), **tympanomastoid suture**, and **posterior belly of digastric**.",
                    "sources": [
                        {"citation": "Bailey & Love's Short Practice of Surgery 28e — Salivary Glands", "badge": "Textbook", "verified": True},
                        {"citation": "SRB's Manual of Surgery — Salivary Glands", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-sal-c01",
                    "title": "Painless Parotid Lump — Don't Enucleate!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 74 | BP 122/76 | 38F | 2.5 cm firm mobile mass raising right ear lobule | Facial nerve intact",
                            "prompt": "A 38F presents with a slow-growing, painless right parotid mass raising the ear lobule. **CN VII is completely intact**. What is your **FIRST diagnostic step**?",
                            "meters": {"stability": 95, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "High-resolution USG neck/parotid + USG-guided FNAC (never open incisional biopsy in OPD)",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 5, "trust": 20, "clockMin": 10},
                                    "feedback": "Exact! USG + FNAC gives safe tissue diagnosis without risking **facial nerve injury, sialocele, or tumor seeding** along a biopsy scar."
                                },
                                {
                                    "label": "Perform a local-anesthetic incisional wedge biopsy in the minor OT today",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -5, "trust": -30, "clockMin": 30},
                                    "feedback": "Never incise a parotid tumor blindly! Risks permanent **CN VII palsy** and seeding pleomorphic adenoma (very high recurrence)."
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "FNAC: Pleomorphic adenoma (Milan IVa) | Superficial lobe lesion on MRI",
                            "prompt": "FNAC confirms **pleomorphic adenoma** of the superficial lobe. Which operation minimizes recurrence while protecting CN VII?",
                            "choices": [
                                {
                                    "label": "Superficial parotidectomy (or extracapsular dissection by high-volume surgeon) with formal CN VII preservation",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 5, "trust": 25, "clockMin": 20},
                                    "feedback": "Textbook! Because pleomorphic adenoma has **microscopic pseudopods** protruding through its capsule, simple enucleation causes **20–45% recurrence** and malignant transformation risk (carcinoma ex-pleomorphic adenoma)."
                                },
                                {
                                    "label": "Simple intracapsular enucleation ('shelling it out') to save operating time",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -5, "trust": -30, "clockMin": 15},
                                    "feedback": "Enucleation leaves microscopic pseudopods behind — leading to multifocal recurrence requiring hazardous redo surgery near CN VII!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Parotid Tumor Managed Like a Specialist!",
                            "teachingPoint": "Work up parotid masses with **USG + FNAC** (no incisional biopsy!). Treat superficial pleomorphic adenoma with **superficial parotidectomy** preserving CN VII. Watch for **Frey syndrome** post-op!"
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Parotid Surgery Hazard.",
                            "teachingPoint": "Never perform open biopsy or intracapsular enucleation of a parotid pleomorphic adenoma — risks CN VII injury and multifocal recurrence."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-sal-q01",
                    "type": "mcq",
                    "prompt": "Why does **submandibular gland sialolithiasis** account for ~80% of all salivary stones?",
                    "options": [
                        "Pure serous acidic saliva with rapid gravity drainage",
                        "Long tortuous uphill Wharton's duct + viscous mucinous alkaline saliva rich in Ca²⁺/PO₄³⁻",
                        "Direct exposure to parotid amylase enzymes",
                        "Lack of parasympathetic innervation"
                    ],
                    "answerIndex": 1,
                    "rationale": "Wharton's duct courses **upward and around the mylohyoid** with thicker mucinous, alkaline, calcium-rich saliva → stasis and stone formation (~80% radio-opaque!)."
                },
                {
                    "id": "v12-sal-q02",
                    "type": "mcq",
                    "prompt": "Which salivary gland malignancy is classically linked to **perineural invasion** (facial palsy, severe pain) and **'Swiss-cheese' cribriform histology**?",
                    "options": [
                        "Warthin tumor",
                        "Pleomorphic adenoma",
                        "Adenoid cystic carcinoma",
                        "Acinic cell carcinoma"
                    ],
                    "answerIndex": 2,
                    "rationale": "**Adenoid cystic carcinoma** aggressively tracks along **nerve sheaths** (CN VII / trigeminal) and gives delayed hematogenous lung metastases even years later."
                },
                {
                    "id": "v12-sal-q03",
                    "type": "mcq",
                    "prompt": "A patient develops **sweating and flushing over the cheek while eating** 6 months after parotidectomy (**Frey syndrome**). Which nerve undergoes aberrant regeneration?",
                    "options": [
                        "Hypoglossal nerve (CN XII)",
                        "Auriculotemporal nerve (parasympathetic secretomotor fibers reinnervate sweat glands)",
                        "Lingual nerve",
                        "Marginal mandibular nerve"
                    ],
                    "answerIndex": 1,
                    "rationale": "**Frey syndrome (gustatory sweating):** cut parasympathetic fibers of the **auriculotemporal nerve** cross-reinnervate cutaneous sweat glands. Confirm with **Minor starch-iodine test**; treat with **topical antiperspirant or botulinum toxin**."
                },
                {
                    "id": "v12-sal-q04",
                    "type": "mcq",
                    "prompt": "Which **anatomical landmark** is most reliable for identifying the main trunk of the **facial nerve (CN VII)** during parotidectomy?",
                    "options": [
                        "Posterior belly of digastric & tragal pointer / tympanomastoid suture",
                        "External jugular vein crossing sternocleidomastoid",
                        "Stensen's duct orifice opposite upper 2nd molar",
                        "Hypoglossal nerve crossing carotid bifurcation"
                    ],
                    "answerIndex": 0,
                    "rationale": "Classic CN VII trunk landmarks: **tragal pointer** (~1 cm deep & inferior), **tympanomastoid suture** (most consistent bony landmark, ~6–8 mm deep), and upper border of **posterior belly of digastric**."
                },
                {
                    "id": "v12-sal-q05",
                    "type": "mcq",
                    "prompt": "Which salivary gland has the **HIGHEST proportion of malignant tumors**?",
                    "options": [
                        "Parotid gland (~20% malignant)",
                        "Submandibular gland (~40–50% malignant)",
                        "Sublingual / minor salivary glands (~70–90% malignant)",
                        "All glands have equal malignancy risk"
                    ],
                    "answerIndex": 2,
                    "rationale": "Inverse size rule: the **smaller the salivary gland**, the **higher the likelihood a tumor is malignant** (sublingual/minor > submandibular > parotid)."
                },
                {
                    "id": "v12-sal-l01",
                    "type": "loadout",
                    "prompt": "Match the **3 nerves at risk during submandibular gland excision** to their classic injury deficit.",
                    "slots": [
                        {"key": "mmn", "label": "Marginal mandibular nerve", "options": ["Ipsilateral lower-lip droop when smiling", "Numbness of anterior 2/3 tongue", "Tongue deviates toward injured side", "Hoarseness"]},
                        {"key": "ling", "label": "Lingual nerve", "options": ["Ipsilateral lower-lip droop when smiling", "Numbness/loss of sensation anterior 2/3 tongue", "Tongue deviates toward injured side", "Shoulder droop"]},
                        {"key": "cn12", "label": "Hypoglossal nerve (CN XII)", "options": ["Ipsilateral lower-lip droop when smiling", "Numbness of anterior 2/3 tongue", "Tongue deviates TOWARD injured side", "Loss of gag reflex"]}
                    ],
                    "answerMap": {
                        "mmn": "Ipsilateral lower-lip droop when smiling",
                        "ling": "Numbness/loss of sensation anterior 2/3 tongue",
                        "cn12": "Tongue deviates TOWARD injured side"
                    },
                    "rationale": "Always memorize all 3 for SRB vivas: **marginal mandibular** (lip droop — incise ≥2–3 cm below mandible), **lingual** (anterior 2/3 tongue sensation), **hypoglossal** (tongue deviates *toward* lesion)."
                },
                {
                    "id": "v12-sal-f01",
                    "type": "flashcard",
                    "front": "**Warthin Tumor** — 4 classic viva facts?",
                    "back": "1. Almost exclusively **parotid tail** (older **male smokers**).\n2. **~10–15% bilateral** / multifocal.\n3. **Hot spot** on **Tc-99m pertechnetate** scan (oncocytic mitochondria).\n4. Soft/cystic, benign (*papillary cystadenoma lymphomatosum*)."
                },
                {
                    "id": "v12-sal-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **Submandibular swelling painful during meals** in a 35M.",
                    "stages": [
                        {"q": "Classic single physical exam maneuver you MUST NOT forget?", "a": "**Bimanual palpation** of the floor of the mouth (one gloved finger inside, other under mandible) to palpate both gland and **Wharton's duct stone**."},
                        {"q": "Why might a plain X-ray detect submandibular stone better than parotid stone?", "a": "~**80% of submandibular** stones are radio-opaque (high calcium content) vs only ~**20% of parotid** stones. Use **occlusal view** (avoid bone overlap) or USG/CT."},
                        {"q": "Treatment of a stone palpable near the duct orifice vs deep inside the hilum/gland?", "a": "**Anterior/distal duct stone**: transoral duct slitting/sialendoscopy. **Deep hilar/intraglandular stone or chronic fibrosed gland**: **submandibular gland excision** (protecting marginal mandibular, lingual, hypoglossal nerves)."}
                    ]
                }
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 2. NON-THYROID NECK SWELLINGS & NECK DISSECTIONS
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-neck-swellings",
            "title": "Non-Thyroid Neck Swellings & Neck Dissections",
            "subject": "General Surgery — Head & Neck",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 20,
            "cheatCard": [
                "**Midline + moves with swallowing + moves on tongue protrusion** = **Thyroglossal cyst** → **Sistrunk operation** (remove cyst + tract + **central body of hyoid bone**!).",
                "**Anterior border of SCM (junction upper 1/3–lower 2/3)** = **Branchial cleft cyst** (2nd cleft most common). **Posterior triangle + brilliantly transilluminant** = **Cystic hygroma**.",
                "**Carotid body tumor (chemodectoma)**: pulsatile at carotid bifurcation, **moves horizontally NOT vertically**, **Lyre sign** splaying ICA/ECA — **NEVER biopsy!**",
                "**Modified Radical Neck Dissection (MRND)**: removes levels **I–V**, spares **1 (Type I: SAN)**, **2 (Type II: SAN + IJV)**, or **all 3 (Type III: SAN + IJV + SCM)** non-lymphatic structures.",
            ],
            "abbreviations": ["SCM", "IJV", "SAN", "MRND", "SND", "RND", "CBNAAT", "ATT"],
            "briefing": [
                {
                    "id": "v12-neck-b01",
                    "title": "Midline vs Lateral Neck Swellings + Robbins Levels & Dissections",
                    "body": "Classify every neck lump by **anatomical compartment** (midline vs anterior triangle vs posterior triangle) and **age/time** (*Rule of 7s / Skandalakis*: ~7 days = inflammatory, ~7 months = neoplastic, ~7 years = congenital).\n\n**India High-Yield:** In adults, persistent painless matted cervical lymphadenopathy or **collar-stud abscess** = **TB lymphadenitis** until proven otherwise — diagnose with **FNAC + CBNAAT/AFB**, treat with **ATT** (never wide open I&D!). Always rule out occult **H&N squamous cell carcinoma** in adults **>40 yr** with a persistent lateral cystic neck mass before calling it a 'branchial cyst'!",
                    "table": {
                        "headers": ["Swelling", "Location & Signature Sign", "Classic Trap / Treatment"],
                        "rows": [
                            ["Thyroglossal Duct Cyst", "**Midline** (usually infrahyoid); **moves UP on tongue protrusion** & swallowing", "**Sistrunk operation** (excise cyst + tract + **body of hyoid**). Confirm normal thyroid exists first!"],
                            ["2nd Branchial Cleft Cyst", "**Anterior border of SCM** (upper 1/3–lower 2/3); painless fluctuant", "In **adults >40 yr**, **exclude cystic HPV+ metastatic tonsil/oropharynx SCC** first!"],
                            ["Cystic Hygroma", "**Posterior triangle**, soft, **brilliantly transilluminant** (multiseptated lymphangioma)", "Risk of airway compression; USG/MRI + sclerotherapy (bleomycin/OK-432) or excision"],
                            ["Carotid Body Tumor", "Carotid bifurcation; **side-to-side mobility ONLY**, **Lyre sign** on CTA", "**NEVER biopsy/FNAC** (massive bleed!); vascular resection ± pre-op embolization"],
                            ["Collar-Stud Abscess (TB)", "Deep caseating node rupturing through **deep cervical fascia** into subcutis", "Confirm **CBNAAT/AFB**; **ATT** + anti-gravity aspiration (avoid sinus!)"],
                            ["Robbins Levels I–VI", "I submental/submandibular; II–IV **jugular chain** (upper/mid/lower); V posterior triangle; VI **central** (thyroid!)", "Level **VI** = thyroid; **Virchow (left supraclavicular, IV/Vb)** = GI/abdomen/pelvis met"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/clin_thyroglossal_cyst.webp",
                            "alt": "Midline thyroglossal duct cyst swelling in anterior neck",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Thyroglossal_cyst.jpg",
                        },
                        {
                            "src": "./images/diag_cervical_lymph_nodes.webp",
                            "alt": "Diagram of cervical lymph node levels I through VI",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Lymph_nodes_of_neck_levels.svg",
                        },
                    ],
                    "seniorTrap": "Three structures sacrificed in classic **Radical Neck Dissection (RND)**: **SAN** (CN XI — shoulder drop!), **IJV**, and **SCM** *(plus levels I–V)*. **MRND Type I** spares **SAN**, **Type II** spares **SAN + IJV**, **Type III** spares **SAN + IJV + SCM**.",
                    "sources": [
                        {"citation": "SRB's Manual of Surgery — Neck Swellings & Lymphatics", "badge": "Textbook", "verified": True},
                        {"citation": "Bailey & Love 28e — Neck & Cervical Lymphadenopathy", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-neck-c01",
                    "title": "Pulsatile Carotid Bifurcation Lump — Biopsy Trap!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 82 | BP 134/82 | 46M | Firm painless pulsatile swelling at right carotid bifurcation",
                            "prompt": "A 46M has a slow-growing neck mass that **moves horizontally (side-to-side) but NOT vertically** (Fontaine sign) and shows a **faint bruit**. What is your **FIRST diagnostic test**?",
                            "meters": {"stability": 95, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "Avoid biopsy/FNAC! Order **CT Angiography / MR Angiography** (look for **Lyre sign** splaying ICA & ECA)",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 5, "trust": 25, "clockMin": 15},
                                    "feedback": "Life-saving! Horizontal-only mobility at the carotid bifurcation = **carotid body tumor (paraganglioma)**. CTA/MRA confirms the classic **Lyre sign** splaying ICA & ECA."
                                },
                                {
                                    "label": "Perform a bedside trucut core needle biopsy to rule out TB/lymphoma",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -35, "trust": -30, "clockMin": 10},
                                    "feedback": "Catastrophic hemorrhage, airway compression, and stroke risk! **NEVER biopsy a suspected carotid body tumor.**"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "CTA: Hypervascular mass splaying ICA/ECA (Shamblin II) | Contralateral mass absent",
                            "prompt": "CTA confirms a **Shamblin II carotid body paraganglioma**. Before surgery, which **biochemical check** prevents an intraoperative hypertensive crisis?",
                            "choices": [
                                {
                                    "label": "Screen urine/plasma metanephrines (rule out functional catecholamine-secreting paraganglioma!) + pre-op vascular plan",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 10, "trust": 20, "clockMin": 15},
                                    "feedback": "Specialist-level answer! Although most carotid body tumors are non-functional, screening **metanephrines** prevents fatal catecholamine surge on tumor manipulation."
                                },
                                {
                                    "label": "No pre-op endocrine or vascular prep needed; remove blindly under local anesthesia",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -25, "trust": -25, "clockMin": 20},
                                    "feedback": "Uncontrolled hemorrhage and hypertensive crisis — carotid body tumors require GA, vascular control, and metanephrine screening!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Carotid Body Tumor Diagnosed Safely!",
                            "teachingPoint": "**Horizontal-only mobility** at carotid bifurcation = **carotid body tumor** (**Lyre sign** on CTA). **NEVER biopsy!** Screen **metanephrines** before surgical resection."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Carotid Triangle Catastrophe.",
                            "teachingPoint": "Core biopsy of a hypervascular carotid body paraganglioma causes torrential bleeding and stroke — diagnose with **CTA/MRA**."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-neck-q01",
                    "type": "mcq",
                    "prompt": "A 12-year-old boy has a painless **midline infrahyoid swelling** that elevates both on swallowing and on **protruding his tongue**. Which operation prevents recurrence?",
                    "options": [
                        "Simple incision and drainage",
                        "Simple cyst enucleation leaving the hyoid intact",
                        "Sistrunk operation (cyst + tract + central body of hyoid bone)",
                        "Total thyroidectomy"
                    ],
                    "answerIndex": 2,
                    "rationale": "**Sistrunk procedure** removes the cyst, entire tract up to foramen cecum, AND the **central body of the hyoid bone** (recurrence drops from ~50% to <3–5%). Always verify a normal thyroid gland on USG first!"
                },
                {
                    "id": "v12-neck-q02",
                    "type": "mcq",
                    "prompt": "In **Modified Radical Neck Dissection (MRND) Type III** (functional neck dissection), which 3 non-lymphatic structures are **preserved** while clearing levels I–V?",
                    "options": [
                        "Vagus nerve, carotid artery, phrenic nerve",
                        "Spinal accessory nerve (SAN), Internal jugular vein (IJV), and Sternocleidomastoid (SCM)",
                        "Submandibular gland, facial nerve, and external jugular vein",
                        "None — all 3 are sacrificed"
                    ],
                    "answerIndex": 1,
                    "rationale": "Memory aid for **MRND**: **Type I** preserves **1** (SAN); **Type II** preserves **2** (SAN + IJV); **Type III** preserves **all 3** (SAN + IJV + SCM)."
                },
                {
                    "id": "v12-neck-q03",
                    "type": "mcq",
                    "prompt": "A **48-year-old smoker** presents with a painless **cystic mass at the anterior border of the upper SCM**. What MUST you exclude before calling it a benign branchial cleft cyst?",
                    "options": [
                        "Cystic hygroma",
                        "Thyroglossal cyst",
                        "Cystic metastatic squamous cell carcinoma (especially tonsil / base of tongue primary!)",
                        "Carotid body aneurysm"
                    ],
                    "answerIndex": 2,
                    "rationale": "High-yield adult rule: in patients **>40 years**, a 'new branchial cyst' is **metastatic cystic SCC (often HPV+ oropharynx)** until proven otherwise — do USG/FNAC + panendoscopy/PET-CT!"
                },
                {
                    "id": "v12-neck-q04",
                    "type": "mcq",
                    "prompt": "Which congenital neck swelling sits in the **posterior triangle** and shows **brilliant transillumination**?",
                    "options": [
                        "Branchial cleft cyst",
                        "Cystic hygroma (lymphangioma)",
                        "Submental dermoid cyst",
                        "Thyroglossal cyst"
                    ],
                    "answerIndex": 1,
                    "rationale": "**Cystic hygroma** arises from sequestrated jugular lymph sacs in the posterior triangle, is compressible & **brilliantly transilluminant**, and can extend into the mediastinum."
                },
                {
                    "id": "v12-neck-q05",
                    "type": "mcq",
                    "prompt": "Which **Robbins cervical lymph node level** is most frequently involved by **papillary thyroid carcinoma** central compartment spread?",
                    "options": [
                        "Level Ia (submental)",
                        "Level Ib (submandibular)",
                        "Level V (posterior triangle)",
                        "Level VI (central compartment: prelaryngeal, pretracheal, paratracheal)"
                    ],
                    "answerIndex": 3,
                    "rationale": "**Level VI** is the central neck compartment (Delphian/prelaryngeal, pretracheal, paratracheal) — the #1 initial nodal station for **thyroid cancer** (and site of RLN/parathyroids!)."
                },
                {
                    "id": "v12-neck-l01",
                    "type": "loadout",
                    "prompt": "Match each **neck swelling** to its **signature diagnostic clue**.",
                    "slots": [
                        {"key": "tg", "label": "Thyroglossal cyst", "options": ["Moves on tongue protrusion", "Lyre sign splaying ICA/ECA", "Brilliantly transilluminant", "Anterior border SCM"]},
                        {"key": "cb", "label": "Carotid body tumor", "options": ["Moves on tongue protrusion", "Lyre sign splaying ICA/ECA", "Brilliantly transilluminant", "Anterior border SCM"]},
                        {"key": "ch", "label": "Cystic hygroma", "options": ["Moves on tongue protrusion", "Lyre sign splaying ICA/ECA", "Brilliantly transilluminant", "Anterior border SCM"]}
                    ],
                    "answerMap": {
                        "tg": "Moves on tongue protrusion",
                        "cb": "Lyre sign splaying ICA/ECA",
                        "ch": "Brilliantly transilluminant"
                    },
                    "rationale": "Three rapid OSCE spotter reflexes: **tongue protrusion** (thyroglossal), **Lyre sign** (carotid body), **brilliant transillumination** (cystic hygroma)."
                },
                {
                    "id": "v12-neck-f01",
                    "type": "flashcard",
                    "front": "**Troisier's Sign / Virchow's Node** — anatomical level & classic primary?",
                    "back": "Enlarged hard **left supraclavicular lymph node (Level IV / Vb)** where the **thoracic duct** drains into the left jugulo-subclavian junction → metastasis from **gastric, pancreatic, colorectal, renal, testicular, or lung cancer**."
                },
                {
                    "id": "v12-neck-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **Post-op shoulder droop** after neck dissection.",
                    "stages": [
                        {"q": "Which nerve was injured?", "a": "**Spinal accessory nerve (CN XI / SAN)** crossing **Level V (posterior triangle)**, causing trapezius paralysis."},
                        {"q": "Classic surface landmark in Level V?", "a": "**Erb's point** (posterior border of SCM where great auricular/lesser occipital/transverse cervical/SAN emerge — SAN exits ~1 cm superior to Erb's point)."},
                        {"q": "Why must we check for a normal thyroid before Sistrunk operation?", "a": "To exclude an **ectopic lingual/midline thyroid** being the patient's **ONLY functioning thyroid tissue**!"}
                    ]
                }
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 3. ADRENAL & OTHER ENDOCRINE SURGERY
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-adrenal-endocrine",
            "title": "Adrenal Masses, Pheochromocytoma & MEN Syndromes",
            "subject": "General Surgery — Endocrine",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 18,
            "cheatCard": [
                "**Pheochromocytoma** (*Rule of 10s* — modern ~30–40% genetic!): diagnose with **plasma free / 24h urinary metanephrines**. **ALWAYS start α-blockade (phenoxybenzamine/doxazosin) 7–14 days BEFORE β-blockade!**",
                "Giving **β-blocker FIRST** in pheochromocytoma causes **unopposed α-vasoconstriction → lethal hypertensive crisis!**",
                "**Conn syndrome (Primary Aldosteronism)**: refractory HTN + hypokalemia → **ARR (aldosterone/renin ratio)** → adrenal venous sampling if needed (unilateral adenoma = laparoscopic adrenalectomy).",
                "**MEN 1 (3 Ps)**: Pituitary, Parathyroid, Pancreas. **MEN 2A**: **M**edullary thyroid Ca, **P**heo, **P**arathyroid. **MEN 2B**: **M**TC, **P**heo, **M**ucosal neuromas/Marfanoid (*RET* mutation!). **Operate Pheo BEFORE thyroid!**",
            ],
            "abbreviations": ["CT", "MRI", "BP", "HTN", "MEN", "PTH"],
            "briefing": [
                {
                    "id": "v12-adr-b01",
                    "title": "Adrenal Incidentaloma, Pheochromocytoma & MEN 1 / 2A / 2B",
                    "body": "Every **adrenal incidentaloma** (≥1 cm on CT/MRI) needs TWO questions: **(1) Is it hormonally functional?** (screen **1 mg overnight dexamethasone suppression** for Cushing, **plasma/urine metanephrines** for pheo, and **ARR** if hypertensive/hypokalemic) and **(2) Is it malignant?** (adrenocortical carcinoma risk rises sharply at **>4 cm** or **>10–20 HU** on non-contrast CT with delayed washout).\n\n**Golden Surgical Rule:** **NEVER biopsy an adrenal mass** before biochemically excluding **pheochromocytoma** (and generally avoid biopsy in suspected resectable ACC due to tract seeding!).",
                    "table": {
                        "headers": ["Disorder", "Screening Test", "Classic Management Pearl"],
                        "rows": [
                            ["Pheochromocytoma", "**Plasma free / 24h urine metanephrines** (then CT/MRI; T2 'lightbulb')", "**α-block FIRST (7–14 d) + high salt/fluid**, THEN β-block if tachycardic → **laparoscopic adrenalectomy** (early adrenal vein ligation!)"],
                            ["Primary Aldosteronism (Conn)", "**Aldosterone-to-renin ratio (ARR)** + salt-loading confirmation", "Adrenal vein sampling distinguishes unilateral **adenoma (surgery)** vs bilateral hyperplasia (**spironolactone/eplerenone**)"],
                            ["Cushing (Adrenal Cortical)", "**1 mg overnight dexamethasone suppression** / late-night salivary cortisol", "Suppressed ACTH → unilateral CT mass → **adrenalectomy + peri-op stress steroid taper** (contralateral gland suppressed!)"],
                            ["Adrenocortical Ca (ACC)", "Usually **>4–6 cm**, irregular, necrosis, **>10 HU**, slow washout", "En-bloc open radical adrenalectomy (avoid capsule rupture!) ± mitotane"],
                            ["Insulinoma (Whipple Triad)", "Fasting glucose <50 + neuroglycopenic symptoms + relief with glucose (**↑insulin & ↑C-peptide**)", "Endoscopic US/CT localizes; enucleation or distal pancreatectomy *(check MEN1!)*"],
                            ["Gastrinoma (ZES)", "Recurrent/jejunal peptic ulcers + diarrhea; **fasting gastrin >1,000 + pH <2**", "Passaro's **gastrinoma triangle**; high-dose PPI + resection *(~25% MEN1!)*"],
                        ],
                    },
                    "seniorTrap": "In **MEN 2A / 2B** patients with BOTH **medullary thyroid carcinoma (MTC)** and **pheochromocytoma**, **ALWAYS remove the pheochromocytoma FIRST** (after α- then β-blockade) to prevent fatal hypertensive crisis during thyroidectomy!",
                    "sources": [
                        {"citation": "Endocrine Society Clinical Practice Guidelines — Pheochromocytoma & Incidentaloma", "badge": "Guideline", "verified": True},
                        {"citation": "Bailey & Love 28e — Adrenal Glands & Endocrine", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-adr-c01",
                    "title": "Adrenal Mass + Palpitations — Blockade Order Trap!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 122 | BP 210/118 | 36M | Episodic headache, sweating & palpitations | 4.5 cm left adrenal mass (T2 bright)",
                            "prompt": "Plasma free metanephrines are **8× elevated** confirming **pheochromocytoma**. A resident wants to start **IV metoprolol first** to bring the heart rate down. Your response?",
                            "meters": {"stability": 60, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "STOP β-blocker! Start **α-adrenergic blockade FIRST** (phenoxybenzamine or doxazosin) + oral salt/fluids for **7–14 days**, THEN add β-blocker only if tachycardic",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 20, "trust": 25, "clockMin": 10},
                                    "feedback": "Life-saving! Starting **β-blocker before α-blockade** blocks vasodilatory β₂ receptors while leaving **unopposed α₁ vasoconstriction**, triggering malignant hypertension, pulmonary edema, and stroke!"
                                },
                                {
                                    "label": "Give IV propranolol immediately to control HR 122",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -35, "trust": -30, "clockMin": 10},
                                    "feedback": "Lethal trap! Unopposed α-mediated vasoconstriction spikes BP dangerously and precipitates acute heart failure!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Pre-op day 14: BP 124/78 seated, mild nasal congestion & orthostasis (well α-blocked!) | HR 96",
                            "prompt": "Patient is safely α-blocked + hydrated and taken for **laparoscopic left adrenalectomy**. Immediately after clipping the **main adrenal vein**, what common post-op danger must anesthesia & JR1 watch for?",
                            "choices": [
                                {
                                    "label": "Sudden **hypotension** (catecholamine withdrawal) AND **hypoglycemia** (rebound insulin secretion!) — keep IV fluids/vasopressors & capillary glucose checks ready",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 15, "trust": 20, "clockMin": 10},
                                    "feedback": "Exact! Once the tumor is disconnected, sudden **loss of catecholamine tone** causes hypotension, and sudden relief of catecholamine-induced insulin suppression causes **rebound hypoglycemia**!"
                                },
                                {
                                    "label": "No fluid/glucose monitoring needed — restart high-dose β-blockers aggressively",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -20, "trust": -25, "clockMin": 15},
                                    "feedback": "Worsens post-excision hypotension and masks warning signs of hypoglycemia!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Pheochromocytoma Peri-Op Mastery!",
                            "teachingPoint": "**α-blockade 7–14 days FIRST**, then β-blockade if needed. Post-vein-ligation: watch for **hypotension** AND **rebound hypoglycemia**."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Pheochromocytoma Crisis Error.",
                            "teachingPoint": "Never give β-blockers before α-blockade; always monitor BP and blood glucose closely after tumor resection."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-adr-q01",
                    "type": "mcq",
                    "prompt": "Which **best initial biochemical test** has the highest sensitivity to confirm/exclude **pheochromocytoma**?",
                    "options": [
                        "Random serum cortisol",
                        "Plasma free metanephrines (or 24-hour urinary fractionated metanephrines)",
                        "Serum aldosterone-to-renin ratio",
                        "Image-guided adrenal core biopsy"
                    ],
                    "answerIndex": 1,
                    "rationale": "**Plasma free metanephrines** (or 24-h urine fractionated metanephrines) are first-line because metanephrines are secreted **continuously** (unlike episodic catecholamines). **Never biopsy** before excluding pheo!"
                },
                {
                    "id": "v12-adr-q02",
                    "type": "mcq",
                    "prompt": "A patient with **MEN 2A** is found to have BOTH **medullary thyroid carcinoma (MTC)** and a **left pheochromocytoma**. Correct operative sequence?",
                    "options": [
                        "Total thyroidectomy first, then pheo next month",
                        "Both simultaneously without α-blockade",
                        "α-block → β-block → **adrenalectomy FIRST**, THEN thyroidectomy",
                        "Parathyroidectomy first"
                    ],
                    "answerIndex": 2,
                    "rationale": "Classic surgical dogma: **ALWAYS resect the pheochromocytoma FIRST** (after α-blockade) so the patient does not suffer a lethal intraoperative hypertensive crisis during neck surgery!"
                },
                {
                    "id": "v12-adr-q03",
                    "type": "mcq",
                    "prompt": "What is the **anatomical difference** between the **right and left adrenal veins** (classic OT viva)?",
                    "options": [
                        "Right adrenal vein is short & enters IVC directly; left is longer & enters left renal vein",
                        "Left enters IVC directly; right enters right renal vein",
                        "Both enter the portal vein",
                        "Both drain directly into the azygos vein"
                    ],
                    "answerIndex": 0,
                    "rationale": "**Right adrenal vein**: VERY **short, fragile, straight into the IVC** (major bleed risk during right adrenalectomy!). **Left adrenal vein**: longer, drains into **left renal vein** (easy to control)."
                },
                {
                    "id": "v12-adr-q04",
                    "type": "mcq",
                    "prompt": "Which **MEN syndrome** is characterized by **MTC + Pheochromocytoma + Mucosal Neuromas + Marfanoid habitus** (*RET* M918T mutation)?",
                    "options": ["MEN 1", "MEN 2A", "MEN 2B (MEN 3)", "MEN 4"],
                    "answerIndex": 2,
                    "rationale": "**MEN 2B**: earliest and most aggressive **MTC** (often requires prophylactic thyroidectomy in **infancy!**) + pheo + **mucosal neuromas** + **Marfanoid habitus** (*no hyperparathyroidism!*)."
                },
                {
                    "id": "v12-adr-q05",
                    "type": "mcq",
                    "prompt": "On non-contrast CT, an **adrenal incidentaloma** is **highly likely benign lipid-rich adenoma** if its attenuation is:",
                    "options": ["≤10 Hounsfield Units (HU)", ">40 HU with necrosis", "6 cm irregular with invasion", ">25 HU with slow washout"],
                    "answerIndex": 0,
                    "rationale": "**<10 HU** on non-contrast CT indicates abundant intracellular lipid — strongly predicting a **benign adrenal adenoma**. Masses **>4 cm** or **>10 HU** require further washout CT/MRI and surgical evaluation."
                },
                {
                    "id": "v12-adr-l01",
                    "type": "loadout",
                    "prompt": "Match each **pancreatic / adrenal syndrome** to its **classic triad or screening marker**.",
                    "slots": [
                        {"key": "ins", "label": "Insulinoma", "options": ["Whipple triad + ↑C-peptide", "Fasting gastrin >1,000 + pH <2", "High ARR + low K⁺", "Plasma metanephrines"]},
                        {"key": "gas", "label": "Gastrinoma (ZES)", "options": ["Whipple triad + ↑C-peptide", "Fasting gastrin >1,000 + pH <2", "High ARR + low K⁺", "Plasma metanephrines"]},
                        {"key": "conn", "label": "Conn syndrome", "options": ["Whipple triad + ↑C-peptide", "Fasting gastrin >1,000 + pH <2", "High ARR + low K⁺", "Plasma metanephrines"]}
                    ],
                    "answerMap": {
                        "ins": "Whipple triad + ↑C-peptide",
                        "gas": "Fasting gastrin >1,000 + pH <2",
                        "conn": "High ARR + low K⁺"
                    },
                    "rationale": "Exogenous insulin has **LOW C-peptide**; endogenous **insulinoma** has **HIGH insulin + HIGH C-peptide**."
                },
                {
                    "id": "v12-adr-f01",
                    "type": "flashcard",
                    "front": "Why must a patient undergoing **adrenalectomy for unilateral Cushing adenoma** receive **peri-op stress glucocorticoids**?",
                    "back": "Chronic cortisol excess suppresses **CRH/ACTH**, causing **contralateral adrenal cortex atrophy** — sudden removal precipitates **acute Addisonian crisis** without peri-op steroid cover & slow taper!"
                },
                {
                    "id": "v12-adr-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **3 components of MEN 1 vs MEN 2A**.",
                    "stages": [
                        {"q": "MEN 1 (Wermer) classic 3 Ps?", "a": "**P**arathyroid hyperplasia (~90%, most common!), **P**ancreatic neuroendocrine tumors (gastrinoma > insulinoma), **P**ituitary adenoma (prolactinoma). Gene: *MEN1* (menin, chr 11q13)."},
                        {"q": "MEN 2A (Sipple) classic triad?", "a": "**M**edullary thyroid Ca (~95%), **P**heochromocytoma (~50%), **P**arathyroid hyperplasia (~20%). Gene: ***RET* proto-oncogene** (chr 10)."},
                        {"q": "Why order **both** serum calcium & calcitonin/metanephrines when screening?", "a": "Because **hyperparathyroidism** causes stones/bones/groans and **undetected pheo** causes fatal hypertensive crisis during any operation!"}
                    ]
                }
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 4. SPLEEN, AAST TRAUMA GRADING & PORTAL HYPERTENSION
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-spleen-portal-htn",
            "title": "Spleen, AAST Trauma Grading & Portal Hypertension",
            "subject": "General Surgery — HPB & Trauma",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 22,
            "cheatCard": [
                "Splenic trauma decision = **HEMODYNAMICS FIRST**! **Unstable + FAST+** → **Immediate laparotomy (splenectomy)**. **Stable** → **CT Abdomen + AAST Grade** → **NOM** ± angioembolization (*even Grade IV–V if stable & monitored!*).",
                "**OPSI (Overwhelming Post-Splenectomy Infection)**: encapsulated organisms (**SHiN**: *S. pneumoniae*, *H. influenzae* b, *N. meningitidis*). Vaccinate **2 wks BEFORE elective** OR **2 wks AFTER emergency** splenectomy *(never forget — highest risk in first 2 yrs & children!)*.",
                "**Portal HTN = HVPG >5 mmHg** (varices bleed at **≥12 mmHg**). **India #1 non-cirrhotic cause = EHPVO** (*extrahepatic portal vein obstruction* — normal LFTs, big spleen, variceal bleed!).",
                "**Acute Variceal Bleed**: **resuscitate restrictively (Hb target 7–8 g/dL!)**, **IV terlipressin/octreotide**, **IV ceftriaxone**, **endoscopic band ligation (EVL) within 12 h**. **TIPSS** = rescue bridge (shunts portal → hepatic vein; increases **encephalopathy**!).",
            ],
            "abbreviations": ["AAST", "NOM", "OPSI", "EHPVO", "HVPG", "TIPSS", "EVL", "SBP"],
            "briefing": [
                {
                    "id": "v12-spl-b01",
                    "title": "AAST Splenic Trauma, Post-Splenectomy Care & Portal Hypertension",
                    "body": "The spleen is the **#1 injured solid organ in blunt abdominal trauma**. Look for left lower rib fractures (9–11), left shoulder tip pain (**Kehr sign** — diaphragmatic irritation), and Morison/splenorenal free fluid on FAST.\n\n**Post-Splenectomy Hematologic Findings:** **Howell-Jolly bodies** (nuclear remnants in RBCs — classic proof of asplenia!), target cells, thrombocytosis (often peaks >10 lakh/mm³ day 7–14), leukocytosis.\n\n**Portal Hypertension Classification:**\n- **Pre-hepatic:** **EHPVO** (very common in Indian children/young adults — cavernoma on Doppler, **preserved liver function!**)\n- **Intra-hepatic:** Cirrhosis (alcohol, HBV/HCV, MASLD), NCPF (India)\n- **Post-hepatic:** Budd-Chiari syndrome (hepatic vein thrombosis), constrictive pericarditis",
                    "table": {
                        "headers": ["AAST Grade (2018)", "Key CT Finding", "Typical Strategy (If Stable)"],
                        "rows": [
                            ["Grade I", "Subcapsular hematoma **<10%** surface OR capsular tear **<1 cm** depth", "NOM (serial exams + Hb)"],
                            ["Grade II", "Subcapsular **10–50%**, intraparenchymal <5 cm, OR tear **1–3 cm**", "NOM"],
                            ["Grade III", "Subcapsular **>50%**, expanding/ruptured, OR tear **>3 cm** depth", "NOM + ICU/HDU monitoring (± angioembolization if blush)"],
                            ["Grade IV", "Active bleeding / **vascular injury** or **>25% devascularization**", "Angioembolization vs surgery (per stability & facility)"],
                            ["Grade V", "**Shattered spleen** or hilar vascular injury with devascularized spleen", "High failure rate — **splenectomy** if unstable/failing NOM"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/spec_splenic_rupture.webp",
                            "alt": "Gross specimen of traumatic splenic rupture",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Ruptured_spleen.jpg",
                        },
                        {
                            "src": "./images/endo_esophageal_varices.webp",
                            "alt": "Endoscopic view of large esophageal varices",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Esophageal_varices.jpg",
                        },
                    ],
                    "qualifiers": [
                        "Verify exact vaccine brands/schedules (PCV20/PCV15+PPSV23, MenACWY + MenB, Hib, annual flu) against current MoHFW/CDC/hospital splenectomy SOP."
                    ],
                    "seniorTrap": "In **acute variceal bleeding**, **DO NOT over-transfuse to Hb >10 g/dL** — excessive volume raises **portal pressure** and triggers catastrophic rebleeding! Target **Hb 7–8 g/dL** (restrictive strategy) + **prophylactic IV ceftriaxone** (prevents SBP & death!).",
                    "sources": [
                        {"citation": "AAST Organ Injury Scale — Spleen (2018 Revision)", "badge": "Guideline", "verified": True},
                        {"citation": "Baveno VII Consensus — Portal Hypertension & Variceal Bleed", "badge": "Guideline", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-spl-c01",
                    "title": "Blunt Trauma — Unstable Splenic Rupture vs OPSI Prep",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 136 | BP 74/46 | Left rib tenderness | eFAST: massive free fluid in splenorenal pouch & Morison's pouch",
                            "prompt": "A 24M bike-RTA patient arrives **hypotensive (BP 74/46)** after receiving 1 L warm crystalloid + blood started (**non-responder**). eFAST shows large free fluid. **Best next step?**",
                            "meters": {"stability": 45, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "Activate MTP (balanced 1:1:1 + TXA) and rush IMMEDIATELY to OT for **exploratory laparotomy (splenectomy)** — NO CT!",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 25, "trust": 25, "clockMin": 10},
                                    "feedback": "Classic ATLS gold standard! **Unstable + FAST+ = OT**, never CT (*'donut of death'*). Pack all 4 quadrants, control the splenic hilum (protect the **tail of pancreas**!)."
                                },
                                {
                                    "label": "Send him to CT scanner for exact AAST splenic grading before calling OT",
                                    "nextNode": "n_bad",
                                    "fatal": True,
                                    "delta": {"stability": -40, "trust": -30, "clockMin": 30},
                                    "feedback": "Fatal mistake! Hemodynamically unstable blunt trauma patients with positive FAST **never go to CT**."
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "POD 12 after emergency splenectomy | Stable, ready for discharge | Platelets 6.8 lakh/mm³ | Howell-Jolly bodies+",
                            "prompt": "Before discharging this **emergency splenectomy** patient, when should **encapsulated-organism vaccines (Pneumococcal, Hib, Meningococcal)** be given?",
                            "choices": [
                                {
                                    "label": "Around **POD 14 (2 weeks post-op)** — or just before discharge if high risk of being lost to follow-up! Give written **OPSI fever-alert card**",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 15, "trust": 20, "clockMin": 10},
                                    "feedback": "Exact! Optimal immune response is **~14 days post-emergency splenectomy** (or **14 days BEFORE elective** splenectomy) — and if follow-up is uncertain, vaccinate before discharge rather than miss it!"
                                },
                                {
                                    "label": "Vaccines aren't needed in adults — only children under 5",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -20, "trust": -25, "clockMin": 10},
                                    "feedback": "Lifelong OPSI risk affects **ALL ages** — untreated fulminant pneumococcal sepsis carries ~50% mortality!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Splenic Trauma & OPSI Prevention Nailed!",
                            "teachingPoint": "Unstable FAST+ = **straight to OT** (protect pancreatic tail!). Vaccinate **2 wks pre-op (elective)** or **~2 wks post-op (emergency)** against **SHiN** encapsulated bacteria."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Splenic Trauma / OPSI Error.",
                            "teachingPoint": "Never send hypotensive FAST+ trauma to CT; never skip lifelong **OPSI** vaccination counseling."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-spl-q01",
                    "type": "mcq",
                    "prompt": "What **single blood smear finding** confirms functional asplenia / prior splenectomy?",
                    "options": ["Auer rods", "Howell-Jolly bodies", "Ring trophozoites", "Heinz bodies"],
                    "answerIndex": 1,
                    "rationale": "**Howell-Jolly bodies** are basophilic nuclear DNA remnants normally culled by the spleen — their presence confirms asplenia/hyposplenism!"
                },
                {
                    "id": "v12-spl-q02",
                    "type": "mcq",
                    "prompt": "During emergency splenectomy, **which adjacent organ** is most at risk of iatrogenic injury when clamping the splenic hilum (leading to post-op pancreatic fistula)?",
                    "options": ["Right lobe of liver", "Tail of pancreas", "Duodenal C-loop", "Ascending colon"],
                    "answerIndex": 1,
                    "rationale": "The **tail of the pancreas** lies within the **lienorenal ligament** right against the splenic hilum (<1 cm in ~75% of patients) — clamp close to the spleen!"
                },
                {
                    "id": "v12-spl-q03",
                    "type": "mcq",
                    "prompt": "A **14-year-old boy from North India** presents with massive hematemesis, **huge splenomegaly, normal LFTs**, and Doppler showing **portal cavernoma**. Most likely cause?",
                    "options": [
                        "Alcoholic cirrhosis",
                        "EHPVO (Extrahepatic Portal Vein Obstruction)",
                        "Budd-Chiari syndrome",
                        "Hepatocellular carcinoma"
                    ],
                    "answerIndex": 1,
                    "rationale": "**EHPVO** is the **#1 cause of pediatric/young-adult variceal bleed in India** — classic triad: **variceal bleed + splenomegaly + preserved liver function** (often portal cavernoma on Doppler)."
                },
                {
                    "id": "v12-spl-q04",
                    "type": "mcq",
                    "prompt": "What is the **#1 major post-procedure complication** of **TIPSS** (*Transjugular Intrahepatic Portosystemic Shunt*)?",
                    "options": [
                        "Hepatic encephalopathy (occurs in ~25–35%!)",
                        "Acute appendicitis",
                        "Pneumothorax",
                        "Thyroid storm"
                    ],
                    "answerIndex": 0,
                    "rationale": "By shunting un-detoxified portal blood directly into the hepatic vein (bypassing hepatocytes), **TIPSS precipitates/worsens hepatic encephalopathy** (also monitor for shunt stenosis/thrombosis)."
                },
                {
                    "id": "v12-spl-q05",
                    "type": "mcq",
                    "prompt": "In **acute esophageal variceal hemorrhage**, which **target hemoglobin** minimizes rebleeding while safely supporting oxygenation (*Baveno VII*)?",
                    "options": ["Hb >12 g/dL", "Hb 7–8 g/dL (restrictive transfusion!)", "Hb 10–11 g/dL", "Never transfuse PRBCs"],
                    "answerIndex": 1,
                    "rationale": "Over-transfusion raises **portal venous pressure**, directly driving variceal rebleeding & mortality. **Restrictive target Hb 7–8 g/dL** + **terlipressin/octreotide** + **IV ceftriaxone** + **EVL ≤12 h**."
                },
                {
                    "id": "v12-spl-l01",
                    "type": "loadout",
                    "prompt": "Match the **4 key pillars of acute variceal bleed management**.",
                    "slots": [
                        {"key": "vaso", "label": "Splanchnic vasoconstrictor", "options": ["IV Terlipressin / Octreotide", "IV Ceftriaxone 1 g", "Endoscopic Band Ligation (EVL)", "Sengstaken-Blakemore (bridge)"]},
                        {"key": "abx", "label": "Antibiotic prophylaxis", "options": ["IV Terlipressin / Octreotide", "IV Ceftriaxone 1 g", "Endoscopic Band Ligation (EVL)", "Sengstaken-Blakemore (bridge)"]},
                        {"key": "endo", "label": "Definitive endoscopic Rx", "options": ["IV Terlipressin / Octreotide", "IV Ceftriaxone 1 g", "Endoscopic Band Ligation (EVL)", "Sengstaken-Blakemore (bridge)"]}
                    ],
                    "answerMap": {
                        "vaso": "IV Terlipressin / Octreotide",
                        "abx": "IV Ceftriaxone 1 g",
                        "endo": "Endoscopic Band Ligation (EVL)"
                    },
                    "rationale": "**Baveno VII bundle:** restrictive resuscitation (Hb 7–8) + **terlipressin/octreotide** + **IV ceftriaxone** + **EVL within 12 h** (TIPSS for refractory rescue; balloon tamponade only ≤24 h bridge after intubation!)."
                },
                {
                    "id": "v12-spl-f01",
                    "type": "flashcard",
                    "front": "What is **Kehr's Sign** and what is **HVPG threshold** for variceal rupture?",
                    "back": "**Kehr's sign:** referred **left shoulder tip pain** from subdiaphragmatic blood irritating the left phrenic nerve (C3–C5).\n**HVPG:** normal 1–5 mmHg · clinically significant portal HTN **≥10 mmHg** · variceal bleed threshold **≥12 mmHg**."
                },
                {
                    "id": "v12-spl-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **Post-splenectomy OPSI prevention & selective shunt**.",
                    "stages": [
                        {"q": "Which 3 classic encapsulated organisms cause OPSI (*SHiN*)?", "a": "***S**treptococcus pneumoniae* (~50–90%!), ***H**aemophilus influenzae* type b, and ***N**eisseria meningitidis* (plus *Capnocytophaga* dog-bite risk & severe malaria in India!)."},
                        {"q": "What is the **Warren shunt**?", "a": "**Distal splenorenal shunt (DSRS)** — a **selective** shunt that decompresses gastroesophageal varices via the spleen → left renal vein while **preserving hepatopetal portal flow** (less encephalopathy than portocaval!)."},
                        {"q": "Timing of vaccines in **elective vs emergency** splenectomy?", "a": "**Elective:** ≥2 weeks **BEFORE** surgery. **Emergency:** ~2 weeks **AFTER** surgery (or pre-discharge if follow-up uncertain)."}
                    ]
                }
            ]
        },

        # ─────────────────────────────────────────────────────────────
        # 5. UROLOGIC ONCOLOGY & ANDROLOGY
        # ─────────────────────────────────────────────────────────────
        {
            "id": "mod-v12-uro-onco-andrology",
            "title": "Urologic Oncology & Andrology",
            "subject": "General Surgery — Urology",
            "wing": "Organ Specialties",
            "priority": "P5",
            "origin": "new",
            "estMinutes": 20,
            "cheatCard": [
                "**RCC (Renal Cell Ca)**: classic triad (only ~10%!) = **hematuria + flank pain + palpable mass**. **Non-reducible LEFT varicocele** in older man → rule out **left RCC invading renal vein!**",
                "**Testicular Mass**: **NEVER perform trans-scrotal biopsy or scrotal incision!** → **Scrotal USG + AFP/β-hCG/LDH + HIGH INGUINAL (radical) orchidectomy** (controls spermatic cord first; avoids aberrant inguinal node spread!).",
                "**Painless gross hematuria in >40 yr smoker** = **Urothelial Bladder Cancer** until proven otherwise → **CT Urography + Cystoscopy** (TURBT for staging).",
                "**Ischemic (low-flow) Priapism (>4 h)**: painful rigid corpora, **dark hypoxic blood (pH <7.25)** → **corporal aspiration + phenylephrine** (urology emergency — fibrosis/ED!).",
            ],
            "abbreviations": ["RCC", "IVC", "AFP", "LDH", "PSA", "TURBT", "NSGCT", "BPH"],
            "briefing": [
                {
                    "id": "v12-uro-b01",
                    "title": "RCC, Bladder, Prostate, Testicular Tumors & Acute Andrology",
                    "body": "**India High-Yield:** **Penile squamous cell carcinoma** remains disproportionately common in uncircumcised men with phimosis/poor hygiene/HPV; **biopsy confirms**, treat with organ-sparing excision / partial or total penectomy + inguinal node staging. Remember **painful vs painless scrotal mass**: always exclude **testicular torsion** acutely (`TWIST` score!) and **tumor** subacutely.\n\n**Testicular Tumor Markers (Before & After Orchidectomy!):**\n- **Seminoma:** **AFP is ALWAYS NORMAL!** (If AFP is elevated in a 'seminoma', treat as **mixed NSGCT!**) Mild **β-hCG** in ~15%.\n- **Yolk Sac Tumor:** **↑↑AFP** (Schiller-Duval bodies — most common pediatric testis tumor).\n- **Choriocarcinoma:** **↑↑β-hCG** (early hematogenous cannonball lung mets; hyperthyroidism risk!).\n- **LDH:** reflects overall tumor burden.",
                    "table": {
                        "headers": ["Malignancy / Condition", "Signature Clue / Marker", "Core Surgical Rule"],
                        "rows": [
                            ["Renal Cell Ca (Clear Cell)", "CT enhancing cortical mass; **paraneoplastic** (↑EPO/polycythemia, ↑Ca²⁺, HTN, Stauffer syndrome); **IVC thrombus**", "**Partial nephrectomy** (T1a ≤4 cm) or **radical nephrectomy** (*VHL* gene, 3p)"],
                            ["Bladder Urothelial Ca", "**Painless gross hematuria**, smoking / aniline dye / *Schistosoma* (SCC)", "**CT Urography + Cystoscopy → TURBT** (non-muscle invasive: intravesical BCG; muscle-invasive: **radical cystectomy** + neo-adjuvant chemo)"],
                            ["Prostate Adenocarcinoma", "Peripheral zone (hard nodular DRE!); **PSA**; Gleason/ISUP grade", "Active surveillance (low risk) vs **radical prostatectomy / RT**; metastatic = **ADT** *(watch cord compression!)*"],
                            ["Testicular Tumor", "Painless hard intratesticular lump; **no trans-scrotal biopsy!**", "**High inguinal orchidectomy**; seminoma = **radiosensitive**, NSGCT = **platinum chemo (BEP)**"],
                            ["Ischemic Priapism", "**Painful rigid corpora, soft glans** >4 h; sickle cell / drugs; hypoxic ABG", "**Corporal aspiration/irrigation + intracavernosal phenylephrine** (emergency!)"],
                            ["Varicocele", "'Bag of worms' — **>90% LEFT** (left testicular vein enters **left renal vein at 90°**!)", "Sudden **non-reducible / right-sided** varicocele in >40 y → **USG/CT abdomen for RCC/IVC!**"],
                        ],
                    },
                    "media": [
                        {
                            "src": "./images/usg_hydrocele.webp",
                            "alt": "Scrotal ultrasound showing anechoic fluid surrounding the testis (hydrocele)",
                            "sourceName": "Wikimedia Commons",
                            "license": "CC BY-SA 3.0",
                            "attributionUrl": "https://commons.wikimedia.org/wiki/File:Hydrocele_ultrasound.jpg",
                        }
                    ],
                    "seniorTrap": "In **acute urinary retention with severe BPH vs Prostate Ca**, check **PSA** carefully (acute retention/catheterization/prostatitis transiently **elevates PSA** — don't diagnose cancer from an ER retention PSA!). And **never delay** decompression of acute retention with **post-obstructive diuresis monitoring** (>200 mL/h × 2 h).",
                    "sources": [
                        {"citation": "EAU Guidelines — Renal Cell, Bladder, Testicular & Priapism", "badge": "Guideline", "verified": True},
                        {"citation": "Bailey & Love 28e — Kidney, Bladder, Prostate & Testis", "badge": "Textbook", "verified": True},
                    ],
                }
            ],
            "cases": [
                {
                    "id": "v12-uro-c01",
                    "title": "Painless Testicular Lump — The Biopsy & Incision Trap!",
                    "startNode": "n1",
                    "nodes": {
                        "n1": {
                            "vitals": "HR 76 | BP 118/72 | 26M | Painless rock-hard right intratesticular mass × 3 mo | Transillumination negative",
                            "prompt": "A 26M has a firm, painless **intratesticular** mass (does NOT transilluminate). A junior asks to do a **trans-scrotal needle biopsy** in OPD to confirm cancer before planning surgery. What do you say?",
                            "meters": {"stability": 95, "trust": 65, "clockMin": 0},
                            "choices": [
                                {
                                    "label": "STRICTLY CONTRAINDICATED! Order **scrotal USG + serum AFP, β-hCG, LDH**, then **HIGH INGUINAL (radical) orchidectomy**",
                                    "nextNode": "n2",
                                    "optimal": True,
                                    "delta": {"stability": 5, "trust": 25, "clockMin": 15},
                                    "feedback": "Gold standard! The testis drains to **para-aortic nodes**; breaching the scrotum seeds **inguinal lymph nodes** and ruins lymphatic staging!"
                                },
                                {
                                    "label": "Proceed with trans-scrotal punch biopsy in OPD for quick histology",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -10, "trust": -35, "clockMin": 20},
                                    "feedback": "Major urologic error! Scrotal violation contaminates the **superficial inguinal lymphatic basin** and forces hemiscrotectomy/groin radiation!"
                                }
                            ]
                        },
                        "n2": {
                            "vitals": "Pathology: 'Pure Seminoma' | Pre-op AFP = 420 ng/mL (markedly HIGH!) | β-hCG = 12 | LDH = 680",
                            "prompt": "Pathology reads **'pure seminoma'**, BUT pre-op **AFP is 420 ng/mL**. How must this tumor be classified & managed?",
                            "choices": [
                                {
                                    "label": "Treat as **Non-Seminomatous Germ Cell Tumor (NSGCT / Mixed GCT)** — pure seminoma **NEVER** produces AFP!",
                                    "nextNode": "n_good",
                                    "optimal": True,
                                    "delta": {"stability": 10, "trust": 25, "clockMin": 10},
                                    "feedback": "Spot on exam favorite! Any **elevated AFP** proves an occult non-seminomatous component (e.g., yolk sac element) → stage & treat as **NSGCT** (BEP chemo, NOT seminoma radiation!)."
                                },
                                {
                                    "label": "Ignore AFP and treat as pure seminoma with single-modality radiotherapy",
                                    "nextNode": "n_bad",
                                    "delta": {"stability": -20, "trust": -30, "clockMin": 15},
                                    "feedback": "NSGCT elements are **radio-resistant** — ignoring elevated AFP leads to treatment failure and progression!"
                                }
                            ]
                        },
                        "n_good": {
                            "isEnd": True,
                            "outcomeType": "win",
                            "outcome": "Testicular Cancer Staging Mastered!",
                            "teachingPoint": "**NEVER** do trans-scrotal biopsy — always **USG + AFP/β-hCG/LDH + high inguinal orchidectomy**. **Pure seminoma NEVER elevates AFP** (↑AFP = treat as **NSGCT**!)."
                        },
                        "n_bad": {
                            "isEnd": True,
                            "outcomeType": "fail",
                            "outcome": "Testicular Oncology Violation.",
                            "teachingPoint": "Scrotal violation alters lymphatic drainage to inguinal nodes; elevated AFP overrides histology and mandates NSGCT treatment."
                        }
                    }
                }
            ],
            "drills": [
                {
                    "id": "v12-uro-q01",
                    "type": "mcq",
                    "prompt": "A **58-year-old man** develops a sudden **LEFT varicocele that does NOT disappear when lying supine**. What critical diagnosis must be ruled out immediately?",
                    "options": [
                        "Epididymitis",
                        "Hydrocele",
                        "Left Renal Cell Carcinoma (RCC) with left renal vein tumor thrombus",
                        "Spermatocele"
                    ],
                    "answerIndex": 2,
                    "rationale": "The **left gonadal vein drains at 90° into the left renal vein**. An acute, **non-reducible left varicocele** (or isolated right varicocele!) in an older adult is classic for **renal vein / IVC obstruction by RCC**!"
                },
                {
                    "id": "v12-uro-q02",
                    "type": "mcq",
                    "prompt": "What is the **first-line treatment** for **high-risk Non-Muscle-Invasive Bladder Cancer (NMIBC: T1 / CIS / high-grade Ta)** after complete TURBT?",
                    "options": [
                        "Intravesical BCG immunotherapy",
                        "Oral antibiotics for 4 weeks",
                        "Immediate total nephrectomy",
                        "High-dose radiotherapy alone"
                    ],
                    "answerIndex": 0,
                    "rationale": "High-risk **NMIBC** receives **intravesical BCG** (reduces recurrence & progression). **Muscle-invasive bladder cancer (≥T2)** requires **neoadjuvant cisplatin chemo + radical cystectomy**!"
                },
                {
                    "id": "v12-uro-q03",
                    "type": "mcq",
                    "prompt": "A patient with **sickle cell disease** presents with a **painful rigid erection for 6 hours** (soft glans; cavernous blood gas: **pH 7.10, pO₂ 22, pCO₂ 70**). Diagnosis & immediate treatment?",
                    "options": [
                        "Non-ischemic high-flow priapism — observe",
                        "Ischemic low-flow priapism — emergent corporal aspiration/irrigation + intracavernosal phenylephrine",
                        "Peyronie disease — oral vitamin E",
                        "Paraphimosis — dorsal slit"
                    ],
                    "answerIndex": 1,
                    "rationale": "Painful rigid corpora + **acidotic hypoxic blood** = **ischemic (low-flow) priapism** — a true **urological compartment emergency** (>4–6 h risks permanent smooth muscle fibrosis & ED!)."
                },
                {
                    "id": "v12-uro-q04",
                    "type": "mcq",
                    "prompt": "Which **zone of the prostate** harbors ~70–80% of **prostate adenocarcinomas** (palpable on DRE), vs **BPH**?",
                    "options": [
                        "Prostate Ca: Peripheral zone; BPH: Transition zone",
                        "Prostate Ca: Transition zone; BPH: Peripheral zone",
                        "Both arise strictly from central zone",
                        "Both arise from anterior fibromuscular stroma"
                    ],
                    "answerIndex": 0,
                    "rationale": "**Prostate Ca** → **Peripheral zone** (posterior, felt as hard nodule on DRE; late urinary obstruction). **BPH** → **Transition zone** (surrounds urethra → early LUTS!)."
                },
                {
                    "id": "v12-uro-q05",
                    "type": "mcq",
                    "prompt": "Which **lymph node group** is the primary landing zone for **testicular cancer** (retroperitoneal)?",
                    "options": ["Superficial inguinal nodes", "Para-aortic / retroperitoneal nodes", "Axillary nodes", "Popliteal nodes"],
                    "answerIndex": 1,
                    "rationale": "Because testes descend from the retroperitoneum, their primary drainage follows the gonadal vessels directly to **para-aortic nodes** (right: interaortocaval; left: para-aortic). *Scrotal skin* drains to inguinal nodes!"
                },
                {
                    "id": "v12-uro-l01",
                    "type": "loadout",
                    "prompt": "Match each **testicular germ cell tumor** to its **signature marker / pearl**.",
                    "slots": [
                        {"key": "sem", "label": "Pure Seminoma", "options": ["AFP ALWAYS normal (radiosensitive)", "↑↑AFP + Schiller-Duval bodies", "↑↑β-hCG + early lung mets"]},
                        {"key": "ys", "label": "Yolk Sac Tumor", "options": ["AFP ALWAYS normal (radiosensitive)", "↑↑AFP + Schiller-Duval bodies", "↑↑β-hCG + early lung mets"]},
                        {"key": "ch", "label": "Choriocarcinoma", "options": ["AFP ALWAYS normal (radiosensitive)", "↑↑AFP + Schiller-Duval bodies", "↑↑β-hCG + early lung mets"]}
                    ],
                    "answerMap": {
                        "sem": "AFP ALWAYS normal (radiosensitive)",
                        "ys": "↑↑AFP + Schiller-Duval bodies",
                        "ch": "↑↑β-hCG + early lung mets"
                    },
                    "rationale": "Key exam triad: **Seminoma** (AFP normal), **Yolk sac** (↑↑AFP, #1 pediatric), **Choriocarcinoma** (↑↑β-hCG, hematogenous cannonball lung mets)."
                },
                {
                    "id": "v12-uro-f01",
                    "type": "flashcard",
                    "front": "**Stauffer Syndrome** & **RCC Classic Triad**?",
                    "back": "**Classic triad (~10%):** gross hematuria + flank pain + palpable mass.\n**Stauffer syndrome:** **non-metastatic hepatic dysfunction** (↑ALP, ↑PT, normal imaging) as a paraneoplastic syndrome of **RCC** — resolves after nephrectomy!"
                },
                {
                    "id": "v12-uro-v01",
                    "type": "viva",
                    "prompt": "Oral Viva: **62M smoker with painless frank hematuria**.",
                    "stages": [
                        {"q": "First presumption & mandatory 2-test workup?", "a": "**Urothelial malignancy** (bladder/upper tract) until proven otherwise → **CT Urography** (upper tracts + bladder) + **Flexible/Rigid Cystoscopy** (+ urine cytology)."},
                        {"q": "What if pathology shows **muscle invasion (T2)**?", "a": "**Neoadjuvant cisplatin-based chemotherapy + Radical Cystectomy** (ileal conduit or neobladder) — TURBT alone is inadequate!"},
                        {"q": "In India, when does **Squamous Cell Carcinoma** of the bladder occur?", "a": "Chronic **irritation**: *Schistosoma haematobium*, long-term indwelling catheters, **bladder stones**, or chronic UTIs."}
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
