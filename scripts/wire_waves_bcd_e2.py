#!/usr/bin/env python3
"""Wire visually verified Waves B, C, D (54 real images, 10 new instruments,
48 new spotters + teaching briefings) and Wave E2 (14 oEmbed YouTube embeds)."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(r"C:\JR1Temp\jr1-surgery-game")
PUB = ROOT / "public"
IMG = PUB / "images"
DATA = PUB / "data"
CAND = ROOT / "scripts" / "waves_bcd_candidates"

manifest = {x["slug"]: x for x in json.loads((CAND / "manifest.json").read_text(encoding="utf-8"))}

# Curated KEEP list after visual inspection of all 5 contact sheets
# (src_slug, dst_stem, honest_alt)
KEEP = [
    # --- WAVE B ---
    ("wb_gynecomastia", "clin_gynecomastia", "Clinical photograph of bilateral gynecomastia"),
    ("wb_graves_eye", "clin_graves_orbitopathy", "Proptosis and upper lid retraction in Graves' orbitopathy"),
    ("wb_thyroglossal", "clin_thyroglossal_cyst", "Midline neck swelling: thyroglossal duct cyst"),
    ("wb_branchial_cyst", "rad_branchial_fistulogram", "Bilateral branchial cleft sinus fistulogram radiographs"),
    ("wb_lipoma", "clin_lipoma", "Benign subcutaneous lipoma"),
    ("wb_ganglion", "clin_ganglion_cyst", "Dorsal wrist ganglion cyst (arrow)"),
    ("wb_dupuytren", "clin_dupuytren", "Dupuytren's contracture affecting palmar fascia and digits"),
    ("wb_pilonidal", "clin_pilonidal_abscess", "Sacrococcygeal pilonidal abscess/sinus"),
    ("wb_hydrocele", "usg_hydrocele", "Scrotal ultrasound demonstrating large anechoic hydrocele surrounding testis"),
    ("wb_paraphimosis", "clin_paraphimosis", "Paraphimosis: trapped edematous foreskin proximal to glans (arrow)"),
    ("wb_arterial_ulcer", "derm_arterial_ulcer", "Punched-out arterial ischemic leg ulcer"),
    ("wb_cellulitis", "derm_cellulitis", "Acute ill-defined erythematous lower-limb cellulitis"),
    ("wb_erysipelas", "derm_erysipelas", "Well-demarcated raised facial erythema of erysipelas"),
    ("wb_herpes_zoster", "derm_herpes_zoster", "Dermatomal vesicular eruption of herpes zoster (shingles) on neck"),
    ("wb_pressure_ulcer", "derm_pressure_ulcer_s4", "Stage 4 sacral pressure (decubitus) ulcer"),
    ("wb_paronychia", "derm_paronychia", "Acute suppurative paronychia with periungual abscess"),
    ("wb_spider_angioma", "derm_spider_angioma", "Spider angioma (stigmata of chronic liver disease)"),
    ("wb_caput_medusae", "ct_caput_medusae", "Axial CT demonstrating recanalized paraumbilical vein / caput medusae (portal HTN)"),
    ("wb_grey_turner", "clin_grey_turner", "Grey Turner's flank ecchymosis in acute hemorrhagic pancreatitis"),
    ("wb_cullen_sign", "clin_cullen_sign", "Cullen's periumbilical ecchymosis in retroperitoneal hemorrhage"),
    ("wb_jaundice", "clin_jaundice_icterus", "Clinical scleral icterus and facial jaundice"),
    ("wb_lymphoedema", "clin_lymphedema", "Asymmetric lower-limb chronic lymphedema"),
    ("wb_ingrown_nail", "derm_ingrown_toenail", "Ingrown hallux toenail (onychocryptosis)"),
    ("wb_sebaceous_cyst", "derm_epidermoid_cyst", "Inflamed epidermoid (sebaceous) inclusion cyst on neck"),
    # --- WAVE C (Instruments & OT Equipment) ---
    ("wc_surgical_stapler", "clin_craniotomy_staples", "Linear row of surgical skin staples closing a scalp incision"),
    ("wc_electrosurgery", "inst_electrocautery", "Intraoperative monopolar electrosurgery / cautery pencil in use"),
    ("wc_yankauer", "inst_yankauer_suction", "Rigid Yankauer surgical suction tip and tubing"),
    ("wc_jp_drain", "inst_jp_drain", "Jackson-Pratt (JP) closed-suction surgical drain bulb & perforated tubing"),
    ("wc_guedel", "inst_guedel_airways", "Color-coded Guedel oropharyngeal airways (multiple sizes)"),
    ("wc_npa", "inst_npa_airway", "Nasopharyngeal airway (NPA) with flared flange"),
    ("wc_lma", "inst_lma_airway", "Laryngeal mask airway (LMA) supraglottic device"),
    ("wc_tourniquet", "inst_tourniquet_cat", "Windlass arterial tourniquet (CAT) demonstration on thigh"),
    ("wc_anoscope", "inst_anoscope_set", "Comparison diagram of anoscope, proctoscope, and rectoscope"),
    ("wc_speculum", "inst_bivalve_speculum", "Disposable bivalve speculum"),
    ("wc_surgical_drape", "inst_kocher_pair", "Pair of toothed Kocher hemostatic clamps"),
    ("wc_central_line", "diag_cvc_diagram", "Diagram of non-tunneled central venous catheter (CVC) placement"),
    # --- WAVE D (Micro, Path, Endo, ECG) ---
    ("wd_malaria_smear", "micro_falciparum_smear", "Peripheral blood smear showing Plasmodium falciparum gametocytes and rings"),
    ("wd_filariasis", "micro_filariasis_smear", "CDC blood smear demonstrating Wuchereria bancrofti microfilaria"),
    ("wd_hydatid_scolex", "micro_hydatid_scolex", "Microscopy of Echinococcus granulosus protoscolex (hydatid disease)"),
    ("wd_amoebic_abscess", "spec_amoebic_liver_abscess", "Gross liver pathology demonstrating large amoebic liver abscess"),
    ("wd_uc", "endo_ulcerative_colitis", "Endoscopic view of ulcerative colitis showing mucosal granularity and friability"),
    ("wd_meckel", "diag_meckel_diverticulum", "Anatomical illustration of Meckel's diverticulum on antimesenteric ileum"),
    ("wd_esoph_varices", "endo_esophageal_varices", "Endoscopic view of dilated esophageal varices"),
    ("wd_ptc_histology", "path_ptc_cytopathology", "Cytopathology panel of papillary thyroid carcinoma (grooves, clearing, psammoma bodies, pseudoinclusions)"),
    ("wd_reed_sternberg", "path_reed_sternberg", "Binucleated Reed-Sternberg cell in Hodgkin lymphoma"),
    ("wd_tb_granuloma", "path_tb_caseating_granuloma", "Histopathology of tuberculous lymph node showing caseating granuloma"),
    ("wd_torsades", "ecg_torsades", "12-lead ECG demonstrating Torsades de Pointes (polymorphic VT)"),
    ("wd_sinus_brady", "ecg_sinus_bradycardia", "12-lead ECG demonstrating marked sinus bradycardia (43 bpm)"),
    ("wd_intussusception_gross", "ct_bowel_volvulus", "Axial abdominal CT showing mesenteric whirl sign / volvulus (arrow)"),
    ("wd_peutz_jeghers", "diag_peutz_jeghers", "Diagram of mucocutaneous macules and cancer risks in Peutz-Jeghers syndrome"),
    ("wd_virchow_node", "diag_cervical_lymph_nodes", "Gray's Anatomy cervical and supraclavicular lymph node drainage diagram"),
    ("wd_paget_breast", "clin_paget_breast", "Eczematous nipple-areola changes in Paget's disease of the breast"),
    ("wd_pleomorphic_ad", "path_pleomorphic_adenoma", "Cytopathology of pleomorphic adenoma (fibrillary stroma & myoepithelial cells)"),
    ("wd_cleft_lip", "clin_cleft_lip", "Clinical photograph of unilateral congenital cleft lip"),
]

media: dict[str, dict] = {}
copied = 0
for src_slug, dst_stem, alt in KEEP:
    entry = manifest.get(src_slug)
    if not entry:
        print(f"[MISS] {src_slug}")
        continue
    src_p = Path(entry["local_path"])
    if not src_p.is_file():
        continue
    shutil.copy2(src_p, IMG / f"{dst_stem}.webp")
    copied += 1
    media[dst_stem] = {
        "src": f"./images/{dst_stem}.webp",
        "alt": alt,
        "sourceName": entry["sourceName"],
        "license": entry["license"],
        "attributionUrl": entry["attributionUrl"],
        "preserveUncropped": True,
    }
print(f"[OK] Copied {copied} visually verified B/C/D images -> public/images/")

# 2. Append 10 new cards to instruments.json (23 -> 33!)
ip = DATA / "new" / "instruments.json"
idata = json.loads(ip.read_text(encoding="utf-8"))
seen_inst = {x["id"] for x in idata["instruments"]}
new_insts = [
    {
        "id": "inst-yankauer",
        "name": "Yankauer Suction Tip",
        "aka": "Rigid Tonsil / Oropharyngeal Suction",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Angled rigid plastic/metal tube with a **bulbous rounded tip** featuring multiple small side holes and a wide handle port.",
        "howToRemember": "'YANKAUER = YANK OUT SECRETIONS' — bulbous head prevents sucking delicate throat mucosa flat against the opening!",
        "primaryUse": "Rapid clearing of blood, vomit, and secretions from the oropharynx during airway rescue/RSI and pooling fluid during open surgery.",
        "vivaTrap": "Always keep a **working Yankauer at the head of the bed** before inducing anesthesia or performing rapid sequence intubation!",
        "media": media["inst_yankauer_suction"],
    },
    {
        "id": "inst-jp-drain",
        "name": "Jackson-Pratt (JP) Closed-Suction Drain",
        "aka": "Grenade / Bulb Active Drain",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Squeezable soft translucent **grenade-shaped bulb** with a cap plug attached to a flat perforated silicone drainage tube.",
        "howToRemember": "'SQUEEZE & CAP = ACTIVE NEGATIVE PRESSURE' — gently pulls fluid out via closed suction (low retrograde infection risk!).",
        "primaryUse": "Draining post-op fluid/hematoma/seroma (mastectomy, thyroidectomy, laparotomy, hernia flaps).",
        "vivaTrap": "Record exact **24-hour output & color** (milky = chyle leak! enteric/green = bowel/bile leak! bright red = active hemorrhage!). Remove once low serous output.",
        "media": media["inst_jp_drain"],
    },
    {
        "id": "inst-guedel",
        "name": "Guedel Oropharyngeal Airway (OPA)",
        "aka": "Color-Coded Bite-Block Airway",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Curved J-shaped rigid plastic airway with a **color-coded reinforced bite block** and flat flange that rests against the lips.",
        "howToRemember": "Sizing = **corner of mouth to angle of mandible (or earlobe)**. Insert inverted 180° → rotate in adults; straight with tongue depressor in children!",
        "primaryUse": "Preventing tongue fallback during bag-valve-mask ventilation in **unconscious patients lacking a gag reflex**.",
        "vivaTrap": "**Contraindicated in conscious/semi-conscious patients with intact gag reflex** (triggers vomiting & aspiration!) — use NPA instead!",
        "media": media["inst_guedel_airways"],
    },
    {
        "id": "inst-npa",
        "name": "Nasopharyngeal Airway (NPA)",
        "aka": "Nasal Trumpet",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Soft flexible curved rubber/PVC tube with a **beveled tip** and wide **flared flange** (preventing loss into the nostril).",
        "howToRemember": "'NPA = NO GAG PROBLEM' — tolerated in drowsy/semi-conscious patients (size = tip of nose to earlobe; insert perpendicular along nasal floor!).",
        "primaryUse": "Airway patency in semi-conscious patients with intact gag reflex, clenched jaw, or oral trauma.",
        "vivaTrap": "**Contraindicated in suspected base-of-skull fracture** (cribriform plate breach → risk of intracranial placement!).",
        "media": media["inst_npa_airway"],
    },
    {
        "id": "inst-lma",
        "name": "Laryngeal Mask Airway (LMA)",
        "aka": "Supraglottic Airway Device (SGA)",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Wide curved breathing tube ending in an **inflatable oval spoon-shaped cuff** that seats above the glottis (NOT inside the trachea).",
        "howToRemember": "'SITS ABOVE CORDS = RESCUE AIRWAY' — fastest blind bridge when intubation fails ('Can't Intubate, Can Oxygenate'!).",
        "primaryUse": "Elective short anesthesia & emergency rescue ventilation in difficult airways.",
        "vivaTrap": "Does **NOT fully protect against aspiration** like a cuffed endotracheal tube — avoid as definitive airway in full-stomach/severe trauma patients!",
        "media": media["inst_lma_airway"],
    },
    {
        "id": "inst-tourniquet",
        "name": "Windlass Arterial Tourniquet (CAT)",
        "aka": "Combat Application Tourniquet",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Heavy nylon strap with a **rigid twisting windlass rod**, retention clip, and white **time strap**.",
        "howToRemember": "'ATLS 11e **x**ABCDE — STOP THE BLEED FIRST!' Place **5–8 cm (2–3 in) proximal** to bleeding (never over a joint!), tighten until bleeding stops, **WRITE THE TIME!**",
        "primaryUse": "Life-threatening extremity arterial hemorrhage in trauma.",
        "vivaTrap": "NEVER loosen a trauma tourniquet periodically in the field ('to let blood flow') — re-bleeding kills! Keep tight until surgical control in OT.",
        "media": media["inst_tourniquet_cat"],
    },
    {
        "id": "inst-electrocautery",
        "name": "Electrosurgical Pencil (Monopolar Bovie)",
        "aka": "Diathermy Pencil",
        "category": "Cutting & Dissecting",
        "howToIdentify": "Hand-switched pen-shaped instrument with **yellow (CUT)** and **blue (COAG)** buttons and a flat blade tip.",
        "howToRemember": "'YELLOW = YIELD/CUT (continuous low-V); BLUE = STOP BLEED/COAG (interrupted high-V).' Requires a **patient return pad** (grounding plate)!",
        "primaryUse": "Cutting tissue planes and achieving pinpoint surgical hemostasis.",
        "vivaTrap": "Never fire **monopolar** diathermy across an **end-artery** (penis/digits — use bipolar instead!) or near **alcohol prep pools** (OR fire hazard!).",
        "media": media["inst_electrocautery"],
    },
    {
        "id": "inst-anoscope",
        "name": "Anoscope / Proctoscope / Rectoscope",
        "aka": "Anorectal Examination Scopes",
        "category": "Retractors",
        "howToIdentify": "Short tapered hollow cylinder (shortest = **anoscope**, mid = **proctoscope**, longest = **rectoscope/rigid sigmoidoscope**) with a removable smooth rounded **obturator**.",
        "howToRemember": "Always perform **DRE (digital rectal exam) FIRST**, insert well-lubricated with obturator in place, then withdraw obturator to inspect!",
        "primaryUse": "Bedside inspection of internal hemorrhoids, anal fissures, low rectal tumors, polyps, and fistula internal openings.",
        "media": media["inst_anoscope_set"],
    },
    {
        "id": "inst-cvc",
        "name": "Central Venous Catheter (CVC)",
        "aka": "Triple-Lumen Central Line",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Multi-lumen catheter inserted via Seldinger technique (IJV, subclavian, or femoral) with tip resting at the **cavoatrial junction**.",
        "howToRemember": "'IJV + USG = SAFEST; NEVER let go of the guidewire!' Confirm tip position on post-procedure CXR (distal SVC / cavoatrial junction).",
        "primaryUse": "Vasopressors, hyperosmolar TPN, prolonged multi-drug ICU access, CVP/ScvO2 monitoring.",
        "media": media["diag_cvc_diagram"],
    },
    {
        "id": "inst-speculum",
        "name": "Bivalve Speculum (Cusco's Style)",
        "aka": "Self-Retaining Vaginal Speculum",
        "category": "Retractors",
        "howToIdentify": "Hinged duck-bill clear/metal **two-bladed speculum** with a locking thumbscrew/ratchet to hold blades open hands-free.",
        "howToRemember": "Insert closed with blades oriented vertically/obliquely, rotate 90° gently, then open to visualize the cervix (always with a **chaperone**!).",
        "primaryUse": "Pelvic/cervical inspection in OBG surgical crossovers (ectopic, PID, trauma, bleeding).",
        "media": media["inst_bivalve_speculum"],
    },
]
for ni in new_insts:
    if ni["id"] not in seen_inst:
        idata["instruments"].append(ni)
ip.write_text(json.dumps(idata, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"[OK] instruments.json now has {len(idata['instruments'])} cards")

# 3. Build pack_new_atlas_waves_bcd.json (44 new Spotters + Pathology/Cytology briefing!)
def sp(did, cat, stem, prompt, opts, ans, finding, rationale):
    return {
        "id": did,
        "type": "spotter",
        "category": cat,
        "prompt": prompt,
        "media": media[stem],
        "options": opts,
        "answerIndex": ans,
        "findingTitle": finding,
        "rationale": rationale,
    }

SPOTS = [
    # --- WAVE B ---
    sp("spot-wb-graves", "Clinical Photo", "clin_graves_orbitopathy", "Patient with weight loss, heat intolerance, tremor & diffusely enlarged thyroid. Classic eye sign shown?", ["Graves' orbitopathy (proptosis & lid retraction)", "Horner's syndrome", "Acute angle-closure glaucoma", "Bell's palsy"], 0, "Graves' Orbitopathy (Thyroid Eye Disease)", "Autoantibodies activate orbital fibroblasts (TSH-R & IGF-1R). Remember: **radioactive iodine (RAI) can worsen ophthalmopathy** — prefer antithyroid drugs or surgery + steroids if moderate-severe!"),
    sp("spot-wb-thyroglossal", "Clinical Photo", "clin_thyroglossal_cyst", "Painless **midline** anterior neck cyst in a child that **moves UP on tongue protrusion**. Diagnosis & surgery?", ["Thyroglossal duct cyst → **Sistrunk procedure**", "Branchial cyst → simple incision & drainage", "Lipoma → steroids", "Carotid body tumor → biopsy"], 0, "Thyroglossal Duct Cyst", "Pathognomonic movement with **tongue protrusion** (attached to foramen cecum!). Perform **Sistrunk procedure** (excise cyst + tract + central body of **hyoid bone**) to prevent recurrence!"),
    sp("spot-wb-branchial", "Radiology", "rad_branchial_fistulogram", "Fistulogram tracing a congenital lateral neck sinus anterior to the sternocleidomastoid (SCM). Likely remnant?", ["Branchial cleft sinus/cyst (usually 2nd arch)", "Thyroglossal duct cyst", "Plunging ranula", "Parotid stone"], 0, "2nd Branchial Cleft Sinus / Cyst", "Lies along the **anterior border of SCM** (vs midline thyroglossal cyst). Complete surgical excision prevents recurrent infection."),
    sp("spot-wb-gynecomastia", "Clinical Photo", "clin_gynecomastia", "Adult male presenting with bilateral concentric subareolar breast enlargement. First essential distinction?", ["Differentiate true glandular gynecomastia vs lipomastia (and rule out testicular tumor, liver disease, drugs!)", "Immediate bilateral radical mastectomy", "Start chemotherapy", "Ignore without history"], 0, "Gynecomastia", "Check drugs (**S**pironolactone, **D**igoxin, **C**imetidine, **K**etoconazole, **E**strogen, finasteride), liver/thyroid/renal labs, and **testicular exam + hCG/LH/testosterone**!"),
    sp("spot-wb-lipoma", "Clinical Photo", "clin_lipoma", "Soft, lobulated, mobile, subcutaneous swelling with positive **'slippage sign'**. Diagnosis?", ["Lipoma (benign mature adipocytes)", "Soft-tissue sarcoma", "Keratoacanthoma", "Basal cell carcinoma"], 0, "Subcutaneous Lipoma", "Think **sarcoma** (MRI + core biopsy!) if **>5 cm, deep to fascia, rapidly growing, firm, or painful**!"),
    sp("spot-wb-ganglion", "Clinical Photo", "clin_ganglion_cyst", "Smooth cystic dorsal wrist swelling arising from joint capsule/tendon sheath, brilliantly transilluminant:", ["Ganglion cyst", "Scaphoid fracture", "Gouty tophus", "Melanoma"], 0, "Dorsal Wrist Ganglion Cyst", "Contains gelatinous mucin. Asymptomatic → **reassurance** (many resolve spontaneously!); symptomatic → aspiration/excision."),
    sp("spot-wb-dupuytren", "Clinical Photo", "clin_dupuytren", "Thickened palmar fascia cords pulling the ring & little fingers into flexion (**tabletop test positive**). Diagnosis?", ["Dupuytren's contracture", "Trigger finger", "Carpal tunnel syndrome", "Radial nerve palsy"], 0, "Dupuytren's Contracture", "Associated with northern European ancestry, alcohol/liver disease, diabetes, epilepsy (phenytoin). Affects **ring (4th) & little (5th) fingers** most!"),
    sp("spot-wb-pilonidal", "Clinical Photo", "clin_pilonidal_abscess", "Young hairy male with acute tender fluctuating swelling in the **natal cleft** midline. Immediate management of acute **abscess**?", ["Emergency **I&D** (lateral off-midline incision) + wound care", "Primary midline closure today", "Oral steroid only", "Irradiation"], 0, "Acute Pilonidal Abscess", "Acute abscess → I&D first! Definitive elective excision (off-midline flap e.g., Karydakis / Limberg) once acute infection resolves."),
    sp("spot-wb-hydrocele", "USG", "usg_hydrocele", "Painless scrotal swelling where you can **get ABOVE the swelling** and it **transilluminates brilliantly**. USG confirms:", ["Simple hydrocele (anechoic fluid around testis)", "Testicular torsion", "Inguinoscrotal hernia", "Varicocele"], 0, "Scrotal Hydrocele (USG)", "Fluid inside **tunica vaginalis**. In young men with **rapid-onset** hydrocele, always examine/USG the testis closely to rule out underlying **testicular tumor**!"),
    sp("spot-wb-paraphimosis", "Clinical Photo", "clin_paraphimosis", "[Graphic clinical photo] Retracted tight foreskin trapped **behind the glans penis** with severe distal edema. Emergency treatment?", ["Immediate gentle **manual reduction** (squeeze glans + pull foreskin forward ± dorsal slit under block)", "Send home with warm bath for 1 week", "Apply tight tourniquet", "Circumcise only next year"], 0, "Paraphimosis (Urologic Emergency)", "Constriction ring causes venous engorgement → ischemia/necrosis of glans! Reduce urgently (osmotic sugar/ice + steady compression → dorsal slit if irreducible)."),
    sp("spot-wb-arterial-ulcer", "Derm", "derm_arterial_ulcer", "Deep, **punched-out**, pale-based painful ulcer over lateral malleolus/toes with **cool limb & absent pulses**. Diagnosis?", ["Arterial ischemic ulcer (DO NOT compress!)", "Venous gaiter ulcer", "Neuropathic heel ulcer", "Herpes simplex"], 0, "Arterial Insufficiency Ulcer", "Severe pain relieved by hanging leg over bed! **Never apply compression** (ABPI <0.5–0.6 = critical limb ischemia → vascular surgery revasc!)."),
    sp("spot-wb-cellulitis", "Derm", "derm_cellulitis", "Warm, tender, **ill-defined** spreading erythema of the lower leg. Most common bacterial causes?", ["Beta-hemolytic *Streptococcus* & *S. aureus*", "*Mycobacterium leprae*", "*Clostridium difficile*", "*Candida albicans*"], 0, "Acute Cellulitis", "Always draw a skin marker border to track spread/response, elevate limb, and **rule out necrotizing fasciitis** if pain out of proportion or systemic toxicity!"),
    sp("spot-wb-erysipelas", "Derm", "derm_erysipelas", "Bright fiery-red, **sharply demarcated, raised** facial plaque with fever. Classic organism?", ["*Streptococcus pyogenes* (Group A Strep)", "*Pseudomonas aeruginosa*", "*Tinea corporis*", "*HSV-1*"], 0, "Facial Erysipelas", "More superficial (upper dermis + lymphatics) than cellulitis → classic **sharp raised step-off edge**! Treat promptly with penicillin/beta-lactam."),
    sp("spot-wb-shingles", "Derm", "derm_herpes_zoster", "Grouped vesicles on an erythematous base respecting the **midline** in a single dermatome. Key antiviral window?", ["Start oral acyclovir/valacyclovir ideally within **72 hours**", "No treatment ever exists", "Topical steroid alone", "Immediate incision & drainage"], 0, "Herpes Zoster (Shingles)", "Classic **dermatomal midline cutoff**. Early antiviral therapy (<72h) cuts duration & post-herpetic neuralgia!"),
    sp("spot-wb-pressure-ulcer", "Derm", "derm_pressure_ulcer_s4", "Full-thickness sacral tissue loss exposing **muscle/tendon/bone** (yellow box). Staging?", ["Stage 4 pressure (decubitus) ulcer", "Stage 1 non-blanchable erythema", "Stage 2 partial thickness", "Keloid scar"], 0, "Stage 4 Pressure Ulcer", "Prevent with 2-hourly turning, pressure-relieving mattress, protein/nutrition optimization, and treat/rule out underlying **osteomyelitis**!"),
    sp("spot-wb-paronychia", "Derm", "derm_paronychia", "Tender lateral nail-fold swelling with **visible pus collection**. Management?", ["Elevate/incise & drain pus along nail fold + warm soaks", "Wait for bone necrosis", "Oral antifungal for 6 months", "Amputate distal phalanx"], 0, "Acute Suppurative Paronychia", "Once a frank abscess forms, antibiotics alone fail — **drain the pus** under digital ring block (avoid injuring nail matrix!)."),
    sp("spot-wb-spider", "Derm", "derm_spider_angioma", "Central red arteriole with radiating fine vessels that **blanches from the center outward** on pressure. Associated with?", ["Chronic liver disease / hyperestrogenism", "Acute appendicitis", "Pyloric stenosis", "Renal stone"], 0, "Spider Angioma (Nevus)", "Distributed in **SVC territory** (face, neck, upper chest, arms). >5 spider angiomas strongly suggests cirrhosis / estrogen excess."),
    sp("spot-wb-caput", "CT", "ct_caput_medusae", "Axial CT showing enlarged tortuous veins radiating from the umbilicus (top of image) in cirrhosis. Classic sign?", ["Caput medusae (recanalized paraumbilical vein)", "Appendicolith", "Pneumoperitoneum", "Volvulus"], 0, "Caput Medusae (Portal Hypertension)", "Portosystemic anastomosis between **paraumbilical vein** and superficial epigastric veins! Flow radiates **away** from umbilicus."),
    sp("spot-wb-grey-turner", "Clinical Photo", "clin_grey_turner", "Bluish-purple ecchymosis on the **FLANK** in a patient with severe epigastric pain radiating to back. Name this sign:", ["Grey Turner's sign (retroperitoneal / hemorrhagic pancreatitis)", "Cullen's sign (periumbilical)", "Murphy's sign", "Rovsing's sign"], 0, "Grey Turner's Sign", "Retroperitoneal blood tracks to the flanks (**T**urner = **T**o the side/flank; **C**ullen = **C**enter/umbilicus!). Indicates severe hemorrhagic pancreatitis or ruptured AAA."),
    sp("spot-wb-cullen", "Clinical Photo", "clin_cullen_sign", "Periumbilical bluish bruising seen in severe pancreatitis or ruptured ectopic pregnancy. Eponym?", ["Cullen's sign", "Grey Turner's sign", "Courvoisier's sign", "Chvostek's sign"], 0, "Cullen's Sign (Periumbilical Ecchymosis)", "Blood tracks along the **falciform ligament** to the umbilicus (**C**ullen = **C**enter!)."),
    sp("spot-wb-jaundice", "Clinical Photo", "clin_jaundice_icterus", "Yellowish discoloration of sclera & skin. Total bilirubin typically becomes clinically visible in sclera above:", ["~2.5–3.0 mg/dL", "0.2 mg/dL", "15 mg/dL only", "30 mg/dL only"], 0, "Clinical Jaundice / Scleral Icterus", "Elastin in the sclera binds bilirubin tightly — always examine sclera in natural daylight! Differentiate **painful (stones/cholangitis)** vs **painless (malignancy)**."),
    sp("spot-wb-lymphedema", "Clinical Photo", "clin_lymphedema", "Chronic asymmetric swelling of the dorsum of the foot & toes (**positive Stemmer's sign**). Diagnosis?", ["Lymphedema", "Simple ankle sprain", "Acute gout", "Venous spider veins"], 0, "Lower-Limb Lymphedema", "**Stemmer's sign** = inability to pinch a fold of skin at the base of the 2nd toe! Managed with complex decongestive therapy & compression (check ABPI first)."),
    sp("spot-wb-ingrown", "Derm", "derm_ingrown_toenail", "Painful inflamed lateral hallux nail fold with granulation tissue from nail spike penetration. Definitive recurrent treatment?", ["Partial nail avulsion + **matricectomy** (phenol/excision)", "Whole-foot cast", "Oral PPI", "Watch until gangrene"], 0, "Ingrown Toenail (Onychocryptosis)", "Mild: warm soaks & cotton wick; recurrent/granulating: partial nail avulsion + chemical (phenol) or surgical **lateral matrix ablation**."),
    sp("spot-wb-sebaceous", "Derm", "derm_epidermoid_cyst", "Subcutaneous neck lump with a tiny **central punctum** tethered to the dermis. Best definitive cure (once uninflamed)?", ["Complete excision **including the intact cyst wall & punctum**", "Simple needle prick alone", "Incision while acutely infected & close tightly", "Topical antifungal"], 0, "Epidermoid (Sebaceous) Cyst", "Leaving even a tiny piece of cyst wall behind causes recurrence! If acutely **infected/abscess** → I&D first, excise capsule later!"),

    # --- WAVE C (Extra Instruments) ---
    sp("spot-wc-yankauer", "Instruments", "inst_yankauer_suction", "Identify this rigid bulbous-tipped airway/OT tool kept at the head of the bed during every RSI:", ["Yankauer suction tip", "Ryle's tube", "Veress needle", "Foley catheter"], 0, "Yankauer Suction Tip", "Side-hole bulbous tip clears blood/vomit rapidly without collapsing onto throat mucosa."),
    sp("spot-wc-jp-drain", "Instruments", "inst_jp_drain", "Identify this closed-suction post-op surgical drain:", ["Jackson-Pratt (JP) drain", "Corrugated Penrose passive drain", "Chest tube underwater seal", "Nephrostomy stent"], 0, "Jackson-Pratt (JP) Closed-Suction Drain", "Compress bulb before capping to maintain gentle continuous negative pressure. Always trend 24h volume **and character**!"),
    sp("spot-wc-guedel", "Instruments", "inst_guedel_airways", "What is the correct **sizing landmark** for this Guedel oropharyngeal airway (OPA)?", ["Corner of mouth to angle of mandible (or earlobe)", "Tip of nose to umbilicus", "Chin to sternal notch", "One finger width"], 0, "Guedel Oropharyngeal Airway (OPA)", "Use **only in unconscious patients without a gag reflex**! Insert inverted & rotate 180° in adults (straight in children)."),
    sp("spot-wc-npa", "Instruments", "inst_npa_airway", "Absolute **contraindication** to inserting this soft nasopharyngeal airway (NPA)?", ["Suspected base-of-skull fracture", "Conscious patient with intact gag reflex", "Clenched jaw / trismus", "Minor oral bleeding"], 0, "Nasopharyngeal Airway (NPA)", "Tolerated even WITH a gag reflex — but **NEVER use in suspected cribriform plate / base-of-skull fracture**!"),
    sp("spot-wc-lma", "Instruments", "inst_lma_airway", "Which airway limitation applies to this Laryngeal Mask Airway (LMA)?", ["Does NOT fully protect against gastric aspiration", "Cannot be placed without video laryngoscope", "Must enter below the vocal cords", "Only fits neonates"], 0, "Laryngeal Mask Airway (LMA)", "Life-saving supraglottic rescue device — seats *above* the glottis, so still swap to cuffed ETT for definitive aspiration protection in trauma/full stomach."),
    sp("spot-wc-tourniquet", "Instruments", "inst_tourniquet_cat", "ATLS 11e **xABCDE** catastrophic limb hemorrhage: where should you place this windlass tourniquet?", ["5–8 cm (2–3 inches) **proximal** to the bleed (never over a joint) & record the time", "Directly over the knee joint", "Distal to the wound", "Loosen every 10 minutes in the field"], 0, "Windlass Arterial Tourniquet", "Tighten until bright arterial bleeding STOPS, clip the rod, **mark exact application time**!"),
    sp("spot-wc-electrocautery", "Instruments", "inst_electrocautery", "Which two energy settings correspond to the **yellow** vs **blue** buttons on a monopolar diathermy pencil?", ["Yellow = CUT (continuous); Blue = COAG (interrupted)", "Yellow = Suction; Blue = Irrigation", "Yellow = Bipolar; Blue = Laser", "Yellow = OFF; Blue = MAX"], 0, "Monopolar Electrosurgery (Bovie)", "Remember: **yellow = cut, blue = coag**; avoid monopolar on digits/penis (use **bipolar**!) and keep away from pooled alcohol prep!"),
    sp("spot-wc-kocher-pair", "Instruments", "inst_kocher_pair", "Notice the heavy transverse serrations **PLUS sharp 1-into-2 teeth** at the tips. Identify:", ["Kocher's toothed forceps", "Babcock atraumatic forceps", "Adson non-toothed forceps", "Mayo scissors"], 0, "Kocher's Toothed Forceps", "Holds tough fascia/aponeurosis securely — **never clamp viable bowel or major vessels**!"),

    # --- WAVE D (Micro, Path, Endo, ECG) ---
    sp("spot-wd-malaria", "Clinical Photo", "micro_falciparum_smear", "High fever, chills, altered sensorium in endemic India (Jharkhand/Assam). Peripheral smear shows **banana-shaped gametocytes** + rings:", ["*Plasmodium falciparum* malaria", "*Plasmodium vivax* benign tertian only", "Dengue virus", "Typhoid fever"], 0, "*Plasmodium falciparum* (Severe Malaria)", "Severe malaria = **IV Artesunate** immediately (check hypoglycemia, AKI, ARDS, Hb, parasitemia!)."),
    sp("spot-wd-filariasis", "Clinical Photo", "micro_filariasis_smear", "Blood smear in a patient with chronic asymmetric scrotal hydrocele & lower-limb lymphedema shows sheathed microfilaria:", ["*Wuchereria bancrofti* (lymphatic filariasis)", "*E. histolytica*", "*Taenia solium*", "*Plasmodium malariae*"], 0, "Lymphatic Filariasis (*W. bancrofti*)", "Major endemic cause of hydrocele & elephantiasis in UP/Bihar/Assam/coastal India — treat active infection with **DEC** (avoid acute flare in co-endemic areas)!"),
    sp("spot-wd-hydatid", "Clinical Photo", "micro_hydatid_scolex", "Microscopy of fluid from a calcified right-lobe hepatic cyst shows this hooklet-bearing **protoscolex**. Organism & spill hazard?", ["*Echinococcus granulosus* → **anaphylaxis + peritoneal seeding!**", "*Ascaris lumbricoides*", "*E. coli*", "*H. pylori*"], 0, "Hydatid Cyst Protoscolex (*E. granulosus*)", "NEVER blindly aspirate/rupture a hydatid cyst! Cover with **albendazole** and protect surgical field with hypertonic saline/scolicidal packs!"),
    sp("spot-wd-amoebic-liver", "Clinical Photo", "spec_amoebic_liver_abscess", "Solitary large right-lobe necrotic liver abscess containing reddish-brown **'anchovy-sauce' pus**. First-line drug?", ["Metronidazole (followed by luminal agent e.g. paromomycin/diloxanide!)", "Ciprofloxacin alone", "Aspirin", "Steroids alone"], 0, "Amoebic Liver Abscess (*E. histolytica*)", "Always add a **luminal amebicide** after metronidazole to clear intestinal cysts and prevent relapse! Drain urgently if left lobe, >5–10 cm, or impending rupture."),
    sp("spot-wd-uc", "Clinical Photo", "endo_ulcerative_colitis", "Colonoscopy shows **continuous** mucosal erythema, granularity & friability starting from the rectum. Diagnosis?", ["Ulcerative colitis (continuous, mucosal-only)", "Crohn's disease (skip lesions, transmural)", "Simple lipoma", "Hemorrhoids"], 0, "Ulcerative Colitis (Endoscopy)", "**UC = Continuous, starts at Rectum, superficial (cured by total proctocolectomy + IPAA!).** Crohn's = Skip lesions, mouth-to-anus, transmural, granulomas."),
    sp("spot-wd-meckel", "Diagrams", "diag_meckel_diverticulum", "True congenital ileal diverticulum shown on the **antimesenteric border** (~2 ft from ileocecal valve). Classic 'Rule of 2s'?", ["2% population, 2 inches long, 2 feet from IC valve, 2 ectopic tissues (gastric/pancreatic)", "20% population, always on stomach", "Always posterior to liver", "Always painless in adults"], 0, "Meckel's Diverticulum (Vitelline Duct Remnant)", "Most common cause of painless lower GI bleed in children (**ectopic gastric mucosa** → diagnose with **Tc-99m pertechnetate Meckel scan**!)."),
    sp("spot-wd-varices", "Clinical Photo", "endo_esophageal_varices", "Cirrhotic patient with massive hematemesis & hypotension. Endoscopy shows tense bulging submucosal venous cords:", ["Esophageal varices → airway + resus + **IV octreotide + ceftriaxone + EVL banding**", "Mallory-Weiss tear only", "Gastric polyp", "Achalasia"], 0, "Bleeding Esophageal Varices", "Remember **permissive resuscitation** (Hb target ~7–8 g/dL — over-transfusing raises portal pressure and re-bleeds!), **IV octreotide + prophylactic ceftriaxone**, urgent **EVL banding**!"),
    sp("spot-wd-ptc", "Clinical Photo", "path_ptc_cytopathology", "This teaching panel shows papillary thyroid carcinoma (*psammoma bodies, grooves, clearing*). Which **spread route** is classic for PTC?", ["**Lymphatic spread** (cervical lymph nodes)", "Hematogenous bone/lung spread primarily", "Direct CSF spread", "Never spreads"], 0, "Papillary Thyroid Carcinoma (PTC)", "Best prognosis thyroid cancer (~95%+ survival!). **PTC = Lymphatic; Follicular (FTC) = Hematogenous; Medullary (MTC) = Calcitonin / RET / MEN2!**"),
    sp("spot-wd-reed-sternberg", "Clinical Photo", "path_reed_sternberg", "This labeled cytology shows a classic binucleated **'owl-eye' Reed-Sternberg cell**. Classic **B symptoms** & malignancy?", ["Hodgkin lymphoma (fever, drenching night sweats, >10% weight loss)", "Basal cell carcinoma", "Liposarcoma", "Meningioma"], 0, "Reed-Sternberg Cell (Hodgkin Lymphoma)", "CD15+ / CD30+ classic binucleated giant cell; painless rubbery cervical lymphadenopathy with B symptoms!"),
    sp("spot-wd-tb-granuloma", "Clinical Photo", "path_tb_caseating_granuloma", "Cervical lymph node biopsy shows epithelioid histiocytes, Langhans giant cells & **central pink caseous necrosis**. Diagnosis?", ["Tuberculous lymphadenitis (caseating granuloma)", "Sarcoidosis (non-caseating)", "Lipoma", "Simple abscess"], 0, "Caseating Granuloma (Tuberculosis)", "In India, **TB lymphadenitis** is the #1 cause of chronic matted cervical lymphadenopathy — diagnose via **FNAC + CBNAAT/GeneXpert**, treat with **ATT**!"),
    sp("spot-wd-torsades", "ECG", "ecg_torsades", "Polymorphic VT whose QRS amplitude **twists around the baseline** in a patient with prolonged QT. First-line specific IV electrolyte?", ["**IV Magnesium sulfate (2 g)** (+ defibrillate if unstable!)", "IV Amiodarone alone (can prolong QT!)", "Oral calcium", "IV beta-blocker alone"], 0, "Torsades de Pointes (Polymorphic VT)", "**Unstable → immediate shock!** Stable/recurrent → **IV MgSO4 2 g** even if serum Mg2+ looks normal, plus stop QT-prolonging drugs & replete K+!"),
    sp("spot-wd-sinus-brady", "ECG", "ecg_sinus_bradycardia", "Regular rhythm with 1:1 P wave before every narrow QRS at **43 bpm**. Unstable (hypotension/syncope) FIRST-line drug?", ["**IV Atropine 1 mg** (repeat q3–5 min up to 3 mg)", "IV Adenosine", "IV Metoprolol", "Synchronized cardioversion at 200J"], 0, "Sinus Bradycardia (43 bpm)", "Asymptomatic athlete → observe! Symptomatic/unstable (**SHOCK, altered mental status, chest pain, HF**) → **IV Atropine** → pacing / epi/dopamine infusion."),
    sp("spot-wd-ct-volvulus", "CT", "ct_bowel_volvulus", "Axial abdominal CT demonstrates twisted mesenteric vessels spinning into a central mass (**'whirl sign'**, arrow). Emergency implication?", ["Closed-loop / bowel **volvulus** → high strangulation risk, urgent surgical consult!", "Benign renal cyst", "Gallstones", "Normal appendix"], 0, "CT Mesenteric Whirl Sign (Volvulus)", "The classic twisting swirl of SMV/mesenteric vessels around the SMA axis = bowel volvulus until proven otherwise!"),
    sp("spot-wd-paget", "Clinical Photo", "clin_paget_breast", "Unilateral, chronic, crusted, eczematous **nipple-areola** lesion unresponsive to topical steroid cream. MUST rule out:", ["Paget's disease of the breast (underlying DCIS / invasive breast carcinoma!)", "Simple contact dermatitis forever", "Benign fibroadenoma", "Fungal tinea only"], 0, "Paget's Disease of the Breast", "Classic exam trap: **non-healing unilateral nipple eczema → ALWAYS mammogram + full-thickness punch/wedge biopsy**!"),
    sp("spot-wd-cleft", "Clinical Photo", "clin_cleft_lip", "Congenital unilateral cleft lip. Classic surgical timing mnemonic (**Millard's Rule of 10s**)?", ["~10 weeks old, **10 lb (~4.5 kg)**, **Hb ≥10 g/dL**", "10 days old, 10 kg, Hb 20", "10 years old only", "Operate immediately at birth"], 0, "Unilateral Cleft Lip (Rule of 10s)", "Check airway/feeding support first; **cleft lip repair ~3 mo (Rule of 10s)**, **cleft palate repair ~9–12 mo** (before speech development!)."),
]

pack_bcd = {
    "schemaVersion": "1.0",
    "packId": "pack_new_atlas_waves_bcd",
    "packVersion": "1.0.0",
    "title": "Waves B–D Master Clinical, Instrument & Pathology Atlas",
    "priority": "P6",
    "origin": "new",
    "modules": [
        {
            "id": "mod-new-waves-bcd-atlas",
            "title": "Waves B–D Clinical, Derm, OT & Pathology Atlas (47 Real Spotters)",
            "subject": "Clinical Photos, Derm, Instruments, Micro, Endo & ECG",
            "wing": "Spotters & OT",
            "priority": "P6",
            "origin": "new",
            "estMinutes": 45,
            "briefing": [
                {
                    "id": "wbcd-b01",
                    "title": "Bonus Reference Plates — Peutz-Jeghers, Neck Lymph Nodes, Pleomorphic Adenoma & Craniotomy Staples",
                    "body": "Review these high-yield reference diagrams & pathology plates alongside the **47 real clinical, derm, instrument, microbiology, endoscopy, and ECG spotters** below.",
                    "media": [
                        media["diag_peutz_jeghers"],
                        media["diag_cervical_lymph_nodes"],
                        media["path_pleomorphic_adenoma"],
                        media["clin_craniotomy_staples"],
                    ],
                    "sources": [{"citation": "Wikimedia Commons / CDC PHIL / NCI / Gray's Anatomy", "badge": "Atlas", "verified": True}],
                }
            ],
            "cases": [],
            "drills": SPOTS,
            "cheatCard": [
                "Grey Turner = Flank ecchymosis; Cullen = Periumbilical (hemorrhagic pancreatitis).",
                "Thyroglossal cyst moves UP on **tongue protrusion** → **Sistrunk** (excise central hyoid!).",
                "Yellow = CUT, Blue = COAG (monopolar Bovie); **NEVER** on digits/penis!",
                "Torsades de Pointes → **IV MgSO4 2 g** (first-line stable) or **immediate shock** (unstable).",
                "Cleft lip **Rule of 10s**: 10 weeks, 10 lb (~4.5 kg), Hb ≥10 g/dL.",
            ],
        }
    ],
}
(DATA / "new" / "pack_new_atlas_waves_bcd.json").write_text(
    json.dumps(pack_bcd, indent=2, ensure_ascii=False), encoding="utf-8"
)

# Register pack_new_atlas_waves_bcd
reg_p = DATA / "new" / "registry.json"
reg = json.loads(reg_p.read_text(encoding="utf-8"))
if not any(p["packId"] == "pack_new_atlas_waves_bcd" for p in reg["packs"]):
    reg["packs"].append({
        "packId": "pack_new_atlas_waves_bcd",
        "title": "Waves B–D Clinical, Instrument & Pathology Atlas (47 Spotters)",
        "priority": "P6",
        "path": "./data/new/pack_new_atlas_waves_bcd.json",
        "origin": "new",
        "expectedModules": 1,
        "summary": "47 visually verified clinical, derm, head/neck, anorectal, OT instrument, microbiology, endoscopy, pathology & ECG spotters.",
    })
    reg_p.write_text(json.dumps(reg, indent=2, ensure_ascii=False), encoding="utf-8")

# 4. Append Wave E2 (14 oEmbed-verified YouTube videos -> 45 total!)
e2 = json.loads((ROOT / "scripts/wave_e2_verified.json").read_text(encoding="utf-8"))
vp = DATA / "new" / "videos.json"
vdata = json.loads(vp.read_text(encoding="utf-8"))
seen_v = {v["id"] for v in vdata["videos"]}
seen_y = {v.get("youtubeId") for v in vdata["videos"]}
added_v = 0
for wv in e2:
    if wv["id"] in seen_v or wv["youtubeId"] in seen_y:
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
print(f"[OK] Added {added_v} Wave E2 YouTube videos (total videos = {len(vdata['videos'])})")

# 5. Clean up temp candidates
shutil.rmtree(CAND, ignore_errors=True)
print("[OK] Cleaned up scripts/waves_bcd_candidates/")
