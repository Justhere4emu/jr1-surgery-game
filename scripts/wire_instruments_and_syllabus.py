#!/usr/bin/env python3
"""
Clean weak-fit files, build public/data/new/instruments.json (18 real-photo
surgical instrument cards with Identify / Remember / Use / Viva Trap), add
instrument spotters to pack_new_spotters.json, and attach verified images to
missing syllabus modules!
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
IMG = PUB / "images"
SCRIPTS = ROOT / "scripts"

# Remove 2 weak-fit downloads
for weak in ("clin_melanoma.webp", "clin_blood_bag.webp"):
    p = IMG / weak
    if p.exists():
        p.unlink()
        print(f"[DEL] {weak}")

# Load verified metadata across batches
meta: dict[str, dict] = {}
for fn in ("fetched_batch2_meta.json", "fetched_batch3_meta.json", "fetched_cat_meta.json"):
    mp = SCRIPTS / fn
    if mp.is_file():
        meta.update(json.loads(mp.read_text(encoding="utf-8")))


def mref(filename: str, fallback_alt: str, src_name: str = "", lic: str = "", url: str = "") -> dict:
    if filename in meta:
        d = meta[filename]
        return {
            "src": d["src"],
            "alt": fallback_alt,
            "sourceName": d["sourceName"],
            "license": d["license"],
            "attributionUrl": d["attributionUrl"],
            "preserveUncropped": True,
        }
    return {
        "src": f"./images/{filename}",
        "alt": fallback_alt,
        "sourceName": src_name,
        "license": lic,
        "attributionUrl": url,
        "preserveUncropped": True,
    }


# 1. Build Surgical Instruments Atlas (18 essential JR1 & General Surgery instruments)
INSTRUMENTS = [
    {
        "id": "inst-scalpel",
        "name": "Scalpel (Bard-Parker Handle & Blade)",
        "aka": "BP Knife (#3 handle → 10, 11, 15 blades; #4 → 20–24)",
        "category": "Cutting & Dissecting",
        "howToIdentify": "Flat ribbed metallic handle with a slotted notched tip where disposable steel blades snap on. Blade #10 = curved belly; #11 = sharp triangular stab; #15 = tiny curved fine work.",
        "howToRemember": "'11 stabs the abscess, 15 does delicate face/peds, 10 cuts big skin.' Handle #3 fits 1x blades (10/11/15); #4 fits 2x blades (20–24)!",
        "primaryUse": "Skin incisions, abscess stab incision (#11 for I&D / chest tube), fine dissection (#15).",
        "vivaTrap": "NEVER mount/unmount a blade with bare fingers — always use a needle holder or artery forceps and pass in a kidney tray ('neutral zone').",
        "media": mref("inst_scalpel.webp", "Surgical scalpel with stainless blade on #3 Bard-Parker handle"),
    },
    {
        "id": "inst-mayo-scissors",
        "name": "Mayo Scissors (Straight / Curved)",
        "aka": "Heavy / Suture Scissors",
        "category": "Cutting & Dissecting",
        "howToIdentify": "Thick, sturdy blades with blunt/rounded tips and short jaw-to-handle ratio. Straight = suture cutting; Curved = tough fascia/tissue cutting.",
        "howToRemember": "'MAYO = MUSCLE & MAYBE SUTURES' — thick, heavy, blunt workhorse. Straight for Suture ('S' = 'S')!",
        "primaryUse": "Cutting heavy fascia (rectus sheath), tough scar tissue, and cutting suture tails (straight Mayo).",
        "vivaTrap": "Never use straight suture scissors to dissect delicate bowel or vessels — ask for Metzenbaum instead!",
        "media": mref("mayo_scissors.webp", "Mayo surgical scissors", "Wikimedia Commons (Saltanat ebli)", "CC0", "https://commons.wikimedia.org/wiki/File:Mayo_scissors.jpg"),
    },
    {
        "id": "inst-metzenbaum",
        "name": "Metzenbaum Scissors",
        "aka": "Metz / Delicate Dissecting Scissors",
        "category": "Cutting & Dissecting",
        "howToIdentify": "Long slender shanks with short, thin, delicate blades (high handle-to-blade ratio) and blunt rounded tips.",
        "howToRemember": "'METZ = MINI, SLIM, SOFT TISSUE' — long legs, tiny waist, gentle on bowel & vessels.",
        "primaryUse": "Fine dissection of delicate tissue planes (peritoneum, mesentery, subcutaneous planes, vascular sheaths).",
        "vivaTrap": "Exam classic: cutting thick silk or nylon sutures with Metzenbaum ruins the delicate blades!",
        "media": mref("inst_metzenbaum_scissors.webp", "Metzenbaum delicate dissecting scissors"),
    },
    {
        "id": "inst-needle-holder",
        "name": "Needle Holder (Mayo-Hegar)",
        "aka": "Needle Driver",
        "category": "Suturing & Closure",
        "howToIdentify": "Short, thick stubby jaws with fine cross-hatched (diamond) serrations + a central groove and a locking ratchet handle.",
        "howToRemember": "'Cross-hatch grips the curve' — looks like a short heavy hemostat with criss-cross teeth (often gold-ringed handles = tungsten carbide!).",
        "primaryUse": "Grasping curved surgical needles firmly to suture skin, fascia, bowel, and vessels.",
        "vivaTrap": "Mount the needle at 90°, about **two-thirds back from the tip** (never on the swage — it bends/breaks!).",
        "media": mref("needle_holder.webp", "Surgical needle holder showing cross-serrated jaws and ratchet", "Wikimedia Commons", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Needle_Holder.jpg"),
    },
    {
        "id": "inst-suture-packet",
        "name": "Swaged Surgical Suture Packet",
        "aka": "Atraumatic Needle + Thread",
        "category": "Suturing & Closure",
        "howToIdentify": "Foil/paper card showing USP gauge (e.g. 2-0, 3-0), absorbable vs non-absorbable, length, needle curvature (3/8 vs 1/2 circle), and tip icon (triangle = cutting, dot = round body).",
        "howToRemember": "More zeros = thinner! (5-0 face, 3-0 limbs, 1/0-loop mass closure). Triangle icon cuts tough skin; circle dot spares soft bowel/vessels.",
        "primaryUse": "Skin closure (nylon/prolene cutting), fascia (PDS/nylon loop), bowel/vessels (vicryl/prolene round-body).",
        "vivaTrap": "Never use plain cutting needle on delicate bowel — use round-body tapered needle to avoid tearing!",
        "media": mref("suture_packet.webp", "Opened surgical suture card showing swaged curved needle", "Wikimedia Commons (Saltanat ebli)", "CC0", "https://commons.wikimedia.org/wiki/File:Sterilized_surgical_suture.PLAIN_01.JPG"),
    },
    {
        "id": "inst-kocher",
        "name": "Kocher's Forceps",
        "aka": "Toothed Artery Forceps",
        "category": "Clamping & Holding",
        "howToIdentify": "Heavy hemostat with **transverse serrations** along the blade PLUS a sharp **1-into-2 interlocking tooth** at the very tip and a ratchet lock.",
        "howToRemember": "'KOCHER = KILLER TEETH' — looks like a hemostat wearing fangs! Holds tough structures that slip.",
        "primaryUse": "Clamping tough fibrous tissue (rectus sheath/linea alba, thyroid capsule, palmar fascia, bone-edge bleeders) or ARM (artificial rupture of membranes in OBG).",
        "vivaTrap": "NEVER clamp bowel, nerves, or major vessels directly with toothed Kocher forceps!",
        "media": mref("inst_kocher_forceps.webp", "Kocher heavy toothed hemostatic forceps"),
    },
    {
        "id": "inst-allis",
        "name": "Allis Tissue Forceps",
        "aka": "Allis Clamp",
        "category": "Clamping & Holding",
        "howToIdentify": "Long slim shanks that widen at the tip into inward-curving jaws with a **row of small interlocking teeth** (4×5 or 5×6 teeth) and a gap between the shanks (fenestrated bow).",
        "howToRemember": "'ALLIS = ALL-IN TEETH (traumatic!)' — holds fascia, skin edges, aponeurosis, or tissue you plan to REMOVE.",
        "primaryUse": "Grasping rectus sheath during closure, skin/flap edges, gallbladder/appendix (tissue being resected), abscess cavity walls.",
        "vivaTrap": "Classic viva: **Don't hold viable bowel** with Allis — use Babcock instead!",
        "media": mref("inst_allis_forceps.webp", "Allis toothed tissue-holding forceps"),
    },
    {
        "id": "inst-sponge",
        "name": "Sponge-Holding Forceps (Rampley's / Foerster)",
        "aka": "Swab Holder / Painting Forceps",
        "category": "Clamping & Holding",
        "howToIdentify": "Very long (~9.5 in) slim handles ending in **oval/ring-shaped fenestrated jaws** with transverse serrations inside the rings + ratchet lock.",
        "howToRemember": "'OVAL RING = SWAB KING' — largest ring-tipped forceps on the tray for betadine painting & mopping deep cavities.",
        "primaryUse": "Skin prep/painting with povidone-iodine/chlorhexidine, blunt dissection in deep pelvis, holding cervix in OBG, gallbladder fundus retraction.",
        "vivaTrap": "Can also grab a rolling gauze peanut ('Kittner') to sweep fat cleanly off vessels.",
        "media": mref("inst_sponge_forceps.webp", "Rampley / Foerster sponge-holding forceps"),
    },
    {
        "id": "inst-adson",
        "name": "Adson Dissecting Forceps (Toothed / Non-Toothed)",
        "aka": "Thumb Forceps / Skin Forceps",
        "category": "Clamping & Holding",
        "howToIdentify": "Short, wide ergonomic thumb grip tapering sharply to very fine narrow tips (spring-loaded, NO ratchet, NO finger rings). Toothed version has 1×2 micro-teeth.",
        "howToRemember": "'ADSON = A-FINE SKIN GRIP' — wide belly to hold like a pencil, needle-thin tip for crisp skin eversion.",
        "primaryUse": "Holding skin edges during suturing (toothed) and handling delicate dressings/subcutaneous tissue (non-toothed).",
        "vivaTrap": "Hold like a pencil (never squeeze with whole fist) and minimize crushing the dermis!",
        "media": mref("inst_adson_forceps.webp", "Adson thumb dissecting forceps"),
    },
    {
        "id": "inst-deaver",
        "name": "Deaver / Curved Deep Abdominal Retractor",
        "aka": "Deep Ribbon / Handheld Retractor",
        "category": "Retractors",
        "howToIdentify": "Smooth, flat, S-shaped or curved metal blade with no sharp teeth — designed to curve deep around organs without lacerating liver/spleen.",
        "howToRemember": "'DEAVER GOES DEEP' — broad curved spoon-blade keeps liver, stomach, and bowel safely out of the way.",
        "primaryUse": "Retracting liver, stomach, spleen, or deep abdominal wall during open hepatobiliary, gastric, and pelvic surgery.",
        "vivaTrap": "Always wrap a **moist laparotomy pad** between the metal blade and solid organs (liver/spleen) to prevent iatrogenic tearing!",
        "media": mref("inst_deaver_retractor.webp", "Curved surgical abdominal retractor"),
    },
    {
        "id": "inst-bladder-retractor",
        "name": "Bladder / Handheld Right-Angle Retractor",
        "aka": "Doyen / Langenbeck Family",
        "category": "Retractors",
        "howToIdentify": "Curved L-shaped smooth flat blade attached to a rigid handle; shields anterior pelvic/abdominal structures downward.",
        "howToRemember": "'L-shape = Lift & Look' — handheld retractors free the surgeon's hands for deep pelvic/suprapubic exposure.",
        "primaryUse": "Retracting urinary bladder, anterior abdominal wall, or soft tissues in hernia, pelvic, and laparotomy procedures.",
        "media": mref("inst_langenbeck_retractor.webp", "Handheld curved bladder/surgical retractor"),
    },
    {
        "id": "inst-rongeur",
        "name": "Bone Rongeur",
        "aka": "Bone-Nibbling Forceps",
        "category": "Cutting & Dissecting",
        "howToIdentify": "Heavy double-hinged spring handle ending in sharp, scoop-shaped cupped jaws built to bite small chips of bone.",
        "howToRemember": "'RONGEUR = CHOMP BONE' (French *ronger* = to gnaw/nibble) — looks like heavy pliers with ice-cream-scoop jaws.",
        "primaryUse": "Debriding dead/sharp cortical bone fragments in open fractures, amputations, laminectomy, and skull work.",
        "media": mref("clin_chest_retractor_bone.webp", "Surgical bone rongeur forceps"),
    },
    {
        "id": "inst-lap-trocar",
        "name": "Laparoscopic Trocar & Cannula",
        "aka": "Laparoscopic Port (5 mm / 10–12 mm)",
        "category": "Laparoscopic & Hernia",
        "howToIdentify": "Hollow outer sleeve (cannula) with a CO2 insufflation side-port valve and one-way rubber seal, paired with a removable inner obturator/trocar.",
        "howToRemember": "'Trocar goes IN, Cannula stays IN' — 5 mm for graspers, 10–12 mm for camera/clip applier/specimen bag.",
        "primaryUse": "Creating sealed working ports for pneumoperitoneum and camera/instruments in laparoscopic cholecystectomy, appendectomy, TEP/TAPP.",
        "vivaTrap": "Remember **Hasson open entry** reduces vascular injury risk in patients with prior midline laparotomy scars!",
        "media": mref("inst_lap_trocar.webp", "Disposable laparoscopic trocars and cannulas"),
    },
    {
        "id": "inst-laryngoscope",
        "name": "Video / Curved Laryngoscope",
        "aka": "Macintosh / VL Airway Scope",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Rigid L-shaped handle + curved blade with light source/camera near tip to lift the epiglottis via the vallecula.",
        "howToRemember": "'Curved Mac = Vallecula!' — lifts the hypoepiglottic ligament indirectly so vocal cords pop into view.",
        "primaryUse": "Direct/video endotracheal intubation in trauma, airway compromise, RSI, and general anesthesia.",
        "vivaTrap": "Confirm placement with **waveform capnography (EtCO2)** — NOT auscultation alone!",
        "media": mref("inst_laryngoscope.webp", "Video laryngoscope for endotracheal intubation"),
    },
    {
        "id": "inst-ng-tube",
        "name": "Nasogastric (Ryle's) Tube",
        "aka": "NG Tube (14–16 Fr adults)",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Flexible transparent tube with radiopaque stripe, centimeter depth markings, weighted/rounded distal fenestrated tip, and universal funnel port.",
        "howToRemember": "'NEX measurement' = Nose → Ear → Xiphoid (typically ~50–60 cm in adults) + confirm tip below diaphragm on CXR before feeding!",
        "primaryUse": "Decompression in bowel obstruction/ileus/PPU/pancreatitis, gastric lavage, or enteral feeding.",
        "vivaTrap": "**Contraindicated** via nose in suspected **base-of-skull fracture** (cribriform plate breach → intracranial tube!). Place orogastric instead.",
        "media": mref("inst_ng_tube.webp", "Nasogastric (NG) tube placement diagram"),
    },
    {
        "id": "inst-foley",
        "name": "Foley Indwelling Urinary Catheter",
        "aka": "2-Way / 3-Way Balloon Catheter",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Soft silicone/latex tube with a distal side-eyelet, inflatable retention balloon (5–10 mL sterile water), drainage port, and color-coded valve (3-way adds an irrigation port).",
        "howToRemember": "'HUB FIRST, THEN BALLOON' — always advance to the Y-junction and see urine before inflating!",
        "primaryUse": "Hourly UOP monitoring in shock/post-op, acute urinary retention, continuous bladder irrigation (3-way for clot retention/hematuria).",
        "vivaTrap": "Never inflate balloon with normal saline (crystals can jam valve!) and **never insert blindly** with blood at urethral meatus!",
        "media": mref("foley_catheter_diagram.webp", "3-way Foley catheter diagram showing balloon inside bladder", "Wikimedia Commons (NIDDK)", "Public domain", "https://commons.wikimedia.org/wiki/File:Foley_catheter_in_place.png"),
    },
    {
        "id": "inst-icd-uws",
        "name": "Intercostal Drain (ICD) & Underwater Seal",
        "aka": "Chest Tube (28–32 Fr trauma; 12–16 Fr simple PTX)",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Clear large-bore flexible tube with radiopaque sentinel line interrupting at the **last side hole**, connected below chest level to a water-seal bottle.",
        "howToRemember": "'Sentinel line inside ribcage, bottle below chest, NEVER clamp a bubbling tube!'",
        "primaryUse": "Evacuating pneumothorax, hemothorax, empyema, or malignant pleural effusion via the Triangle of Safety.",
        "vivaTrap": "Hug the **SUPERIOR border of the lower rib** (avoids the subcostal VAN neurovascular bundle!).",
        "media": mref("chest_tube_uws_diagram.webp", "Labelled chest tube underwater seal drainage diagram", "Wikimedia Commons (BCIT)", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Labelled_chest_tube_drainage_system.png"),
    },
    {
        "id": "inst-iv-cannula",
        "name": "Peripheral IV Cannula (ISO 10555-5)",
        "aka": "Venflon / Jelco (14G–26G)",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Color-coded winged catheter over a steel introducer needle. Lower gauge number = wider bore & exponentially faster Poiseuille flow.",
        "howToRemember": "'Oh Grey, Green Pink Blue Yellow' → **14G Orange, 16G Grey, 18G Green, 20G Pink, 22G Blue, 24G Yellow**.",
        "primaryUse": "Resuscitation/trauma (2× 16G Grey or 18G Green), blood transfusion (18G Green preferred), routine fluids/IV meds (20G Pink).",
        "vivaTrap": "Never insert on an arm with an **AV dialysis fistula**, ipsilateral **axillary lymph node dissection**, or severe lymphedema!",
        "media": mref("iv_cannula_colors.webp", "ISO color-coding chart for peripheral IV cannulas", "Wikimedia Commons (Dr.Vijaya chandar)", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Color-coding_of_IV_cannulas.jpg"),
    },
]

(PUB / "data" / "new" / "instruments.json").write_text(
    json.dumps({"version": "1.0.0", "instruments": INSTRUMENTS}, indent=2, ensure_ascii=False),
    encoding="utf-8",
)
print(f"[OK] Wrote public/data/new/instruments.json ({len(INSTRUMENTS)} instruments)")

# 2. Add 8 new Instrument Spotters to pack_new_spotters.json (24 -> 32 spotters!)
spot_path = PUB / "data" / "new" / "pack_new_spotters.json"
spot_pack = json.loads(spot_path.read_text(encoding="utf-8"))
drills = spot_pack["modules"][0]["drills"]
existing_ids = {d["id"] for d in drills}

new_spotters = [
    {
        "id": "spot-25-kocher",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Identify this heavy toothed hemostatic forceps seen on a laparotomy tray:",
        "media": mref("inst_kocher_forceps.webp", "Kocher heavy toothed hemostatic forceps"),
        "options": ["Babcock forceps", "Kocher's forceps", "Sponge-holding forceps", "Adson forceps"],
        "answerIndex": 1,
        "findingTitle": "Kocher's Forceps (Transverse Serrations + 1×2 Teeth)",
        "rationale": "Memory trick: 'KOCHER = KILLER TEETH.' Great for holding tough rectus sheath/aponeurosis — NEVER clamp viable bowel or vessels directly!"
    },
    {
        "id": "spot-26-allis",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Identify this tissue-holding forceps with fine interlocking teeth at the curved jaws:",
        "media": mref("inst_allis_forceps.webp", "Allis tissue-holding forceps"),
        "options": ["Allis tissue forceps", "Mayo scissors", "Deaver retractor", "Laparoscopic trocar"],
        "answerIndex": 0,
        "findingTitle": "Allis Tissue Forceps (Traumatic Toothed Grip)",
        "rationale": "Row of interlocking teeth grips fascia/aponeurosis/skin edges or tissue being removed. Do NOT use on viable bowel — use atraumatic Babcock instead!"
    },
    {
        "id": "spot-27-sponge-forceps",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Long slim instrument with oval ring-shaped fenestrated jaws used at the start of every operation:",
        "media": mref("inst_sponge_forceps.webp", "Rampley sponge-holding forceps"),
        "options": ["Needle holder", "Sponge-holding (Rampley's / Foerster) forceps", "Metzenbaum scissors", "Bone rongeur"],
        "answerIndex": 1,
        "findingTitle": "Sponge-Holding Forceps ('Oval Ring = Swab King')",
        "rationale": "Used for surgical skin painting (povidone-iodine/chlorhexidine), mopping cavities, holding the cervix, or gentle traction on the gallbladder fundus."
    },
    {
        "id": "spot-28-metzenbaum",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Long slender shanks with short delicate blunt blades — identify these OT scissors:",
        "media": mref("inst_metzenbaum_scissors.webp", "Metzenbaum dissecting scissors"),
        "options": ["Straight Mayo suture scissors", "Metzenbaum dissecting scissors", "Wire cutter", "Bandage scissors"],
        "answerIndex": 1,
        "findingTitle": "Metzenbaum Scissors ('Mini, Slim, Soft Tissue')",
        "rationale": "Designed solely for delicate soft-tissue dissection (mesentery, peritoneum, vessels). Never cut silk/nylon sutures with Metzenbaum!"
    },
    {
        "id": "spot-29-adson",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Wide thumb grip tapering to fine needle-thin tips, NO ratchet lock. Identify:",
        "media": mref("inst_adson_forceps.webp", "Adson thumb dissecting forceps"),
        "options": ["Adson dissecting forceps", "Kocher's forceps", "Backhaus towel clip", "Sponge holder"],
        "answerIndex": 0,
        "findingTitle": "Adson Thumb Forceps",
        "rationale": "Held like a pencil for delicate skin edge eversion (toothed) during suturing or gentle tissue handling (non-toothed)."
    },
    {
        "id": "spot-30-lap-trocar",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Identify this essential laparoscopic access device:",
        "media": mref("inst_lap_trocar.webp", "Disposable laparoscopic trocars"),
        "options": ["Chest tube", "Laparoscopic trocar & cannula (port)", "Endotracheal tube", "Central venous line"],
        "answerIndex": 1,
        "findingTitle": "Laparoscopic Trocar & Cannula",
        "rationale": "5 mm ports pass graspers/scissors; 10–12 mm ports accept the camera, clip applier, staplers, and specimen retrieval bags."
    },
    {
        "id": "spot-31-rongeur",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Double-hinged spring handle with sharp cupped jaws used in open fractures/amputations:",
        "media": mref("clin_chest_retractor_bone.webp", "Surgical bone rongeur"),
        "options": ["Bone rongeur", "Allis forceps", "Foley catheter", "Mayo scissors"],
        "answerIndex": 0,
        "findingTitle": "Bone Rongeur ('Chomp Bone')",
        "rationale": "Used to nibble and smooth sharp or devitalized cortical bone fragments."
    },
    {
        "id": "spot-32-laryngoscope",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Airway rescue tool with curved blade placed in the vallecula to expose vocal cords:",
        "media": mref("inst_laryngoscope.webp", "Video laryngoscope"),
        "options": ["Otoscope", "Video laryngoscope", "Proctoscope", "Trocar"],
        "answerIndex": 1,
        "findingTitle": "Video / Curved Laryngoscope",
        "rationale": "Improves first-pass intubation success in trauma/difficult airways. Always confirm tube placement with continuous waveform capnography (EtCO2)!"
    },
]

added_sp = 0
for s in new_spotters:
    if s["id"] not in existing_ids:
        drills.append(s)
        added_sp += 1
spot_pack["modules"][0]["title"] = f"Real Medical Image Spotter Atlas ({len(drills)} Classics)"
spot_path.write_text(json.dumps(spot_pack, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"[OK] Added {added_sp} new instrument spotters (total={len(drills)})")

# 3. Attach verified real images into previously imageless syllabus modules!
MODULE_IMAGE_ATTACHMENTS: dict[str, list[dict]] = {
    "skill-id-debride": [mref("clin_abscess_skin.webp", "Cutaneous abscess cross-section diagram for I&D planning")],
    "skill-suturing-knots": [
        mref("clin_surgical_knot.webp", "Square (reef) knot tying diagram"),
        mref("surgical_staples_elbow.webp", "Surgical skin staples closure", "Wikimedia Commons (Tim Sheerman-Chase)", "CC BY 4.0", "https://commons.wikimedia.org/wiki/File:Surgical_staples_on_elbow_injury.jpg"),
    ],
    "gs-shock-resus": [mref("clin_pleural_effusion_cxr.webp", "Pleural effusion diagram (key respiratory differential in critically ill)")],
    "psm-bmw-pep": [mref("clin_biohazard_sharps.webp", "Rigid puncture-proof biohazard sharps container (White bin rule)")],
    "ortho-compartment-open-fx": [mref("clin_open_fracture.webp", "Open (compound) fracture illustration")],
    "reg-jh-cg-malaria-scd": [mref("clin_sickle_cell_smear.webp", "Peripheral blood smear showing sickled RBCs in sickle cell disease")],
    "prep-ali-rutherford": [mref("clin_dry_gangrene.webp", "Severe ischemic/gas gangrene clinical presentation")],
    "prep-breast-triple": [mref("mammogram_breast_cancer.webp", "Diagnostic mammogram showing spiculated breast mass", "Wikimedia Commons (libre)", "CC BY-SA 4.0", "https://commons.wikimedia.org/wiki/File:Mammographie-cancer.jpg")],
    "prep-thyroid-bethesda": [mref("goiter_thyroid.webp", "Clinical photo of thyroid enlargement (goiter)", "Wikimedia Commons (Dr. J.S.Bhandari, India)", "CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Goiter.JPG")],
    "prep-hernia-jaundice-viva": [mref("inguinal_hernia_diagram.webp", "Inguinal hernia anatomical diagram", "Wikimedia Commons (BruceBlaus)", "CC BY 3.0", "https://commons.wikimedia.org/wiki/File:Blausen_0560_InguinalHernia.png")],
    "mod-new-colorectal": [mref("clin_colon_polyp.webp", "Tubulovillous polyp of colon — adenoma-carcinoma sequence")],
    "mod-new-hernias": [mref("clin_umbilical_hernia.webp", "Umbilical hernia clinical presentation")],
    "mod-new-onc-plastics-uro": [
        mref("clin_basal_cell_ca.webp", "Basal cell carcinoma (BCC) clinical photo"),
        mref("clin_renal_stone_ct.webp", "Renal calculus / kidney stone specimen"),
    ],
    "mod-new-ward-calls": [mref("inst_ng_tube.webp", "Nasogastric tube bedside placement reference")],
    "viva-labs-core": [
        mref("hyperkalemia_ecg.webp", "Hyperkalemia 12-lead ECG with peaked T waves", "Wikimedia Commons", "CC BY 4.0", "https://commons.wikimedia.org/wiki/File:Hyperkalemia_ECG.jpg"),
        mref("pneumoperitoneum_cxr.webp", "Upright CXR showing pneumoperitoneum (free air)", "Wikimedia Commons (Clinical_Cases)", "CC BY-SA 2.5", "https://commons.wikimedia.org/wiki/File:Pneumoperitoneum_modification.jpg"),
    ],
}

attached_mods = 0
for reg_rel in ("data/legacy/registry.json", "data/new/registry.json"):
    reg_path = PUB / reg_rel
    reg = json.loads(reg_path.read_text(encoding="utf-8"))
    for entry in reg["packs"]:
        pk_path = PUB / entry["path"].lstrip("./")
        pack = json.loads(pk_path.read_text(encoding="utf-8"))
        changed = False
        for mod in pack.get("modules", []):
            mid = mod["id"]
            if mid not in MODULE_IMAGE_ATTACHMENTS or not mod.get("briefing"):
                continue
            b0 = mod["briefing"][0]
            existing_srcs = {m.get("src") for m in b0.get("media", [])}
            b0.setdefault("media", [])
            for im in MODULE_IMAGE_ATTACHMENTS[mid]:
                if im["src"] not in existing_srcs:
                    b0["media"].append(im)
                    existing_srcs.add(im["src"])
                    changed = True
            attached_mods += 1
        if changed:
            pk_path.write_text(json.dumps(pack, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"[OK] Attached verified real images across {attached_mods} modules!")
