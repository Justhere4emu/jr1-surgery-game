#!/usr/bin/env python3
"""
Wire Wave A (34 visually verified real medical images + 28 new Spotters + module briefing attachments)
and Wave E (23 oEmbed-verified direct YouTube embeds -> 31 total videos!).
Cleans up temporary candidate folders afterward.
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(r"C:\JR1Temp\jr1-surgery-game")
PUB = ROOT / "public"
IMG = PUB / "images"
DATA = PUB / "data"

# Load manifests
m_a1 = {x["slug"]: x for x in json.loads((ROOT / "scripts/wave_a_candidates/manifest.json").read_text(encoding="utf-8"))}
m_a2 = {x["slug"]: x for x in json.loads((ROOT / "scripts/wave_a2_candidates/manifest.json").read_text(encoding="utf-8"))}
m_wk = {x["slug"]: x for x in json.loads((ROOT / "scripts/wiki_wave_a/manifest.json").read_text(encoding="utf-8"))}
ALL_M = {**m_a1, **m_a2, **m_wk}

# (source_slug, final_filename_without_ext, alt_override)
KEEP = [
    ("rad_pneumonia_cxr", "cxr_lobar_pneumonia", "Upright CXR showing right middle/lower zone lobar consolidation (red arrow)"),
    ("rad_cecal_volvulus", "axr_cecal_volvulus", "Abdominal radiograph showing cecal volvulus (massive kidney-shaped loop)"),
    ("rad_pneumomediastinum", "cxr_pneumomediastinum", "CXR showing bilateral pneumothorax and pneumomediastinum (arrows)"),
    ("rad_femur_shaft_fx", "xr_femur_im_nail", "Radiograph/model demonstrating interlocking intramedullary femoral nail fixation"),
    ("ecg_afib", "ecg_preexcited_afib", "12-lead ECG showing pre-excited atrial fibrillation (WPW: fast, broad, irregular)"),
    ("ecg_svt", "ecg_svt_strip", "Lead II ECG strip demonstrating regular narrow-complex SVT"),
    ("ct_sah", "diag_head_hemorrhage_layers", "Diagram of intracranial & extracranial hemorrhage layers (epidural, subdural, subarachnoid, cephalohematoma, subgaleal, caput)"),
    ("clin_gallstones", "spec_giant_gallstone", "Surgical specimen of excised giant pigmented gallstone"),
    ("wiki_pulm_edema", "cxr_pulmonary_edema", "Sitting CXR demonstrating acute pulmonary edema / bilateral alveolar congestion"),
    ("wiki_hemothorax", "cxr_left_hemothorax", "CXR demonstrating large left hemothorax with opacified hemithorax"),
    ("wiki_subcut_emphysema", "ct_subcut_emphysema", "Axial CT demonstrating subcutaneous emphysema tracking in abdominal wall (arrows)"),
    ("wiki_flail_chest", "ct_flail_chest_3d", "3D CT chest reconstruction demonstrating multiple contiguous rib fractures (flail chest, arrows)"),
    ("wiki_achalasia", "cxr_achalasia_megaesophagus", "CXR showing dilated megaesophagus with air-fluid level in achalasia (arrows)"),
    ("wiki_colles_fx", "xr_colles_fracture", "AP & lateral wrist X-ray demonstrating distal radius (Colles') fracture with dorsal angulation"),
    ("wiki_hip_fx", "xr_femoral_neck_fx", "Hip X-ray demonstrating acute femoral neck fracture (arrow)"),
    ("wiki_pelvic_fx", "xr_pelvic_diastasis", "AP pelvis radiograph showing open-book pubic symphysis diastasis (arrow)"),
    ("wiki_aaa_ct", "cta_aaa_3d", "3D CT angiogram demonstrating infrarenal abdominal aortic aneurysm (AAA, arrows)"),
    ("wiki_sah_ct", "ct_sah_basal", "NCCT head showing acute subarachnoid hemorrhage in basal cisterns (arrow)"),
    ("wiki_liver_abscess", "ct_liver_abscess", "Contrast CT showing large multiloculated pyogenic liver abscess (arrow)"),
    ("wiki_splenic_injury", "spec_splenic_rupture", "Gross surgical specimen of traumatic splenic rupture/laceration"),
    ("wiki_diverticulitis", "spec_sigmoid_diverticula", "Gross surgical specimen of sigmoid colon diverticulosis"),
    ("wiki_pneumatosis", "spec_nec_bowel", "Gross surgical pathology of necrotizing enterocolitis / ischemic bowel"),
    ("wiki_hydronephrosis", "usg_hydronephrosis", "Renal ultrasound demonstrating moderate-severe hydronephrosis"),
    ("wiki_gallstone", "diag_choledocholithiasis", "Illustration of gallstone obstructing the common bile duct / ampulla"),
    ("wiki_ascites", "clin_ascites_abdomen", "Clinical photograph of tense abdominal distension due to ascites"),
    ("wiki_dvt", "clin_dvt_swelling", "Clinical photograph showing unilateral right lower-limb swelling in DVT (arrow)"),
    ("wiki_vfib_ecg", "ecg_vfib", "12-lead ECG demonstrating chaotic ventricular fibrillation (shockable arrest rhythm)"),
    ("wiki_avblock_ecg", "ecg_complete_av_block", "12-lead ECG showing complete (3rd-degree) AV heart block with AV dissociation"),
    ("wiki_long_qt", "diag_long_qt", "ECG teaching diagram showing prolonged QTc (>480 ms)"),
    ("wiki_bcc", "derm_superficial_bcc", "Clinical photo of superficial basal cell carcinoma (BCC)"),
    ("wiki_scc", "path_scc_histology", "Histopathology of squamous cell carcinoma (intercellular bridges & keratinization)"),
    ("wiki_melanoma_clin", "derm_melanoma_abcde", "Clinical photograph of cutaneous malignant melanoma showing ABCDE asymmetry & color variation"),
    ("wiki_hemorrhoids", "diag_hemorrhoids", "Diagram comparing internal vs external hemorrhoids relative to pectinate line"),
    ("wiki_fournier", "clin_fournier_gangrene", "Clinical surgical photograph of Fournier's gangrene / necrotizing soft-tissue infection"),
    ("wiki_hypertrophic_scar", "derm_hypertrophic_scar", "Clinical photo of hypertrophic scars confined within original wound margins"),
]

media_by_slug: dict[str, dict] = {}
copied = 0
for src_slug, dst_stem, alt in KEEP:
    entry = ALL_M.get(src_slug)
    if not entry:
        print(f"[MISS-META] {src_slug}")
        continue
    src_p = Path(entry["local_path"])
    if not src_p.is_file():
        print(f"[MISS-FILE] {src_p}")
        continue
    dst_p = IMG / f"{dst_stem}.webp"
    shutil.copy2(src_p, dst_p)
    copied += 1
    media_by_slug[dst_stem] = {
        "src": f"./images/{dst_stem}.webp",
        "alt": alt,
        "sourceName": entry["sourceName"],
        "license": entry["license"],
        "attributionUrl": entry["attributionUrl"],
        "preserveUncropped": True,
    }
print(f"[OK] Copied {copied} visually verified real images -> public/images/")

# 2. Build Wave A Spotters + Clinical Atlas Pack
def sp(did, cat, stem, prompt, opts, ans, finding, rationale):
    return {
        "id": did,
        "type": "spotter",
        "category": cat,
        "prompt": prompt,
        "media": media_by_slug[stem],
        "options": opts,
        "answerIndex": ans,
        "findingTitle": finding,
        "rationale": rationale,
    }

WAVE_A_SPOTTERS = [
    sp("spot-w2-pneumonia", "Radiology", "cxr_lobar_pneumonia", "Post-op febrile patient with productive cough and tachypnea. CXR shows:", ["Right middle/lower zone lobar consolidation", "Tension pneumothorax", "Normal CXR", "Pneumoperitoneum"], 0, "Lobar Pneumonia / Consolidation", "Classic airspace opacity with air bronchograms — in post-op fever think 'Wind' (POD 1–2 atelectasis/pneumonia)."),
    sp("spot-w2-cecal-volvulus", "Radiology", "axr_cecal_volvulus", "Acute distension with bilious vomiting. Massive gas-filled loop sweeping toward the LUQ/epigastrium:", ["Cecal volvulus", "Simple constipation", "Renal stone", "Free air only"], 0, "Cecal Volvulus (Kidney-Bean Sign)", "Unlike sigmoid volvulus (points RUQ), **cecal volvulus points LUQ/epigastrium** and typically requires **operative right hemicolectomy** (endoscopic decompression rarely succeeds!)."),
    sp("spot-w2-pneumomed", "Radiology", "cxr_pneumomediastinum", "Blunt chest trauma CXR showing radiolucent streaks along the heart border/neck AND bilateral lung edge collapse:", ["Bilateral pneumothorax + pneumomediastinum", "Cardiomegaly alone", "Pleural effusion", "Normal thymus"], 0, "Bilateral PTX + Pneumomediastinum", "Always rule out **tracheobronchial injury or esophageal rupture (Boerhaave)** when pneumomediastinum follows trauma or vomiting!"),
    sp("spot-w2-im-nail", "Radiology", "xr_femur_im_nail", "Identify this standard definitive orthopedic fixation implant for an adult mid-shaft femur fracture:", ["Interlocking intramedullary (IM) femoral nail", "Dynamic hip screw alone", "External pin fixator", "Kirschner wire"], 0, "Interlocking Intramedullary (IM) Nail", "Gold standard for adult diaphyseal femur fractures — allows early mobilization. Watch for **fat embolism syndrome** (dyspnea, petechiae, confusion 24–72h post-injury)!"),
    sp("spot-w2-wpw-afib", "ECG", "ecg_preexcited_afib", "HR ~220 bpm, **Fast, Broad, Irregular (FBI)** ECG! Which medication is **CONTRAINDICATED / LETHAL** here?", ["Electrical cardioversion if unstable", "IV Amiodarone / Procainamide", "IV AV nodal blockers (Adenosine, Verapamil, Diltiazem, Digoxin, Beta-blocker)", "Continuous monitoring"], 2, "Pre-Excited Atrial Fibrillation (WPW)", "AV nodal blockers force ALL impulses down the accessory bypass tract → accelerates straight into **ventricular fibrillation!** Use **synchronized cardioversion** (or IV procainamide if stable)."),
    sp("spot-w2-svt", "ECG", "ecg_svt_strip", "Stable 28F with sudden palpitations (HR 180, regular narrow QRS, no clear P waves). First-line vagal/drug therapy?", ["Modified Valsalva maneuver → IV rapid-push Adenosine", "Synchronized shock at 200J immediately", "IV atropine", "Oral calcium alone"], 0, "Regular Narrow-Complex SVT", "Hemodynamically stable SVT: **Modified Valsalva** first → rapid-push **Adenosine** (6 mg → 12 mg). Unstable → immediate synchronized cardioversion!"),
    sp("spot-w2-pulm-edema", "Radiology", "cxr_pulmonary_edema", "Elderly post-op patient after aggressive fluid boluses develops pink frothy sputum and SpO2 84%. Read the CXR:", ["Acute pulmonary edema / fluid overload", "Tension pneumothorax", "Pneumoperitoneum", "Isolated apical TB"], 0, "Acute Pulmonary Edema (Volume Overload)", "Sit upright, O2/NIV (CPAP/BiPAP), IV loop diuretic + nitrates if normotensive/hypertensive, and stop excess crystalloids!"),
    sp("spot-w2-hemothorax", "Radiology", "cxr_left_hemothorax", "Stab wound to left chest with dullness to percussion, hypotension, and this CXR. Immediate surgical procedure?", ["Large-bore chest tube (28–32 Fr ICD) + resuscitate", "Needle decompression only at 2nd ICS", "Send home on oral NSAIDs", "Elective MRI next week"], 0, "Massive Left Hemothorax", "Watch ICD output: **≥1,500 mL immediately OR >200 mL/hr for 2–4 hrs** = indication for **emergency thoracotomy**!"),
    sp("spot-w2-subcut-emph", "CT", "ct_subcut_emphysema", "Axial CT demonstrates air tracking extensively within the anterior/posterior subcutaneous tissue (arrows). What is the classic palpation feel?", ["Fluctuant boggy mass", "Crackling 'Rice Krispies' crepitus", "Pulsatile thrill", "Stony hard nodule"], 1, "Subcutaneous Emphysema", "Always hunt for the source: pneumothorax, tracheobronchial injury, esophageal perforation, or necrotizing soft-tissue infection (gas gangrene)!"),
    sp("spot-w2-flail-chest", "CT", "ct_flail_chest_3d", "High-speed RTA 3D CT showing fractures of ribs 3–9. What is the **#1 cause of hypoxia** in flail chest?", ["Paradoxical motion alone", "Underlying pulmonary contusion + severe splinting pain", "Isolated clavicle bruising", "Hypocalcemia"], 1, "Flail Chest / Multiple Rib Fractures", "≥3 contiguous ribs broken in ≥2 places. Cornerstone therapy: **multimodal analgesia (epidural/nerve block) + pulmonary toilet + judicious fluids** (avoid drowning contused lungs!)."),
    sp("spot-w2-achalasia", "Radiology", "cxr_achalasia_megaesophagus", "Long-standing dysphagia to both **solids AND liquids** with regurgitation. Notice the widened mediastinum with air-fluid level:", ["Achalasia (megaesophagus)", "Peptic stricture only", "Tension pneumothorax", "Right middle lobe collapse"], 0, "Megaesophagus (Achalasia Cardia)", "Confirm with **high-resolution esophageal manometry (HRM)** and endoscopy (rule out pseudoachalasia / GEJ cancer!)."),
    sp("spot-w2-colles", "Radiology", "xr_colles_fracture", "FOOSH injury in a 68F with 'dinner-fork' wrist deformity. Identify this fracture:", ["Colles' fracture (extra-articular distal radius, dorsal angulation)", "Smith's fracture (volar angulation)", "Scaphoid waist fracture", "Bennet's thumb fracture"], 0, "Colles' Fracture (Dorsal Displacement)", "Check **median nerve** (carpal tunnel) sensation and radial artery pulse BEFORE and AFTER closed reduction & below-elbow cast!"),
    sp("spot-w2-hip-fx", "Radiology", "xr_femoral_neck_fx", "Elderly female fell; leg is shortened and externally rotated. X-ray shows:", ["Femoral neck fracture (high AVN risk if displaced!)", "Anterior hip dislocation", "Isolated pubic ramus bruise", "Normal hip"], 0, "Intracapsular Femoral Neck Fracture", "Displaced fracture in elderly disrupts retinacular vessels → high avascular necrosis (AVN) risk → **hemiarthroplasty or total hip arthroplasty** (early surgery <24–48h!)."),
    sp("spot-w2-pelvis-fx", "Radiology", "xr_pelvic_diastasis", "High-energy RTA with hypotension and this AP pelvis X-ray showing wide pubic symphysis separation. Immediate bedside maneuver?", ["Log-roll violently every 2 minutes", "Apply pelvic binder centered over the **greater trochanters**", "Insert blind urethral Foley even with blood at meatus", "Spring the pelvis repeatedly"], 1, "Open-Book Pelvic Fracture (Pubic Diastasis)", "Center the pelvic binder over the **GREATER TROCHANTERS** (NOT iliac crests!) to close pelvic volume and tamponade venous hemorrhage!"),
    sp("spot-w2-aaa", "CT", "cta_aaa_3d", "72M smoker with sudden tearing back pain, hypotension & pulsatile abdominal mass. 3D CTA shows:", ["Infrarenal Abdominal Aortic Aneurysm (AAA)", "Horseshoe kidney", "Sigmoid volvulus", "Psoas abscess"], 0, "Abdominal Aortic Aneurysm (AAA)", "Elective repair threshold: **≥5.5 cm (men)**, **≥5.0 cm (women)**, or rapid growth (>0.5 cm/6 mo). Ruptured → **permissive hypotension** + rush to OT/EVAR!"),
    sp("spot-w2-sah", "CT", "ct_sah_basal", "Sudden 'worst thunderclap headache of my life' with neck stiffness. NCCT head shows bright blood in the basal cisterns:", ["Subarachnoid hemorrhage (SAH)", "Epidural hematoma", "Chronic subdural hygroma", "Normal scan"], 0, "Acute Subarachnoid Hemorrhage (SAH)", "Stabilize BP, start **oral nimodipine** (prevents delayed cerebral ischemia/vasospasm!), urgent neurosurgery/endovascular consult for ruptured aneurysm."),
    sp("spot-w2-liver-abscess", "CT", "ct_liver_abscess", "High spiking fevers, RUQ pain & leukocytosis. Contrast CT shows large hypodense septated liver lesion:", ["Pyogenic / amoebic liver abscess", "Simple biliary cyst", "Focal nodular hyperplasia", "Pneumoperitoneum"], 0, "Large Multiloculated Hepatic Abscess", "IV broad-spectrum antibiotics (cover *E. histolytica* too if endemic!) + **image-guided percutaneous drainage**!"),
    sp("spot-w2-spleen", "Clinical Photo", "spec_splenic_rupture", "Left lower rib trauma + left shoulder tip pain (**Kehr's sign**) + shock. Gross specimen shows:", ["Grade IV/V splenic rupture (laceration/avulsion)", "Liver abscess", "Normal kidney", "Staghorn calculus"], 0, "Traumatic Splenic Rupture", "Unstable → emergency **splenectomy** (vaccinate post-op against **encapsulated organisms**: Pneumococcus, Meningococcus, *H. influenzae* type b!)."),
    sp("spot-w2-diverticula", "Clinical Photo", "spec_sigmoid_diverticula", "Resected left colon specimen showing multiple mucosal outpouchings (pseudodiverticula). Most common site?", ["Sigmoid colon (high intraluminal pressure)", "Cecum only", "Duodenum", "Stomach"], 0, "Sigmoid Colonic Diverticulosis", "Most common site of acute diverticulitis = sigmoid (LLQ pain). Hinchey I–II: antibiotics ± drainage; III–IV: surgery (Hartmann's or washout/resection)."),
    sp("spot-w2-hydro", "USG", "usg_hydronephrosis", "Acute flank pain radiating to groin with hematuria and fever. Renal ultrasound demonstrates dilated anechoic collecting system:", ["Hydronephrosis (obstructed infected kidney = EMERGENCY!)", "Normal renal cortex", "Gallstones", "Free pelvic fluid"], 0, "Hydronephrosis on Renal USG", "**Obstructed + infected** kidney (pyonephrosis/sepsis) = urologic emergency → urgent **decompressive ureteric stent or percutaneous nephrostomy (PCN)** + IV antibiotics!"),
    sp("spot-w2-ascites", "Clinical Photo", "clin_ascites_abdomen", "Shifting dullness & fluid thrill present. When performing **diagnostic paracentesis** in new-onset ascites, which lab index distinguishes portal HTN from malignancy/TB?", ["Serum-Ascites Albumin Gradient (SAAG ≥1.1 g/dL = portal HTN)", "Serum amylase only", "ESR alone", "Serum calcium"], 0, "Tense Abdominal Ascites (SAAG Rule)", "**SAAG ≥1.1 g/dL** = portal hypertension (cirrhosis, CHF, Budd-Chiari). Always send cell count (**PMN ≥250/mm³ = SBP!**), culture, albumin & protein."),
    sp("spot-w2-dvt", "Clinical Photo", "clin_dvt_swelling", "POD-6 pelvic surgery patient with unilateral right calf swelling, warmth & tenderness. Best initial **confirmatory** test?", ["Compression venous duplex ultrasound", "Serum amylase", "Plain calf X-ray", "Colonoscopy"], 0, "Deep Vein Thrombosis (DVT)", "Calculate **Wells score** first; moderate/high probability → compression duplex USG + therapeutic anticoagulation (watch for **PE**!)."),
    sp("spot-w2-vfib", "ECG", "ecg_vfib", "Unresponsive patient, NO pulse, chaotic irregular wavy baseline on monitor. Immediate FIRST action?", ["Give 500 mL saline slowly", "Start CPR & **IMMEDIATE unsynchronized defibrillation**", "Order 2D Echo", "Wait for lab K+"], 1, "Ventricular Fibrillation (VF — Shockable!)", "High-quality CPR + **immediate shock** (biphasic 120–200J) + epinephrine/amiodarone per ACLS! Every minute without defibrillation drops survival ~7–10%."),
    sp("spot-w2-avblock", "ECG", "ecg_complete_av_block", "Syncope, HR 34 bpm, independent marching P waves & wide escape QRS (**AV dissociation**). Definitive acute management?", ["Oral beta-blocker", "Atropine bridge → **transcutaneous/transvenous pacing**", "Discharge home", "Adrenaline nebulizer"], 1, "Complete (3rd-Degree) AV Heart Block", "Complete dissociation between atria & ventricles — atropine often fails in infranodal block, so **prepare pacing pads IMMEDIATELY**!"),
    sp("spot-w2-bcc", "Derm", "derm_superficial_bcc", "Sun-exposed trunk patch with shiny rolled pearly edge and slow growth. Diagnosis & key behavior?", ["Basal cell carcinoma (locally invasive, rarely metastasizes)", "Benign mole", "Herpes zoster", "Lipoma"], 0, "Basal Cell Carcinoma (BCC)", "Most common skin cancer; locally destructive ('rodent ulcer') with <0.1% metastasis. Complete surgical excision with clear margin."),
    sp("spot-w2-scc-path", "Derm", "path_scc_histology", "Biopsy of an ulcerated chronic burn-scar lesion (Marjolin's ulcer) shows **intercellular bridges + keratin pearls**. Diagnosis?", ["Squamous cell carcinoma (SCC)", "Melanoma", "Basal cell carcinoma", "Liposarcoma"], 0, "Squamous Cell Carcinoma (Histopathology)", "Chronic non-healing ulcers/burn scars transforming into SCC (**Marjolin's ulcer**) carry **high metastatic potential** — always biopsy suspicious chronic ulcers!"),
    sp("spot-w2-melanoma", "Derm", "derm_melanoma_abcde", "Pigmented skin lesion showing Asymmetry, irregular Borders, variegated Colors, >6 mm Diameter. Best initial diagnostic biopsy?", ["Shave off only the top layer", "Full-thickness **excisional biopsy** with narrow (1–2 mm) margin", "Cryotherapy without biopsy", "Reassure for 5 years"], 1, "Cutaneous Malignant Melanoma (ABCDE)", "Full-thickness excisional biopsy preserves **Breslow depth** (single best prognostic factor guiding WLE margin & SLNB!)."),
    sp("spot-w2-fournier", "Clinical Photo", "clin_fournier_gangrene", "Diabetic male with fever, tachycardia & rapidly spreading necrotic perineal/scrotal infection. Cornerstone emergency therapy?", ["Oral antibiotics and hot packs at home", "Resuscitation + broad-spectrum IV antibiotics + **immediate radical surgical debridement**", "Wait 48h for MRI", "Topical steroid cream"], 1, "Fournier's Gangrene (Necrotizing Fasciitis)", "Polymicrobial surgical emergency with extreme mortality if delayed — **time to first OT debridement saves lives!**"),
    sp("spot-w2-hypertrophic", "Derm", "derm_hypertrophic_scar", "Raised erythematous post-injury scars **strictly confined within the original wound boundaries**. Contrast with keloid:", ["Hypertrophic scar (stays inside borders, may regress)", "Keloid (invades beyond borders, never regresses)", "Basal cell carcinoma", "Melanoma"], 0, "Hypertrophic Scar vs Keloid", "Classic surgical distinction: **Hypertrophic** stays *within* borders (appears early, improves over time); **Keloid** spills *beyond* borders (earlobe/sternum/deltoid, recurs after excision alone)."),
    sp("spot-w2-hemorrhoids", "Diagrams", "diag_hemorrhoids", "Which anatomical line divides **painless visceral internal hemorrhoids** from **painful somatic external hemorrhoids**?", ["Pectinate (dentate) line", "Linea alba", "White line of Toldt", "Arcuate line"], 0, "Internal vs External Hemorrhoids", "Above pectinate line = endoderm (autonomic, **painless** bleeding); below pectinate line = ectoderm (pudendal somatic pain → thrombosed external hemorrhoid is exquisitely painful!)."),
]

atlas_pack = {
    "schemaVersion": "1.0",
    "packId": "pack_new_atlas_wave_a",
    "packVersion": "1.0.0",
    "title": "Wave A Diagnostic Atlas — Radiology, CT, USG, ECG, Derm & Pathology",
    "priority": "P6",
    "origin": "new",
    "modules": [
        {
            "id": "mod-new-wave-a-atlas",
            "title": "Wave A Master Spotter Atlas (30 Real Scans & Photos)",
            "subject": "Radiology, CT, USG, ECG, Derm & Gross Pathology",
            "wing": "Spotters & OT",
            "priority": "P6",
            "origin": "new",
            "estMinutes": 35,
            "briefing": [
                {
                    "id": "wave-a-b01",
                    "title": "Intracranial vs Extracranial Hemorrhage Layers & Biliary/Anorectal Classics",
                    "body": "Review these high-yield visual references before diving into the **30 real-case diagnostic spotters** covering **Chest/Abdomen/Ortho X-rays, CTs, Ultrasound, Emergency ECGs (WPW-AFib, SVT, VF, 3rd° AV block), Derm (BCC, SCC histology, Melanoma, Hypertrophic scar), and Gross Surgical Pathology**.",
                    "media": [
                        media_by_slug["diag_head_hemorrhage_layers"],
                        media_by_slug["spec_giant_gallstone"],
                        media_by_slug["diag_choledocholithiasis"],
                        media_by_slug["diag_long_qt"],
                    ],
                    "sources": [{"citation": "Wikimedia Commons Physician-Curated CC Medical Atlas", "badge": "Atlas", "verified": True}],
                }
            ],
            "cases": [],
            "drills": WAVE_A_SPOTTERS,
            "cheatCard": [
                "Cecal volvulus points LUQ/epigastrium; Sigmoid volvulus points RUQ.",
                "WPW + AFib (FBI: Fast, Broad, Irregular) → NO AV nodal blockers! Cardiovert!",
                "Pelvic binder goes over the **GREATER TROCHANTERS** (not iliac crests).",
                "Fournier's gangrene → immediate radical OT debridement (never delay!).",
            ],
        }
    ],
}
(DATA / "new" / "pack_new_atlas_wave_a.json").write_text(
    json.dumps(atlas_pack, indent=2, ensure_ascii=False), encoding="utf-8"
)

# Register pack_new_atlas_wave_a in public/data/new/registry.json
reg_p = DATA / "new" / "registry.json"
reg = json.loads(reg_p.read_text(encoding="utf-8"))
if not any(p["packId"] == "pack_new_atlas_wave_a" for p in reg["packs"]):
    reg["packs"].append({
        "packId": "pack_new_atlas_wave_a",
        "title": "Wave A Diagnostic Atlas (30 Real Scans)",
        "priority": "P6",
        "path": "./data/new/pack_new_atlas_wave_a.json",
        "origin": "new",
        "expectedModules": 1,
        "summary": "30 visually verified CXR, AXR, Ortho XR, CT, USG, ECG, Derm & Gross Pathology spotters.",
    })
    reg_p.write_text(json.dumps(reg, indent=2, ensure_ascii=False), encoding="utf-8")

# 3. Append Wave E (23 oEmbed-verified YouTube videos) -> videos.json (8 -> 31!)
wave_e = json.loads((ROOT / "scripts/wave_e_verified.json").read_text(encoding="utf-8"))
vp = DATA / "new" / "videos.json"
vdata = json.loads(vp.read_text(encoding="utf-8"))
seen_vids = {v["id"] for v in vdata["videos"]}
seen_yt = {v.get("youtubeId") for v in vdata["videos"]}
added_v = 0
for wv in wave_e:
    if wv["id"] in seen_vids or wv["youtubeId"] in seen_yt:
        continue
    vdata["videos"].append({
        "id": wv["id"],
        "title": wv["label"],
        "category": wv["category"],
        "wing": wv["wing"],
        "sourceName": f"{wv['author']} (YouTube Embedded)",
        "licenseNote": f"Verified via YouTube oEmbed — \"{wv['ytTitle']}\".",
        "accessType": "youtube",
        "youtubeId": wv["youtubeId"],
        "durationLabel": "Embedded",
        "moduleIds": wv["moduleIds"],
        "chapters": [],
        "storyboard": [],
    })
    added_v += 1
vp.write_text(json.dumps(vdata, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"[OK] Added {added_v} verified YouTube embeds (total videos = {len(vdata['videos'])})")

# 4. Attach key Wave A images directly onto matching NEW Core Surgery modules
cp = DATA / "new" / "pack_new_core_surgery.json"
cdata = json.loads(cp.read_text(encoding="utf-8"))
attach_new = {
    "mod-new-upper-gi": ["cxr_achalasia_megaesophagus"],
    "mod-new-colorectal": ["spec_sigmoid_diverticula", "diag_hemorrhoids"],
    "mod-new-hpb-vascular": ["ct_liver_abscess", "clin_dvt_swelling", "cta_aaa_3d"],
}
for mod in cdata.get("modules", []):
    if mod["id"] in attach_new and mod.get("briefing"):
        b0 = mod["briefing"][0]
        b0.setdefault("media", [])
        exs = {m.get("src") for m in b0["media"]}
        for st in attach_new[mod["id"]]:
            if media_by_slug[st]["src"] not in exs:
                b0["media"].append(media_by_slug[st])
cp.write_text(json.dumps(cdata, indent=2, ensure_ascii=False), encoding="utf-8")

# 5. Clean up temp candidate dirs
for d in ("wave_a_candidates", "wave_a2_candidates", "wiki_wave_a"):
    shutil.rmtree(ROOT / "scripts" / d, ignore_errors=True)
print("[OK] Cleaned up temporary candidate directories!")
