#!/usr/bin/env python3
"""Wire JR1/JR2 Missing & Light Gems pack (4 modules), 11 verified WebPs,
8 verified YouTube videos (fixed trach video KW0eSGFfc4c), Day 1 Vitals + Trach/ICD/CVC
playbooks, OT instrument photos on Day 1 skills, registry.json & abbreviations.json."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
DATA = PUB / "data"
NEW = DATA / "new"
IMG_DST = PUB / "images"

CAND_DIR = Path(r"C:\Users\Tushar\.gemini\antigravity\brain\51c2988d-412c-46d0-9376-729a702309bf\scratch\gems_candidates")
VID_META = json.loads(Path(r"C:\Users\Tushar\.gemini\antigravity\brain\51c2988d-412c-46d0-9376-729a702309bf\scratch\gems_videos_verified.json").read_text(encoding="utf-8"))

# Replace mismatched vid-trach-care with genuine oEmbed-verified tracheostomy care video
for rec in VID_META:
    if rec["id"] == "vid-trach-care":
        rec["youtubeId"] = "KW0eSGFfc4c"
        rec["author"] = "Level Up RN"
        rec["ytTitle"] = "Tracheostomy Care and Suctioning - Clinical Nursing Skills"

# 1. Copy 11 visually verified WebPs
meta_raw = json.loads((CAND_DIR / "meta.json").read_text(encoding="utf-8"))
meta_map = {}
for lst in meta_raw.values():
    for it in lst:
        meta_map[it["file"]] = it

COPY_MAP = [
    ("gm_bp_1.webp", "gm_bp_monitor.webp", "Automated digital blood pressure monitor and upper-arm cuff displaying systolic/diastolic BP and pulse rate", False),
    ("gm_oximeter_1.webp", "gm_pulse_oximeter.webp", "Fingertip pulse oximeter displaying peripheral oxygen saturation (SpO2) and pulse rate", False),
    ("gm_vac_1.webp", "gm_npwt_vac.webp", "Negative pressure wound therapy (NPWT / KCI Wound VAC) black reticulated foam application", False),
    ("gm_prolapse_1.webp", "gm_rectal_prolapse_diagram.webp", "Three-stage sagittal diagram of rectal intussusception and full-thickness rectal prolapse", False),
    ("gm_stone_1.webp", "gm_ureteric_stone_ct.webp", "Non-contrast axial CT abdomen demonstrating a small left ureteric calculus (arrow)", False),
    ("gm_raynaud_1.webp", "gm_raynaud_hand.webp", "Clinical photograph of Raynaud phenomenon showing sharp ischemic pallor/cyanosis of distal digits", False),
    ("gm_hiatal_1.webp", "gm_hiatal_hernia_diagram.webp", "Diagram comparing normal esophageal hiatus anatomy with sliding hiatal hernia", True),
    ("gm_sleeve_1.webp", "gm_sleeve_gastrectomy.webp", "3D illustration demonstrating vertical sleeve gastrectomy pouch and resected stomach", False),
    ("gm_wagner_1.webp", "gm_diabetic_heel_ulcer.webp", "Clinical photograph of a neuropathic diabetic plantar heel ulcer", False),
    ("gm_cdiff_1.webp", "gm_cdiff_colon.webp", "Gross colectomy specimen demonstrating classic yellow-tan pseudomembranes of Clostridioides difficile colitis", False),
    ("gm_trach_1.webp", "gm_trach_vs_cric_diagram.webp", "Laryngeal anatomy diagram contrasting cricothyroid membrane (A) vs tracheostomy tracheal rings (B)", True),
]

copied: dict[str, dict] = {}
for sfn, dfn, alt, uncropped in COPY_MAP:
    shutil.copy2(CAND_DIR / sfn, IMG_DST / dfn)
    m = meta_map[sfn]
    obj = {
        "src": f"./images/{dfn}",
        "alt": alt,
        "sourceName": f"Wikimedia Commons ({m.get('artist') or 'Commons'})",
        "license": m["license"],
        "attributionUrl": m["attributionUrl"],
    }
    if uncropped:
        obj["preserveUncropped"] = True
    copied[dfn] = obj
print(f"Copied {len(copied)} new WebP images")

def find_existing_media(fname: str) -> dict:
    for p in list(NEW.glob("*.json")) + list((DATA / "legacy").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        found = []
        def walk(o):
            if isinstance(o, dict):
                if o.get("src") == f"./images/{fname}" and o.get("attributionUrl"):
                    found.append(o)
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for x in o: walk(x)
        walk(d)
        if found:
            return {k: found[0][k] for k in ("src","alt","sourceName","license","attributionUrl","preserveUncropped","caption") if k in found[0]}
    raise RuntimeError(f"Could not find metadata for {fname}")

def find_inst_media(fname: str) -> dict:
    inst = json.loads((NEW / "instruments.json").read_text(encoding="utf-8"))
    for it in inst["instruments"]:
        md = it.get("media", {})
        if md.get("src") == f"./images/{fname}":
            return {
                "src": md["src"],
                "alt": f"{it['name']} — {it.get('howToIdentify', '')[:90]}",
                "sourceName": md.get("sourceName", "Wikimedia Commons"),
                "license": md.get("license", "CC BY-SA"),
                "attributionUrl": md.get("attributionUrl", "https://commons.wikimedia.org"),
                "caption": f"{it['name']}: {it.get('howToRemember', '')[:110]}",
            }
    return find_existing_media(fname)

# 2. Wire media into pack_new_jr1_jr2_gems.json & register
gp = NEW / "pack_new_jr1_jr2_gems.json"
gpack = json.loads(gp.read_text(encoding="utf-8"))
MOD_MEDIA = {
    "mod-jr2-ward-icu-skills": [
        copied["gm_trach_vs_cric_diagram.webp"],
        copied["gm_npwt_vac.webp"],
        copied["gm_cdiff_colon.webp"],
        find_existing_media("chest_tube_uws_diagram.webp"),
        find_existing_media("diag_cvc_diagram.webp"),
    ],
    "mod-jr2-gi-hernia-hpbgems": [
        copied["gm_rectal_prolapse_diagram.webp"],
        copied["gm_hiatal_hernia_diagram.webp"],
        copied["gm_sleeve_gastrectomy.webp"],
        find_existing_media("clin_pilonidal_abscess.webp"),
    ],
    "mod-jr2-trauma-vasc-uro": [
        copied["gm_ureteric_stone_ct.webp"],
        copied["gm_raynaud_hand.webp"],
        copied["gm_diabetic_heel_ulcer.webp"],
        find_existing_media("diabetic_foot_ulcer.webp"),
    ],
    "mod-jr2-paperwork-exam": [
        copied["gm_bp_monitor.webp"],
        find_existing_media("day1_blood_transfusion.webp"),
        find_existing_media("day1_ecg_placement.webp"),
    ],
}
for mod in gpack["modules"]:
    mod["briefing"][0]["media"] = MOD_MEDIA[mod["id"]]
gp.write_text(json.dumps(gpack, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

reg_p = NEW / "registry.json"
reg = json.loads(reg_p.read_text(encoding="utf-8"))
if not any(p["packId"] == "pack_new_jr1_jr2_gems" for p in reg["packs"]):
    reg["packs"].append({
        "packId": "pack_new_jr1_jr2_gems",
        "title": "JR1/JR2 Missing & Light Gems — Ward/ICU, GI, Trauma/Stone & Paperwork",
        "priority": "P5",
        "path": "./data/new/pack_new_jr1_jr2_gems.json",
        "origin": "new",
        "expectedModules": 4,
        "summary": "LA max doses, trach care/decannulation, NPWT/VAC, ICD/CVC removal, ARDSnet, C. diff, Ochsner-Sherren, rectal prolapse, rare hernias, GERD, BCLC, bariatric, NEXUS/Canadian C-spine, AAST liver/kidney, Wagner/WIfI, Buerger/Raynaud, PCNL/URS/ESWL, op notes & DNB long/short cases."
    })
    reg_p.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("REGISTERED pack_new_jr1_jr2_gems")

# 3. Add 8 verified videos to videos.json
vid_p = NEW / "videos.json"
vdata = json.loads(vid_p.read_text(encoding="utf-8"))
existing_vids = {v["id"]: v for v in vdata["videos"]}

NEW_VID_EXTRAS = {
    "vid-vitals-bp-osce": {
        "durationLabel": "6–9 min",
        "storyboard": [{"step": 1, "title": "Correct Cuff Size & Korotkoff Sounds", "caption": "Cuff bladder covers ≥80% arm circumference; arm supported at heart level; palpate systolic estimate first to avoid auscultatory gap.", "image": "./images/gm_bp_monitor.webp"}],
        "checkpoint": {"prompt": "What happens if you use a blood pressure cuff that is TOO SMALL on a large arm?", "options": ["Falsely HIGH BP reading", "Falsely LOW BP reading", "No change", "Disables pulse oximetry"], "answerIndex": 0, "rationale": "An undersized cuff requires higher pressure to compress the brachial artery → **falsely elevated BP**!"},
    },
    "vid-observations-news2": {
        "durationLabel": "7–11 min",
        "storyboard": [{"step": 1, "title": "Complete 6-Parameter NEWS2 Charting", "caption": "RR (count silently 60 s!), SpO2, Room Air vs O2, SBP, HR, ACVPU, Temp + CRT & urine output.", "image": "./images/gm_pulse_oximeter.webp"}],
        "checkpoint": {"prompt": "Which **single parameter score** on NEWS2 mandates an urgent bedside clinician review even if total score is 3?", "options": ["Any single parameter scoring 3 (Red!)", "Only total ≥15", "Score of 1", "Score of 0"], "answerIndex": 0, "rationale": "NEWS2 **single red score = 3** OR **aggregate ≥5–6** requires urgent review; **≥7** triggers emergency critical-care escalation!"},
    },
    "vid-chest-tube-removal": {
        "durationLabel": "4–8 min",
        "storyboard": [{"step": 1, "title": "Remove on Full Expiration / Valsalva", "caption": "Confirm <100–200 mL/24h serous output, zero air leak, and expanded lung on CXR before swift removal + occlusive seal.", "image": "./images/chest_tube_uws_diagram.webp"}],
        "checkpoint": {"prompt": "Best patient breathing phase when swiftly pulling a chest tube (ICD)?", "options": ["Deep inspiration", "Full expiration / gentle Valsalva", "Coughing hard", "During open mouth gasp"], "answerIndex": 1, "rationale": "Positive intrathoracic pressure prevents air from rushing into the pleural cavity!"},
    },
    "vid-trach-care": {
        "durationLabel": "6–10 min",
        "storyboard": [{"step": 1, "title": "Inner Cannula, Cuff Check & Emergency Rule", "caption": "Keep cuff 20–30 cmH2O and spare tube/obturator/AMBU at bedside. NEVER blindly push a dislodged <7-day fresh tracheostomy!", "image": "./images/gm_trach_vs_cric_diagram.webp"}],
        "checkpoint": {"prompt": "A fresh POD-3 tracheostomy dislodges with dropping SpO2. Safest airway move?", "options": ["Force it back in blindly", "100% O2 + call senior/ENT + oral ETT intubation!", "Wait 2 hours", "Place NG tube into stoma"], "answerIndex": 1, "rationale": "Fresh tracts (<7–10 days) are immature — blind pushing creates a fatal false pretracheal passage!"},
    },
    "vid-vac-dressing": {
        "durationLabel": "4–8 min",
        "storyboard": [{"step": 1, "title": "Check Absolute Contraindications First", "caption": "Set −125 mmHg typically; change foam every 48–72 h. NEVER apply over malignancy, bare vessels, or untreated enteric fistula!", "image": "./images/gm_npwt_vac.webp"}],
        "checkpoint": {"prompt": "Which wound is an ABSOLUTE contraindication to NPWT / VAC foam?", "options": ["Clean debrided tibial soft-tissue wound", "Exposed major blood vessel or active wound malignancy", "STSG bolster", "Dehisced laparotomy wound over intact fascia"], "answerIndex": 1, "rationale": "VAC suction over exposed arteries or bowel risks catastrophic hemorrhage or enterocutaneous fistula!"},
    },
    "vid-cvc-removal": {
        "durationLabel": "4–7 min",
        "storyboard": [{"step": 1, "title": "Flat/Trendelenburg + Airtight Occlusion", "caption": "Pull during expiration/hum with patient supine/head-down; press 5–10 min + seal with occlusive dressing to prevent air embolism.", "image": "./images/diag_cvc_diagram.webp"}],
        "checkpoint": {"prompt": "Sudden cough, hypoxia & 'mill-wheel' murmur right after removing an IJ central line → immediate position?", "options": ["Sit upright 90°", "Left lateral decubitus + Trendelenburg (Durant maneuver) + 100% O2!", "Prone flat", "Walking test"], "answerIndex": 1, "rationale": "Traps venous air bubble in the RV apex away from the pulmonary outflow tract!"},
    },
    "vid-nissen-fundo": {
        "durationLabel": "8–15 min",
        "storyboard": [{"step": 1, "title": "Hiatal Closure + Floppy 360° Wrap", "caption": "Choose Nissen (360°) for normal esophageal motility vs Toupet (270°) for weak motility.", "image": "./images/gm_hiatal_hernia_diagram.webp"}],
        "checkpoint": {"prompt": "Which wrap is preferred for GERD when esophageal manometry shows WEAK motility?", "options": ["Tight Nissen 360°", "Partial posterior Toupet 270°", "Esophagectomy", "No surgery ever"], "answerIndex": 1, "rationale": "Toupet 270° lowers post-op dysphagia and gas-bloat when motility is impaired."},
    },
    "vid-pcnl-urs": {
        "durationLabel": "4–8 min",
        "storyboard": [{"step": 1, "title": "Stone Size & Sepsis Triage", "caption": "Ureteric ≤10 mm: MET/URS · Renal 1–2 cm: ESWL/RIRS · >2 cm/staghorn: PCNL · Septic obstruction: STAT DJ stent / PCN!", "image": "./images/gm_ureteric_stone_ct.webp"}],
        "checkpoint": {"prompt": "First-line treatment for an obstructing ureteric stone WITH septic shock (pyonephrosis)?", "options": ["Emergent ESWL", "Urgent DJ stent or PCN drainage (+ IV antibiotics)!", "Oral tamsulosin", "Discharge home"], "answerIndex": 1, "rationale": "Pus under pressure must be decompressed before attempting definitive stone fragmentation!"},
    },
}

added_v = 0
for rec in VID_META:
    vid = rec["id"]
    if vid in existing_vids:
        continue
    ex = NEW_VID_EXTRAS[vid]
    vdata["videos"].append({
        "id": vid,
        "title": rec["title"],
        "category": rec["category"],
        "wing": rec["wing"],
        "sourceName": f"{rec['author']} (YouTube Embedded)",
        "licenseNote": "Verified oEmbed — embeds directly inside app + offline storyboard below.",
        "accessType": "youtube",
        "searchQuery": rec["searchQuery"],
        "durationLabel": ex["durationLabel"],
        "moduleIds": rec["moduleIds"],
        "chapters": [{"time": "00:00", "title": rec["ytTitle"][:60], "note": f"By {rec['author']}"}],
        "storyboard": ex["storyboard"],
        "checkpoint": ex["checkpoint"],
        "youtubeId": rec["youtubeId"],
    })
    added_v += 1
vid_p.write_text(json.dumps(vdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Videos: added {added_v} new (total {len(vdata['videos'])})")

# 4. Upgrade Day 1 (public/data/new/day1.json): add d1-vitals-news2 & d1-trach-icd-care + real instrument photos on existing cards!
d1_p = NEW / "day1.json"
d1 = json.loads(d1_p.read_text(encoding="utf-8"))
have_sk = {s["id"]: s for s in d1["skills"]}

def add_media_if_missing(sk: dict, md: dict) -> None:
    sk.setdefault("media", [])
    if not any(m.get("src") == md["src"] for m in sk["media"]):
        sk["media"].append(md)

def add_vid_if_missing(sk: dict, vid: str) -> None:
    sk.setdefault("videoIds", [])
    if vid not in sk["videoIds"]:
        sk["videoIds"].append(vid)

# Attach real instrument photos to existing Day 1 procedures
if "d1-suturing-knots" in have_sk:
    for fn in ("suture_packet.webp", "mayo_scissors.webp", "inst_adson_forceps.webp"):
        add_media_if_missing(have_sk["d1-suturing-knots"], find_inst_media(fn))
if "d1-abscess-dressing" in have_sk:
    for fn in ("inst_scalpel.webp", "inst_hemostat.webp", "inst_sponge_forceps.webp"):
        add_media_if_missing(have_sk["d1-abscess-dressing"], find_inst_media(fn))
    add_vid_if_missing(have_sk["d1-abscess-dressing"], "vid-local-anesthesia")
if "d1-airway-bvm" in have_sk:
    for fn in ("inst_laryngoscope.webp", "inst_ett.webp", "inst_lma_airway.webp", "inst_npa_airway.webp"):
        add_media_if_missing(have_sk["d1-airway-bvm"], find_inst_media(fn))
if "d1-bmw-nsi-pep" in have_sk:
    add_media_if_missing(have_sk["d1-bmw-nsi-pep"], find_existing_media("clin_biohazard_sharps.webp"))
    add_vid_if_missing(have_sk["d1-bmw-nsi-pep"], "vid-hand-hygiene-who")

# New Day-1 Skill: Complete Vital Signs & NEWS2
if "d1-vitals-news2" not in have_sk:
    d1["skills"].insert(0, {
        "id": "d1-vitals-news2",
        "order": 0,
        "tier": "Tier 1 — Every Shift",
        "category": "Sampling & Labs",
        "title": "Vital Signs, NEWS2 & Bedside Monitoring",
        "subtitle": "BP cuff sizing, silent RR 60 s, Temp, SpO2 caveats, CRT, AVPU/GCS, Pain & UOP",
        "gaugePill": "RR 12–20 · SpO2 ≥96% · SBP ≥111 · HR 51–90 · T 36.1–38°C",
        "bmwBin": "general",
        "bmwNote": "Wipe cuff, stethoscope & oximeter probe with 70% alcohol swab between every patient (IPC!).",
        "linkedModuleId": "mod-jr2-paperwork-exam",
        "targets": {"observed": 2, "supervised": 3, "independent": 15},
        "videoIds": ["vid-vitals-bp-osce", "vid-observations-news2"],
        "media": [
            {**copied["gm_bp_monitor.webp"], "caption": "Manual or validated cuff: bladder covers ≥80% arm circumference; arm supported at heart level."},
            {**copied["gm_pulse_oximeter.webp"], "caption": "SpO2 waveform must match pulse! Falsely normal in CO poisoning; low in cold vasoconstriction/nail polish."},
        ],
        "beforeYouTouch": [
            "Sanitize hands + stethoscope/probe (WHO 5 Moments).",
            "Confirm patient rested 5 min before BP; note whether on Room Air (21%) vs exact O2 L/min!",
            "Check AVPU / GCS & ask Pain score (0–10 NRS) right alongside numeric vitals."
        ],
        "tray": [
            "Validated manual sphygmomanometer (proper cuff size!) + stethoscope",
            "Pulse oximeter (adult/peds probe)",
            "Digital thermometer (oral/axillary/tympanic disposable cover)",
            "Watch with second hand (for silent 60-second RR & radial pulse)",
            "Torch (pupils) + Pain NRS chart + NEWS2 / TPR sheet"
        ],
        "steps": [
            "HR / Pulse: palpate radial artery 30 s (60 s if irregular!) — record rate, rhythm, volume & character (check carotid if BP <80 or shock!).",
            "Respiratory Rate (RR): count SILENTLY for 60 full seconds while keeping fingers on radial pulse (patients alter breathing if told!). Early sepsis alert if RR ≥22!",
            "Blood Pressure (BP): proper cuff width (≥40% arm circ), bladder ≥80%, heart level. Estimate systolic by palpation first, then inflate +20–30 mmHg & deflate 2–3 mmHg/s (Korotkoff I = SBP, V = DBP). Also check Shock Index = HR/SBP (≥0.9–1.0 = occult shock!).",
            "SpO2: warm dry finger, check good pulsatile waveform, ALWAYS document O2 flow (e.g., '96% on RA' vs '96% on 4L NC'!). Target 88–92% in known hypercapnic COPD.",
            "Temperature: digital oral/tympanic (note axillary reads ~0.5°C lower — fever ≥38.0°C / hypothermia <36.0°C = red flag!).",
            "Capillary Refill Time (CRT): press sternum or fingertip pulp 5 s & release — normal <2 seconds!",
            "Neuro (ACVPU / GCS 3–15) + Pain (0–10 NRS) + Urine Output (target ≥0.5 mL/kg/hr adults, ≥1 mL/kg/hr peds/electrical burns).",
            "Total NEWS2: Single parameter = 3 (Red) OR total ≥5–6 → urgent clinician review! Total ≥7 → EMERGENCY critical care / senior STAT!"
        ],
        "indianWardPitfalls": [
            "Never copy 'RR 18' blindly onto TPR charts — RR is the SINGLE earliest warning sign of sepsis, leak, PE & acidosis!",
            "SpO2 99% in an enclosed-space fire victim does NOT rule out lethal carbon monoxide (CO) poisoning — check ABG/COHb!",
            "Small cuff on obese arm = falsely HIGH BP; never skip Shock Index (HR 112 / BP 102 = SI 1.1 → occult shock!)."
        ]
    })

# New Day-1 Skill: Trach Care, ICD/CVC Removal, NPWT & LA Max Doses
if "d1-trach-icd-care" not in have_sk:
    d1["skills"].append({
        "id": "d1-trach-icd-care",
        "order": 15,
        "tier": "Tier 2 — Weekly",
        "category": "Wounds & OT",
        "title": "Trach Care, ICD/CVC Removal, VAC & LA Doses",
        "subtitle": "Safe bedside removal rules, fresh <7d trach trap, NPWT & lignocaine math",
        "gaugePill": "Ligno 4.5 / 7 mg/kg · VAC −125 mmHg · Trach cuff 20–30",
        "bmwBin": "yellow-red",
        "bmwNote": "Used suction tubing/catheter/CVC → Red · Soiled gauze/trach ties/VAC foam → Yellow · Suture blade/needle → White sharps",
        "linkedModuleId": "mod-jr2-ward-icu-skills",
        "targets": {"observed": 2, "supervised": 3, "independent": 5},
        "videoIds": ["vid-trach-care", "vid-chest-tube-removal", "vid-cvc-removal", "vid-vac-dressing"],
        "media": [
            find_inst_media("inst_tracheostomy.webp"),
            {**copied["gm_trach_vs_cric_diagram.webp"], "caption": "A = Cricothyroid membrane (emergency airway) · B = Tracheostomy rings 2–3 (elective/ICU)."},
            {**copied["gm_npwt_vac.webp"], "caption": "NPWT / VAC (−125 mmHg): NEVER over exposed vessels, bowel, untreated OM, or malignancy."},
            find_existing_media("chest_tube_uws_diagram.webp"),
            find_existing_media("diag_cvc_diagram.webp"),
        ],
        "beforeYouTouch": [
            "Check exact day post-tracheostomy (<7 days = IMMATURE tract — NEVER force blindly if dislodged!).",
            "Verify ICD removal criteria: <100–200 mL/24 h serous, ZERO air leak/bubbling, expanded CXR.",
            "Weigh patient before infiltrating local anesthetic (2% lignocaine = 20 mg/mL; plain max 4.5 mg/kg!)."
        ],
        "tray": [
            "Emergency tracheostomy kit at bedside (same size + 1 size smaller + obturator + AMBU + suction)",
            "Stitch cutter + petroleum/occlusive Vaseline gauze + sterile Tegaderm (for ICD/CVC removal)",
            "Sterile gloves, 2% chlorhexidine/alcohol swabs, 5 mL syringe (cuff check)",
            "Cuff manometer (target 20–30 cmH2O)"
        ],
        "steps": [
            "Tracheostomy Care: clean inner cannula regularly, suction briefly (<10–15 s, pre-oxygenate!), keep cuff 20–30 cmH2O, inspect stoma skin.",
            "Fresh (<7 d) Dislodged Trach: give 100% O2 to face + stoma, call ENT/anesthesia STAT, prepare ORAL ETT intubation — NO blind forcing!",
            "ICD Removal: cut suture cleanly, ask patient for FULL EXPIRATION / gentle Valsalva, pull swiftly in 1 smooth motion, seal immediately with occlusive Vaseline gauze + tape; check post-pull CXR if indicated.",
            "CVC Removal: lay patient SUPINE / slight Trendelenburg (NEVER sitting!), stop infusions, pull while patient exhales/hums, apply firm pressure 5–10 min, inspect tip intact, apply airtight dressing, keep flat 30 min.",
            "NPWT/VAC Check: confirm −125 mmHg continuous seal, intact foam count (record number of pieces!), change q48–72h."
        ],
        "indianWardPitfalls": [
            "Always count & record EVERY piece of black/white VAC foam removed so none is retained inside the wound!",
            "Sudden cough/desat/mill-wheel murmur after pulling an IJ CVC = venous air embolism → seal site + LEFT lateral Trendelenburg (Durant) + 100% O2!",
            "2% lignocaine plain max for 60 kg adult = ONLY 13.5 mL (270 mg) — keep 20% Intralipid location known in OT!"
        ]
    })

d1["skills"].sort(key=lambda x: x.get("order", 99))
d1_p.write_text(json.dumps(d1, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Day1 updated: {len(d1['skills'])} skills")

# 5. Merge new abbreviations
ab_p = DATA / "abbreviations.json"
ab = json.loads(ab_p.read_text(encoding="utf-8"))
by_key = {r[0].lower(): r for r in ab}

ADD_ABBR = [
    ["NPWT", "Negative Pressure Wound Therapy", "Surgery", "Controlled subatmospheric dressing (−125 mmHg); avoid exposed vessels/bowel"],
    ["VAC", "Vacuum-Assisted Closure", "Surgery", "Proprietary/common term for NPWT; record foam piece count every change!"],
    ["CLABSI", "Central Line-Associated Bloodstream Infection", "Guidelines", "Prevented by CHG prep, maximal sterile barrier & daily removal check"],
    ["PBW", "Predicted Body Weight", "Labs/Rad", "Calculated from HEIGHT (ARDSnet 6 mL/kg PBW tidal volume!)"],
    ["BCLC", "Barcelona Clinic Liver Cancer Staging", "Guidelines", "Guides HCC care: resection/RFA/transplant (0/A), TACE (B), systemic (C)"],
    ["TACE", "Transarterial Chemoembolization", "Surgery", "First-line locoregional therapy for BCLC Stage B intermediate HCC"],
    ["RFA", "Radiofrequency Ablation", "Surgery", "Curative thermal ablation for small (<3 cm) unresectable HCC"],
    ["GERD", "Gastroesophageal Reflux Disease", "Clinical", "Nissen (360°) vs Toupet (270° partial) fundoplication"],
    ["RYGB", "Roux-en-Y Gastric Bypass", "Surgery", "Bariatric surgery favoring severe GERD & T2DM; watch internal hernia/B1"],
    ["NEXUS", "National Emergency X-Radiography Utilization Study", "Guidelines", "5 clinical criteria to clear C-spine without imaging"],
    ["TAO", "Thromboangiitis Obliterans (Buerger's Disease)", "Clinical", "Young male smokers; corkscrew collaterals; Rx = quit tobacco!"],
    ["ESWL", "Extracorporeal Shock Wave Lithotripsy", "Surgery", "Non-invasive stone fragmentation (renal ≤1–2 cm non-lower-pole)"],
    ["URS", "Ureteroscopy (Semi-Rigid / Flexible)", "Surgery", "Endoscopic ureteric stone laser lithotripsy"],
    ["RIRS", "Retrograde Intrarenal Surgery", "Surgery", "Flexible ureteroscopy for renal calculi up to ~2 cm"],
    ["PCNL", "Percutaneous Nephrolithotomy", "Surgery", "Gold-standard for renal stones >2 cm or staghorn calculi"],
    ["MET", "Medical Expulsive Therapy", "Surgery", "Alpha-blocker (tamsulosin) aiding 5–10 mm ureteric stone passage"],
    ["NEWS2", "National Early Warning Score 2", "Guidelines", "6-vital bedside score; red=3 or total ≥5–6 → urgent review; ≥7 → STAT"],
    ["HOPI", "History of Presenting Illness", "Clinical", "Core chronological section of DNB/MS long-case presentation"],
    ["NRS", "Numeric Rating Scale (Pain 0–10)", "Clinical", "Standard bedside pain assessment documented with vital signs"],
    ["WIfI", "Wound, Ischemia, and foot Infection", "Guidelines", "SVS classification predicting 1-yr amputation risk in diabetic foot/CLTI"],
]
added_ab = 0
for row in ADD_ABBR:
    if row[0].lower() not in by_key:
        by_key[row[0].lower()] = row
        added_ab += 1
sorted_ab = sorted(by_key.values(), key=lambda r: r[0].lower())
ab_p.write_text(json.dumps(sorted_ab, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Abbreviations: added {added_ab}, total now {len(sorted_ab)}")
