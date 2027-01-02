#!/usr/bin/env python3
"""Add 6 comprehensive Day 1 playbooks (OT Hygiene, Handwashing/Gloving/ANTT,
Surgical Scrub/Gown, PPE Donning/Doffing, WHO Checklist/Prep/Draping,
Stethoscope/Pupils/O2 Devices, Glucometer/CBG/Tourniquet/ECG Paper Speed),
copy 15 visually verified WebP images (204 -> 219), add 9 oEmbed-verified videos
(68 -> 77), and merge 8 missing abbreviations (1,210 -> 1,218)."""
from __future__ import annotations

import json
import re
import shutil
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
DATA = PUB / "data"
NEW = DATA / "new"
IMG_DST = PUB / "images"

CAND = Path(r"C:\Users\Tushar\.gemini\antigravity\brain\51c2988d-412c-46d0-9376-729a702309bf\scratch\d1_hyg_candidates")
VID_META = json.loads(Path(r"C:\Users\Tushar\.gemini\antigravity\brain\51c2988d-412c-46d0-9376-729a702309bf\scratch\d1_hyg_videos_verified.json").read_text(encoding="utf-8"))

# Gather metadata from all 3 candidate JSONs
meta_all: dict[str, dict] = {}
for mf in ("meta.json", "meta_p2.json"):
    d = json.loads((CAND / mf).read_text(encoding="utf-8"))
    for lst in d.values():
        for it in lst:
            meta_all[it["file"]] = it
mwp = json.loads((CAND / "meta_wp.json").read_text(encoding="utf-8"))
for it in mwp.values():
    meta_all[it["file"]] = it

# Resolve exact Commons file URLs for wp_* entries (best effort)
UA = "JR1SurgeryQuestBot/1.0 (https://github.com/Justhere4emu/jr1-surgery-game; educational surgery trainer)"
def resolve_wp_meta(it: dict, wp_slug: str) -> dict:
    if not it["license"].startswith("CC BY-SA / PD"):
        return it
    try:
        d = json.loads(urllib.request.urlopen(urllib.request.Request(
            f"https://en.wikipedia.org/api/rest_v1/page/summary/{wp_slug}", headers={"User-Agent": UA}
        ), timeout=12).read().decode("utf-8"))
        src = (d.get("originalimage") or {}).get("source", "")
        fname = urllib.parse.unquote(src.split("/")[-1])
        if fname:
            ci = json.loads(urllib.request.urlopen(urllib.request.Request(
                "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
                    "action": "query", "format": "json", "titles": f"File:{fname}",
                    "prop": "imageinfo", "iiprop": "extmetadata",
                }), headers={"User-Agent": UA}
            ), timeout=12).read().decode("utf-8"))
            pg = list(ci["query"]["pages"].values())[0]
            if "missing" not in pg:
                ext = (pg.get("imageinfo") or [{}])[0].get("extmetadata", {})
                lic = (ext.get("LicenseShortName") or {}).get("value", "")
                art = re.sub(r"<[^>]+>", "", (ext.get("Artist") or {}).get("value", "Wikimedia Commons")).strip()[:100]
                if lic:
                    return {**it, "license": lic, "artist": art or "Wikimedia Commons", "attributionUrl": f"https://commons.wikimedia.org/wiki/File:{urllib.parse.quote(fname)}"}
    except Exception:
        pass
    return it

# 1. Copy 15 visually verified WebPs
COPY_MAP = [
    ("wp_handwash.webp", "d1_handwashing_soap.webp", "Handwashing technique with soap and running water (40–60 s when visibly soiled or C. diff)", False, "Hand_washing"),
    ("p2_handrub_1.webp", "d1_abhr_dispenser.webp", "Wall-mounted alcohol-based hand rub (ABHR) dispenser (20–30 s rub)", True, None),
    ("dh_gloves_1.webp", "d1_medical_glove.webp", "Clean disposable non-sterile examination glove", True, None),
    ("p2_gloves_sterile_1.webp", "d1_sterile_gloves_pack.webp", "Opening a sterile surgical glove packet without touching inner sterile surfaces", False, None),
    ("wp_scrub.webp", "d1_ot_scrubs.webp", "Standard clean surgical scrubs worn inside semi-restricted/restricted OT zones", True, "Scrubs_(clothing)"),
    ("wp_ot.webp", "d1_operating_theater.webp", "Modern operating theater layout with overhead lights, anesthesia workstation, and sterile table", False, "Operating_theater"),
    ("dh_n95_1.webp", "d1_n95_respirator.webp", "NIOSH-rated N95 particulate respirator used for airborne precautions (TB, aerosols)", False, None),
    ("wp_povidone.webp", "d1_povidone_prep.webp", "Pre-operative povidone-iodine skin antisepsis swab applied radially from center outward", False, "Povidone-iodine"),
    ("wp_steth.webp", "d1_stethoscope_modern.webp", "Modern acoustic dual-head stethoscope showing flat diaphragm (high-pitched) and cupped bell (low-pitched)", True, "Stethoscope"),
    ("dh_o2mask_1.webp", "d1_nrm_o2_mask.webp", "Non-rebreather oxygen mask (NRM) with inflated reservoir bag for high-flow 10–15 L/min O2", True, None),
    ("dh_venturi_1.webp", "d1_venturi_mask_chart.webp", "Color-coded Venturi air-entrainment mask chart showing fixed FiO2 (24–60%) and matching L/min flow", True, None),
    ("wp_glucometer.webp", "d1_glucometer_devices.webp", "Hospital and handheld capillary blood glucose (CBG) meters with test strips", False, "Glucose_meter"),
    ("p2_tourniquet_1.webp", "d1_venous_tourniquet.webp", "Disposable flat blue venous tourniquet applied proximal to antecubital fossa for phlebotomy", True, None),
    ("wp_cat.webp", "d1_arterial_tourniquet_demo.webp", "Windlass arterial tourniquet applied tightly proximal to severe limb bleeding (log exact time!)", False, "Tourniquet"),
    ("dh_ecggrid_1.webp", "d1_ecg_paper_grid.webp", "Standard 12-lead ECG on millimeter grid paper (25 mm/s speed, 10 mm/mV calibration)", True, None),
]

copied: dict[str, dict] = {}
for sfn, dfn, alt, uncropped, wp_slug in COPY_MAP:
    shutil.copy2(CAND / sfn, IMG_DST / dfn)
    m = meta_all[sfn]
    if wp_slug:
        m = resolve_wp_meta(m, wp_slug)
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
    print(f"COPIED {dfn} [{m['license']}]")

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
            return {k: found[0][k] for k in ("src","alt","sourceName","license","attributionUrl","preserveUncropped") if k in found[0]}
    raise RuntimeError(f"Missing media metadata for {fname}")

# 2. Add 9 oEmbed-verified videos to videos.json
vid_p = NEW / "videos.json"
vdata = json.loads(vid_p.read_text(encoding="utf-8"))
existing_vids = {v["id"]: v for v in vdata["videos"]}

NEW_VID_EXTRAS = {
    "vid-open-gloving": {
        "durationLabel": "4–7 min",
        "storyboard": [{"step": 1, "title": "Skin-to-Skin, Glove-to-Glove", "caption": "Pick up first glove by the folded INNER cuff only; slide gloved fingers under the second OUTER cuff.", "image": "./images/d1_sterile_gloves_pack.webp"}],
        "checkpoint": {"prompt": "When putting on the FIRST sterile glove (open technique), which part may your bare hand touch?", "options": ["The outer sterile palm", "The folded-back INNER cuff only!", "The fingertips", "The surgeon's gown front"], "answerIndex": 1, "rationale": "Bare skin touches ONLY the inside surface that will contact your skin!"},
    },
    "vid-ppe-don-doff": {
        "durationLabel": "5–8 min",
        "storyboard": [{"step": 1, "title": "N95 Seal Check & Reverse Doffing", "caption": "Donning: Gown → Mask/N95 → Eye shield → Gloves. Doffing: Gloves → Gown → Hand hygiene → Eye → Mask (straps only!) → Hand hygiene.", "image": "./images/d1_n95_respirator.webp"}],
        "checkpoint": {"prompt": "Which PPE item is removed **FIRST** during standard doffing (most contaminated)?", "options": ["N95 mask", "Eye goggles", "Gloves!", "Scrub cap"], "answerIndex": 2, "rationale": "Gloves carry the highest bioburden — peel off carefully without snapping, then gown, hygiene, eye, mask (by straps), hygiene!"},
    },
    "vid-who-checklist": {
        "durationLabel": "5–9 min",
        "storyboard": [{"step": 1, "title": "Three Mandatory OT Pauses", "caption": "Sign In (pre-induction), Time Out (pre-incision — abx ≤60 min!), Sign Out (pre-exit — counts & 10% NBF specimen!).", "image": "./images/d1_operating_theater.webp"}],
        "checkpoint": {"prompt": "During which WHO pause are surgical antibiotic prophylaxis (≤60 min) and patient identity/site confirmed before skin incision?", "options": ["Sign In", "Time Out!", "Sign Out", "Next morning ward round"], "answerIndex": 1, "rationale": "Time Out is the final hard stop right before the scalpel touches skin!"},
    },
    "vid-skin-prep-draping": {
        "durationLabel": "5–9 min",
        "storyboard": [{"step": 1, "title": "Center-Out & Dry Before Cautery", "caption": "Prep clean-to-dirty; allow 2% CHG–70% alcohol to air dry fully (≥3 min) before firing electrocautery (OT fire risk!).", "image": "./images/d1_povidone_prep.webp"}],
        "checkpoint": {"prompt": "Critical OT safety step after prepping skin with 2% CHG–70% alcohol before turning on monopolar cautery?", "options": ["Blot dry with sterile gauze and fire immediately", "Allow full air-drying (≥3 min) so alcohol vapor dissipates (prevents OT flash fire!)", "Pour extra saline over alcohol", "Leave pools in the umbilicus"], "answerIndex": 1, "rationale": "Pooled/wet alcohol ignites instantly from electrocautery sparks under drapes!"},
    },
    "vid-o2-devices": {
        "durationLabel": "5–9 min",
        "storyboard": [{"step": 1, "title": "Match Device to Target SpO2", "caption": "NC 1–6 L (24–44%) · Simple mask 5–10 L (min 5 L!) · NRM 10–15 L (~85–95%) · Venturi fixed FiO2 (COPD 24–28%!).", "image": "./images/d1_venturi_mask_chart.webp"}],
        "checkpoint": {"prompt": "Why must a Simple Face Mask NEVER run below **5 L/min**?", "options": ["It turns off automatically", "Patient rebreathes exhaled CO2 inside the mask!", "Causes immediate O2 toxicity", "Freezes the tubing"], "answerIndex": 1, "rationale": "Below 5 L/min, flow is too low to flush exhaled CO2 out of the mask dead space."},
    },
    "vid-stethoscope-basics": {
        "durationLabel": "5–8 min",
        "storyboard": [{"step": 1, "title": "Diaphragm vs Bell & Angle Forward", "caption": "Angle earpieces anteriorly along ear canal; diaphragm (firm) = high-pitched; bell (light!) = low-pitched (S3/S4/murmurs/bruits).", "image": "./images/d1_stethoscope_modern.webp"}],
        "checkpoint": {"prompt": "Pressing the stethoscope **bell** HARD onto the chest causes it to:", "options": ["Amplify S3/S4", "Stretch the skin into a diaphragm — missing low-pitched sounds!", "Improve ear seal", "Double heart rate"], "answerIndex": 1, "rationale": "Always rest the bell with **light skin contact** to hear low-pitched sounds (S3, S4, mitral stenosis rumble)!"},
    },
    "vid-pupils-rapd": {
        "durationLabel": "4–7 min",
        "storyboard": [{"step": 1, "title": "Swinging Flashlight Test", "caption": "Check size, symmetry, direct & consensual reflexes, then swing penlight q2–3 s — paradoxical dilation = RAPD (optic nerve injury!).", "image": "./images/hyphema_eye.webp"}],
        "checkpoint": {"prompt": "In a head-trauma patient, a **fixed dilated unilateral pupil** points urgently to:", "options": ["Normal sleepiness", "Uncal (transtentorial) herniation compressing CN III (EDH/SDH emergency!)", "Simple conjunctivitis", "Dehydration"], "answerIndex": 1, "rationale": "Urgent neurosurgical emergency — notify senior, check GCS/CT head immediately!"},
    },
    "vid-glucometer-cbg": {
        "durationLabel": "5–8 min",
        "storyboard": [{"step": 1, "title": "Side of Pulp & Wipe 1st Drop", "caption": "Prick the lateral fingertip pulp (less painful), wipe away the 1st drop (tissue fluid!), apply 2nd drop to strip.", "image": "./images/d1_glucometer_devices.webp"}],
        "checkpoint": {"prompt": "Why should you **wipe away the first drop** of capillary blood during a CBG finger-prick?", "options": ["Saves test strips", "Avoids dilution by tissue fluid/alcohol residue that skews the reading!", "Stops bleeding faster", "Prevents hypoglycemia"], "answerIndex": 1, "rationale": "Excess alcohol or squeezed interstitial fluid alters the capillary glucose value!"},
    },
    "vid-ecg-speed-boxes": {
        "durationLabel": "5–8 min",
        "storyboard": [{"step": 1, "title": "25 mm/s · 10 mm/mV Calibration", "caption": "1 small box = 0.04 s (1 mm) · 1 large box = 0.20 s (5 mm) · Regular HR = 300 ÷ large boxes · Irregular HR = QRS in 10 s × 6.", "image": "./images/d1_ecg_paper_grid.webp"}],
        "checkpoint": {"prompt": "On standard ECG paper (**25 mm/s**), a regular rhythm with **4 large boxes** between R waves has a heart rate of:", "options": ["60 bpm", "75 bpm", "100 bpm", "150 bpm"], "answerIndex": 1, "rationale": "`300 ÷ 4 = 75 bpm`! Sequence: 300 → 150 → 100 → 75 → 60 → 50 bpm!"},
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

# 3. Add 6 comprehensive Day 1 playbooks (16 -> 22)
d1_p = NEW / "day1.json"
d1 = json.loads(d1_p.read_text(encoding="utf-8"))
have_sk = {s["id"] for s in d1["skills"]}

NEW_SKILLS = [
    {
        "id": "d1-hand-gloves-antt",
        "order": 16,
        "tier": "Tier 1 — Every Shift",
        "category": "OT & Hygiene",
        "title": "Hand Hygiene, Sterile Gloving & ANTT",
        "subtitle": "WHO 5 Moments, 6-step rub vs wash, C. diff soap rule, open gloving & Key-Part safety",
        "gaugePill": "ABHR 20–30 s · Soap 40–60 s · WHO 5 Moments",
        "bmwBin": "yellow-red",
        "bmwNote": "Used exam/sterile gloves (blood/body-fluid soiled) → Yellow/Red per hospital BMW policy (clean paper wrapper → general waste).",
        "linkedModuleId": "psm-ic-ebm-tetanus",
        "targets": {"observed": 2, "supervised": 3, "independent": 15},
        "videoIds": ["vid-hand-hygiene-who", "vid-open-gloving"],
        "media": [
            {**copied["d1_handwashing_soap.webp"], "caption": "Soap & water (40–60 s): MANDATORY if visibly soiled, after toilet, or C. difficile / norovirus exposure."},
            {**copied["d1_abhr_dispenser.webp"], "caption": "ABHR (20–30 s): default between clean patients when hands look clean — cover ALL 6 WHO zones!"},
            {**copied["d1_medical_glove.webp"], "caption": "Non-sterile exam gloves NEVER replace hand hygiene — remove & wash/rub between patients!"},
            {**copied["d1_sterile_gloves_pack.webp"], "caption": "Open sterile gloving: bare hand touches folded INNER cuff only; gloved hand slides under OUTER cuff!"},
        ],
        "beforeYouTouch": [
            "Remove rings, watches, and long/artificial nails (bare below the elbows!).",
            "Know WHO 5 Moments: (1) Before touching patient, (2) Before clean/aseptic task, (3) After body-fluid risk, (4) After touching patient, (5) After touching patient surroundings.",
            "Choose SOAP & WATER (not alcohol gel!) if hands are visibly dirty, bloody, or after C. diff contact."
        ],
        "tray": [
            "70% alcohol-based hand rub (ABHR) OR antimicrobial soap + running water + paper towel",
            "Non-sterile exam gloves (right size) OR sterile glove pack (check expiry & intact seal!)",
            "Sterile drape / tray surface (for ANTT Key-Part protection)"
        ],
        "steps": [
            "WHO 6 Steps (rub 20–30 s until dry / wash 40–60 s): (1) Palm-to-palm, (2) Right palm over left dorsum & vice-versa, (3) Interlaced fingers, (4) Backs of fingers to opposing palms, (5) Rotational thumb rub, (6) Fingertips/nails in opposite palm.",
            "Drying after wash: pat dry with single-use paper towel; turn off manual tap with elbow or paper towel (NOT clean bare hand!).",
            "Open Sterile Gloving: peel wrapper wide on clean waist-high surface. Pick up 1st glove by folded INNER cuff only (skin-to-skin!) & pull on.",
            "Slide fingers of 1st gloved hand UNDER the folded OUTER cuff of 2nd glove (glove-to-glove!), lift cleanly, pull onto 2nd hand — adjust cuffs only glove-to-glove.",
            "ANTT (Aseptic Non-Touch Technique): identify Key-Parts (syringe tip, cannula hub, needle) & Key-Sites (IV puncture, wound) — NEVER touch them even with clean gloves!",
            "Glove Removal (Beak Technique): pinch outside of 1st wrist cuff, peel inside-out into palm of 2nd gloved hand; slide bare finger UNDER 2nd cuff, peel inside-out encapsulating 1st glove; discard & perform hand hygiene IMMEDIATELY."
        ],
        "indianWardPitfalls": [
            "Wearing the same gloves from bed to bed or typing on your phone with gloved hands spreads MRSA/VRE/Acinetobacter across the ward!",
            "If you accidentally drop a glove below waist level or touch the wrapper edge, discard and open a fresh sterile pair."
        ]
    },
    {
        "id": "d1-ot-scrub-gown",
        "order": 17,
        "tier": "Tier 1 — Every Shift",
        "category": "OT & Hygiene",
        "title": "OT Surgical Scrub, Gowning & Closed Gloving",
        "subtitle": "OT traffic zones, 3–5 min scrub, sterile field borders & de-gowning",
        "gaugePill": "Scrub 3–5 min · Hands > Elbows · Waist-to-Chest Sterile",
        "bmwBin": "yellow",
        "bmwNote": "Blood-soaked disposable gown/mask/cap → Yellow · Sterile plastic wraps → general / Red per OT BMW SOP.",
        "linkedModuleId": "micro-ssi-prophylaxis",
        "targets": {"observed": 2, "supervised": 3, "independent": 10},
        "videoIds": ["vid-scrub-gown", "vid-open-gloving"],
        "media": [
            {**copied["d1_ot_scrubs.webp"], "caption": "Clean OT scrubs (tucked top), cap covering ALL hair, mask covering nose & mouth, dedicated OT footwear."},
            {**copied["d1_operating_theater.webp"], "caption": "Sterile field zone: front of gown (chest to waist) + sleeves (2 in above elbow to cuff). Back, axillae & below waist = NON-STERILE!"},
        ],
        "beforeYouTouch": [
            "Know the 3 OT Zones: Unrestricted (street clothes), Semi-restricted (OT scrubs, cap), Restricted (mask + sterile setup).",
            "Put on mask & cap BEFORE starting surgical scrub; adjust glasses/loupes snugly before scrubbing.",
            "Keep fingernails short, clean, polish-free; remove all jewelry."
        ],
        "tray": [
            "4% CHG or 7.5% povidone-iodine surgical scrub + nail pick/sponge",
            "Sterile surgical gown + sterile towel",
            "Sterile surgical gloves (correct size, handed onto sterile trolley by circulator)"
        ],
        "steps": [
            "Pre-wash: wet hands & forearms, clean under nails under running water with pick.",
            "3–5 min Surgical Scrub: lather from fingertips → hands → forearms → 2 in above elbows (timed or counted strokes on all 4 surfaces of every digit!).",
            "Rinse keeping HANDS HIGHER THAN ELBOWS at all times so dirty water runs off elbows toward sink (NEVER down to fingertips!). Turn off tap with elbow/knee/sensor.",
            "Dry with sterile towel: start at fingertips → wrists → forearms → elbows using separate corners for each arm (drop towel cleanly — never go back up!).",
            "Gowning: pick up gown by inside neckband, let unfold away from body, slide arms in **STOPPING hands inside cuffs** (do NOT poke fingers out for closed gloving!). Circulator ties neck/back only.",
            "Closed Gloving: through fabric-covered hands, lay 1st glove palm-down thumb-to-thumb over cuff, flip cuff over sleeve edge, slide fingers inside! Repeat for 2nd hand.",
            "Pass outer wrap tie tab to circulator, spin carefully, receive back & tie front. **Contaminated De-gowning:** pull GOWN off first (inside-out), THEN peel gloves off last → wash hands!"
        ],
        "indianWardPitfalls": [
            "Never drop your hands below waist level or tuck them under your armpits ('axillae are NOT sterile!') — rest hands clasped in front of your chest or on the sterile drape.",
            "During OT cases, pass scrubbed colleagues **front-to-front or back-to-back** — never brush past an unsterile wall or anesthesia pole!"
        ]
    },
    {
        "id": "d1-ppe-donning-doffing",
        "order": 18,
        "tier": "Tier 1 — Every Shift",
        "category": "OT & Hygiene",
        "title": "PPE Donning & Doffing + Isolation Precautions",
        "subtitle": "Exact CDC/MoHFW sequence, N95 user seal check & Contact/Droplet/Airborne rules",
        "gaugePill": "Don: G-M-E-Gl · Doff: Gl-G-HH-E-M-HH",
        "bmwBin": "yellow-red",
        "bmwNote": "Used gown/N95/mask/cap → Yellow · Goggles/face shield → disinfect (70% alcohol/hypochlorite) or Red if disposable.",
        "linkedModuleId": "psm-ic-ebm-tetanus",
        "targets": {"observed": 2, "supervised": 3, "independent": 10},
        "videoIds": ["vid-ppe-don-doff", "vid-hand-hygiene-who"],
        "media": [
            {**copied["d1_n95_respirator.webp"], "caption": "N95 respirator: mold nosepiece with BOTH hands (never pinch 1-handed!) and perform positive + negative seal check!"},
            {**copied["d1_medical_glove.webp"], "caption": "Pull gloves UP OVER gown cuffs (zero exposed wrist skin!)."},
        ],
        "beforeYouTouch": [
            "Check room isolation sign BEFORE entering: **Contact** (MRSA, C. diff — gown + gloves), **Droplet** (flu, meningitis — surgical mask + eye), **Airborne** (TB, measles, aerosol — **N95 + negative pressure room!**).",
            "Do hand hygiene BEFORE donning any PPE."
        ],
        "tray": [
            "Isolation gown (fluid-resistant if splash risk)",
            "Surgical mask OR fit-tested N95 respirator (check strap integrity!)",
            "Goggles or full face shield",
            "Examination gloves (right size) + ABHR + waste bin at door"
        ],
        "steps": [
            "DONNING ORDER: (1) Hand hygiene → (2) **Gown** (tie neck & waist) → (3) **Mask / N95** (molding nosepiece + perform seal check: exhale/inhale check for edge leaks!) → (4) **Eye protection / Face shield** → (5) **Gloves** (pull OVER gown wrists!).",
            "DOFFING STEP 1 — **Gloves** (most contaminated!): peel inside-out using beak/skin-to-skin technique & discard.",
            "DOFFING STEP 2 — **Gown**: untie/break ties, peel away from shoulders/neck rolling **inside-out** into a tight ball without shaking; discard. (**Hand hygiene!**)",
            "DOFFING STEP 3 — **Eye protection / Face shield**: lift from **clean back headband/earpieces** ONLY (never touch front visor!). Place in clean/disinfect bin or discard.",
            "DOFFING STEP 4 — **Mask / N95** (remove OUTSIDE airborne room with door closed!): grab **bottom strap first, then top strap** — NEVER touch the contaminated front filter! Discard immediately.",
            "DOFFING FINAL — **Hand hygiene** (20–30 s ABHR or 40–60 s soap & water)."
        ],
        "indianWardPitfalls": [
            "Wearing a surgical mask dangling under your nose or touching the front of an N95 to pull it off contaminates your face immediately!",
            "Thick beards break the N95 seal — use PAPR or trim per hospital IPC policy for active TB/airborne rooms."
        ]
    },
    {
        "id": "d1-ot-checklist-prep",
        "order": 19,
        "tier": "Tier 1 — Every Shift",
        "category": "OT & Hygiene",
        "title": "WHO Safety Checklist, Skin Prep & Draping",
        "subtitle": "Sign In / Time Out / Sign Out, CHG fire risk vs povidone, clean-to-dirty & sterile packs",
        "gaugePill": "CHG-Alc: Dry ≥3 min · Abx ≤60 min · 10% NBF",
        "bmwBin": "yellow-red",
        "bmwNote": "Prepping swabs/sponges (counted!) → Yellow · Alcohol/CHG bottles → check disposal per hospital SOP.",
        "linkedModuleId": "micro-ssi-prophylaxis",
        "targets": {"observed": 2, "supervised": 3, "independent": 8},
        "videoIds": ["vid-who-checklist", "vid-skin-prep-draping"],
        "media": [
            {**copied["d1_povidone_prep.webp"], "caption": "Clean-to-dirty radial prep: paint from incision site outward; NEVER carry a dirty/umbilical swab back to the center!"},
            {**copied["d1_operating_theater.webp"], "caption": "Never turn your back on the sterile field; keep sterile wraps open outward without reaching across."},
        ],
        "beforeYouTouch": [
            "Verify **patient ID, exact procedure, LATERALITY (side mark visible!)**, consent signed, allergies, and fasting status.",
            "Use **clippers** (NOT razor shaving!) right before OT only if hair interferes with incision — razors cause micro-abrasions & raise SSI!"
        ],
        "tray": [
            "WHO Surgical Safety Checklist board/sheet",
            "2% CHG–70% alcohol applicator OR 10% povidone-iodine paint + Rampley sponge forceps",
            "Sterile drapes (4 quadrant towels + main laparotomy/fenestrated sheet) + sterile towel clips",
            "Labeled 10% Neutral Buffered Formalin (NBF) specimen pot (ready before Sign Out)"
        ],
        "steps": [
            "**SIGN IN (Before Anesthesia):** confirm ID, site marked, consent, pulse oximeter on, allergies, difficult airway/aspiration plan, risk of >500 mL blood loss (2 IVs + crossmatch!).",
            "**Skin Prep:** choose **2% CHG–70% alcohol** (preferred for intact skin) OR **povidone-iodine** (mucosa, eyes, open wounds, burns, ears!). Paint **center → outward** (prep dirty areas like umbilicus/groin/anus **LAST** with separate swab!).",
            "**FIRE SAFETY:** let **alcohol-based prep AIR DRY COMPLETELY (≥3 min)** and wipe any pooled liquid under drapes BEFORE energizing monopolar cautery!",
            "**Draping:** unfold drapes slowly from operative field **outward** (protect gloved hands by cuffing under drape edge); do NOT drag drape edges upward once placed below table level.",
            "**TIME OUT (Before Skin Incision):** entire team pauses — introduce roles, confirm patient/site/procedure, verify **prophylactic IV antibiotic given ≤60 min**, imaging displayed, sterility confirmed, critical steps reviewed.",
            "**SIGN OUT (Before Patient Leaves OT):** confirm exact procedure recorded, **sponge / needle / instrument counts CORRECT**, **specimen in 10% NBF accurately labeled** (name + ID + site — read aloud!), equipment issues & post-op recovery plan."
        ],
        "indianWardPitfalls": [
            "NEVER move a dropped or wet-through drape back onto the incision — lay a fresh sterile drape over it!",
            "If sponge/needle count is off by EVEN ONE, stop closure, re-count bins/floor, inspect cavity & order an on-table X-ray — never sign out!"
        ]
    },
    {
        "id": "d1-stethoscope-o2-tools",
        "order": 20,
        "tier": "Tier 1 — Every Shift",
        "category": "Sampling & Labs",
        "title": "Stethoscope, Penlight / Pupils & O₂ Devices",
        "subtitle": "Diaphragm vs bell, RAPD swinging flashlight & NC / Mask / NRM / Venturi flows",
        "gaugePill": "NC 1–6 L · Mask ≥5 L · NRM 10–15 L · COPD 24–28%",
        "bmwBin": "red",
        "bmwNote": "Wipe stethoscope diaphragm/bell & penlight with 70% alcohol swab between every patient · Single-use O2 masks → Red.",
        "linkedModuleId": "anes-preop-airway",
        "targets": {"observed": 2, "supervised": 3, "independent": 10},
        "videoIds": ["vid-stethoscope-basics", "vid-o2-devices", "vid-pupils-rapd"],
        "media": [
            {**copied["d1_stethoscope_modern.webp"], "caption": "Earpieces angled FORWARD along ear canal! Diaphragm (firm) = S1/S2, lungs, bowel · Bell (light!) = S3/S4, murmurs, bruits."},
            {**copied["d1_nrm_o2_mask.webp"], "caption": "Non-Rebreather Mask (NRM): 10–15 L/min (~85–95% FiO2). Always PRE-FILL the reservoir bag before putting on patient!"},
            {**copied["d1_venturi_mask_chart.webp"], "caption": "Venturi mask gives fixed exact FiO2 regardless of breathing pattern (Blue 24%, White 28%, Orange 31%, Yellow 35%, Red 40%, Green 60%)."},
        ],
        "beforeYouTouch": [
            "Clean stethoscope head & tubing with 70% alcohol swab (stethoscopes are notorious MRSA carriers!).",
            "Check wall O2 flowmeter & tubing connection BEFORE applying any mask — confirm target SpO2 (**94–98% normal** vs **88–92% hypercapnic COPD**)."
        ],
        "tray": [
            "Stethoscope (dual-head) + 70% alcohol wipe",
            "Medical penlight / torch (check bright beam!)",
            "Oxygen devices: Nasal Cannula (NC), Simple Face Mask, Venturi kit, Non-Rebreather Mask (NRM)",
            "Humidified wall O2 outlet + flowmeter"
        ],
        "steps": [
            "**Stethoscope Check:** point earpieces **ANTERIORLY (toward nose)** so tips align with ear canal. Tap diaphragm lightly to confirm active side.",
            "**Diaphragm (FIRM pressure):** high-pitched sounds — **S1/S2**, aortic/mitral regurg, **vesicular/bronchial breath sounds**, wheeze/crackles, **bowel sounds**. **Bell (LIGHT touch):** low-pitched — **S3/S4 gallops, mitral stenosis rumble, carotid/femoral bruits**.",
            "**4 Cardiac Valve Areas:** Aortic (R 2nd ICS), Pulmonic (L 2nd ICS), Tricuspid (L 4th–5th ICS sternal border), Mitral/Apex (L 5th ICS mid-clavicular).",
            "**Pupils / Penlight (dim room):** check **size (mm) & symmetry** (note anisocoria!). Test **direct + consensual** light reflex each eye, then **swinging-flashlight test (RAPD)**: paradoxical dilation when light hits injured optic nerve!",
            "**O₂ Delivery Ladder:** **NC** (1–6 L/min, ~24–44% FiO2 — dry >4 L) → **Simple Mask** (**5–10 L/min**, ~40–60%; **NEVER <5 L** = CO2 rebreathing!) → **Venturi** (fixed 24–60% — COPD!) → **NRM** (10–15 L/min, ~85–95% — **pre-fill reservoir bag!**) → **HFNO / NIV / Intubation**."
        ],
        "indianWardPitfalls": [
            "Never put an **unfilled** Non-Rebreather Mask on a hypoxic patient — inflate the reservoir bag FIRST by pressing the inner valve!",
            "Always look at **both pupils** in trauma/post-op altered sensorium — an **acute blown unilateral pupil** = **uncal herniation (EDH/SDH)** until proven otherwise!"
        ]
    },
    {
        "id": "d1-bedside-cbg-ecg-tq",
        "order": 21,
        "tier": "Tier 1 — Every Shift",
        "category": "Sampling & Labs",
        "title": "Glucometer (CBG), Tourniquet & ECG Speed",
        "subtitle": "Finger-prick wipe-1st-drop rule, venous vs arterial tourniquet & 25 mm/s ECG math",
        "gaugePill": "CBG <70 = Hypo · ECG 25 mm/s · 10 mm/mV",
        "bmwBin": "white-red",
        "bmwNote": "Lancet → White sharps bin · Used CBG test strip/swab → Yellow · Disposable tourniquet → Red.",
        "linkedModuleId": "biochem-electrolytes-acute",
        "targets": {"observed": 2, "supervised": 3, "independent": 10},
        "videoIds": ["vid-glucometer-cbg", "vid-ecg-speed-boxes", "vid-tourniquet-bleed"],
        "media": [
            {**copied["d1_glucometer_devices.webp"], "caption": "Check strip EXPIRY & meter quality-control status; wipe away 1st blood drop before applying 2nd drop to strip!"},
            {**copied["d1_venous_tourniquet.webp"], "caption": "Venous tourniquet (phlebotomy/IV): apply 10–15 cm proximal, NEVER >1 min (hemoconcentration raises K+ & Ca2+!)."},
            {**copied["d1_arterial_tourniquet_demo.webp"], "caption": "Arterial trauma tourniquet (CAT): high & tight until bleeding stops + write EXACT TIME on strap!"},
            {**copied["d1_ecg_paper_grid.webp"], "caption": "Standard ECG calibration: 25 mm/s (1 small box = 0.04 s, 1 large = 0.20 s) & 10 mm/mV (2 large boxes = 1 mV)."},
        ],
        "beforeYouTouch": [
            "For **CBG**: wash/warm patient's finger if cold/poor perfusion (avoid limbs with IV drips running!).",
            "Confirm **ECG paper settings** PRINTED at bottom of EVERY printout before reading rate, QRS width, or voltages!"
        ],
        "tray": [
            "Calibrated glucometer + unexpired test strips + safety lancet + alcohol swab + dry gauze",
            "Clean disposable venous tourniquet (and know CAT arterial tourniquet location in ER!)",
            "Standard 12-lead ECG sheet (check 25 mm/s · 10 mm/mV box!)"
        ],
        "steps": [
            "**CBG (Glucometer):** clean **lateral fingertip pulp** (NOT sensitive center!), let alcohol DRY, prick once, **wipe away 1st drop** (diluted by tissue fluid/alcohol!), gently touch **2nd drop** to strip edge — dispose lancet directly into White sharps bin!",
            "**CBG Action Rules:** **<70 mg/dL** (hypoglycemia!) — awake: **Rule of 15** (15 g fast carbs → recheck 15 min); drowsy/NPO: **IV 25% Dextrose 100 mL (or 50% 50 mL) STAT** + recheck! *(Always give **Thiamine B1 FIRST** in malnourished/alcohol use!)* **>250 mg/dL + unwell**: check urine/blood ketones + ABG (rule out DKA!).",
            "**Venous Tourniquet (IV/Blood):** tie **10–15 cm above site**, tight enough to distend veins while **radial pulse remains palpable**, release **ASAP (<1 min!)** to prevent spurious **↑K+, ↑Ca2+, hemoconcentration**!",
            "**Arterial Tourniquet (Life-Threatening Limb Bleed):** apply **2–3 inches (or high & tight) proximal to wound** (avoid joints!), twist windlass until **bright arterial bleeding STOPS**, lock rod, **WRITE EXACT APPLICATION TIME** in marker, do NOT loosen prematurely in field!",
            "**ECG Paper Speed & Rate:** **25 mm/s** horizontal: **1 small box = 0.04 s (40 ms)** · **1 large box = 0.20 s (200 ms)** · **5 large boxes = 1.0 s**. Vertical **10 mm/mV**: **10 mm (2 large boxes) = 1.0 mV** (check calibration square wave!).",
            "**ECG Rate Shortcuts:** **Regular rhythm:** `300 ÷ (# large boxes between R–R)` → **300 · 150 · 100 · 75 · 60 · 50 bpm** (or `1500 ÷ small boxes`!). **Irregular rhythm (AFib):** count QRS complexes in **10-second full strip × 6** (or 6-s / 30 large boxes × 10)!"
        ],
        "indianWardPitfalls": [
            "Reading an ECG accidentally printed at **50 mm/s** (double speed!) cuts heart rate in half and makes narrow QRS look wide — **ALWAYS check the bottom speed stamp first!**",
            "Drawing a CBG from an arm infusing **D5/D25** gives a fake reading of `'HI' >500` — nearly causing a lethal insulin overdose!"
        ]
    },
]

added_sk = 0
for sk in NEW_SKILLS:
    if sk["id"] not in have_sk:
        d1["skills"].append(sk)
        added_sk += 1
d1["skills"].sort(key=lambda x: x.get("order", 99))
d1_p.write_text(json.dumps(d1, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Day1: added {added_sk} new playbooks (total {len(d1['skills'])})")

# 4. Merge 8 missing abbreviations
ab_p = DATA / "abbreviations.json"
ab = json.loads(ab_p.read_text(encoding="utf-8"))
by_key = {r[0].lower(): r for r in ab}
ADD_ABBR = [
    ["ANTT", "Aseptic Non-Touch Technique", "Guidelines", "Protects Key-Parts (hubs/tips) and Key-Sites (wounds/punctures) from contamination"],
    ["NRM", "Non-Rebreather Oxygen Mask", "Surgery", "10–15 L/min (~85–95% FiO2); always pre-fill reservoir bag first!"],
    ["N95", "N95 Filtering Facepiece Respirator", "Guidelines", "Filters ≥95% airborne particles (TB, aerosols); requires seal check"],
    ["PPE", "Personal Protective Equipment", "Guidelines", "Don: Gown → Mask/N95 → Eye → Gloves · Doff: Gloves → Gown → HH → Eye → Mask → HH"],
    ["CBG", "Capillary Blood Glucose", "Labs/Rad", "Bedside finger-prick (lateral pulp, wipe 1st drop; <70 = hypoglycemia!)"],
    ["S1", "First Heart Sound (AV Valve Closure)", "Clinical", "Best heard with stethoscope diaphragm (mitral/tricuspid closure)"],
    ["S2", "Second Heart Sound (Semilunar Closure)", "Clinical", "Aortic/pulmonic closure; best heard with stethoscope diaphragm"],
    ["S4", "Fourth Heart Sound (Atrial Kick)", "Clinical", "Low-pitched stiff-ventricle sound; best heard with stethoscope BELL (light touch!)"],
]
added_ab = 0
for row in ADD_ABBR:
    if row[0].lower() not in by_key:
        by_key[row[0].lower()] = row
        added_ab += 1
sorted_ab = sorted(by_key.values(), key=lambda r: r[0].lower())
ab_p.write_text(json.dumps(sorted_ab, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Abbreviations: +{added_ab} new (total {len(sorted_ab)})")
