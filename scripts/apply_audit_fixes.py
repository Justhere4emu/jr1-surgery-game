import json
from pathlib import Path

ROOT = Path(r"C:\JR1Temp\jr1-surgery-game")
PUB = ROOT / "public"
DATA = PUB / "data"

# 1. Fix instruments.json (Balfour frame, suprapubic blade, 10A blade, 17W/26V mnemonic)
ip = DATA / "new" / "instruments.json"
idata = json.loads(ip.read_text(encoding="utf-8"))
for it in idata["instruments"]:
    if it["id"] == "inst-scalpel":
        it["howToIdentify"] = (
            "Flat ribbed metallic handle with a slotted notched tip where disposable steel blades snap on "
            "(photo shows a #10A blade). Blade #10 = curved belly; #11 = sharp triangular stab; #15 = tiny curved fine work."
        )
    elif it["id"] == "inst-deaver":
        it["name"] = "Balfour Self-Retaining Abdominal Retractor"
        it["aka"] = "Balfour Frame (central bladder blade shown separately)"
        it["howToIdentify"] = (
            "Heavy stainless steel self-retaining frame with **two parallel toothed/ratcheted side spreader bars**, "
            "curved wire lateral blades, and a central thumbscrew clamp for mounting a bladder blade."
        )
        it["howToRemember"] = (
            "'BALFOUR = BAR-FRAME WITH 3 BLADES' — self-retaining so the assistant's hands stay free during laparotomy! "
            "(Not a handheld Deaver, which is a single smooth S-shaped spoon blade.)"
        )
        it["primaryUse"] = "Maintaining wide bilateral abdominal wall retraction during open midline laparotomy, pelvic, GI, and vascular surgery."
        it["vivaTrap"] = "Pad lateral blades with **moist laparotomy swabs** to protect solid organs and prevent femoral/plexus compression!"
        it["media"]["alt"] = "Balfour self-retaining abdominal retractor frame"
    elif it["id"] == "inst-bladder-retractor":
        it["name"] = "Suprapubic / Bladder Retractor Blade"
        it["aka"] = "Self-Retaining Frame Attachment Blade"
        it["howToIdentify"] = (
            "Wide, smooth, gently curved metal blade with a **keyhole/slotted flat shank** that locks into the central clamp "
            "of a self-retaining laparotomy frame (e.g., Balfour retractor)."
        )
        it["howToRemember"] = (
            "'KEYHOLE SLOT = LOCKS TO FRAME' — mounts centrally over the pubic symphysis to hold the bladder safely out of the pelvic field."
        )
        it["primaryUse"] = "Shielding and retracting the urinary bladder inferiorly during pelvic laparotomy, open prostatectomy, and colorectal/OBG pelvic surgery."
        it["media"]["alt"] = "Keyhole-slotted suprapubic/bladder retractor blade for self-retaining frame"
    elif it["id"] == "inst-iv-cannula":
        it["howToRemember"] = (
            "'Oh Grey, White Green, Pink Blue Yellow Violet' → **14G Orange, 16G Grey, 17G White, 18G Green, 20G Pink, 22G Blue, 24G Yellow, 26G Violet**."
        )
ip.write_text(json.dumps(idata, indent=2, ensure_ascii=False), encoding="utf-8")

# 2. Fix pack_new_spotters.json: relabel mammogram honestly as Breast Carcinoma Illustration (or remove bogus radiology!), fix spot-01, spot-17, spot-22
sp = DATA / "new" / "pack_new_spotters.json"
sdata = json.loads(sp.read_text(encoding="utf-8"))
drills = sdata["modules"][0]["drills"]
new_drills = []
for d in drills:
    if d["id"] == "spot-19-mammogram-cancer":
        # Remove misleading stylized 3D render from Radiology Spotter quiz (medical safety!)
        continue
    if d["id"] == "spot-01-pneumoperitoneum":
        d["rationale"] = (
            "Radiolucent subdiaphragmatic free gas (here with a horizontal air-fluid level under the right hemidiaphragm, marked by arrow) "
            "= perforated hollow viscus (most commonly PPU) until proven otherwise. Resuscitate, IV broad-spectrum antibiotics, PPI, NPO/NG, and emergency repair."
        )
        d["annotations"][0]["detail"] = "Subdiaphragmatic free gas with horizontal air-fluid level beneath the right dome of diaphragm (note arrow)."
    elif d["id"] == "spot-17-button-battery":
        d["prompt"] = "Teaching comparison radiograph of an ingested coin vs button battery. Which finding demands **emergent (<2 hour)** endoscopic removal?"
    elif d["id"] == "spot-22-varicose-veins":
        d["prompt"] = "Before prescribing full 40 mmHg compression therapy for chronic venous disease shown in this valve diagram, which bedside test is **mandatory**?"
        d["options"] = ["HbA1c", "Ankle-Brachial Pressure Index (ABPI)", "Serum uric acid", "Serum amylase"]
        d["answerIndex"] = 1
        d["rationale"] = "Valve incompetence causes ambulatory venous hypertension (CEAP C0–C6). Always check **ABPI ≥0.8** before full compression to avoid ischemic necrosis from occult PAD!"
    elif d["id"] == "spot-26-allis":
        d["options"] = ["Allis tissue forceps", "Mayo scissors", "Balfour retractor", "Laparoscopic trocar"]
    elif d["id"] == "spot-27-sponge-forceps":
        d["prompt"] = "Identify these oval, ring-shaped fenestrated jaws used at the start of every operation for skin prep:"
    new_drills.append(d)
sdata["modules"][0]["drills"] = new_drills
sdata["modules"][0]["title"] = f"Real Medical Image Spotter Atlas ({len(new_drills)} Classics)"
sp.write_text(json.dumps(sdata, indent=2, ensure_ascii=False), encoding="utf-8")

# 3. Relabel mammogram_breast_cancer.webp honestly in Core Surgery & legacy pack6a
for rel in ("new/pack_new_core_surgery.json", "legacy/pack6a_exam_viva_osce.json"):
    fp = DATA / rel
    pk = json.loads(fp.read_text(encoding="utf-8"))
    for mod in pk.get("modules", []):
        for bc in mod.get("briefing", []):
            bc["media"] = [
                m for m in bc.get("media", [])
                if "mammogram_breast_cancer.webp" not in m.get("src", "")
            ]
            # Fix overly broad verified flags in core surgery
            if bc["id"] == "new-hpb-b01":
                bc["sources"] = [
                    {"citation": "ESVS Chronic Venous Disease Guideline 2022", "badge": "Guideline", "verified": True},
                    {"citation": "Liver Abscess & Hydatid — confirm against hospital SOP", "badge": "Textbook", "verified": False},
                ]
            if bc["id"] == "new-thyroid-b01":
                bc["sources"] = [
                    {"citation": "ATA Differentiated Thyroid Cancer Guideline (2015) / TBSRTC 2023", "badge": "Guideline", "verified": False}
                ]
    fp.write_text(json.dumps(pk, indent=2, ensure_ascii=False), encoding="utf-8")

# Delete unused stylized breast illustration so zero misleading radiology remains on disk
bad_img = PUB / "images" / "mammogram_breast_cancer.webp"
if bad_img.exists():
    bad_img.unlink()

# 4. Remove unrelated inst_ng_tube.webp from new-ward-b01
wp = DATA / "new" / "pack_new_ward_and_specialties.json"
wdata = json.loads(wp.read_text(encoding="utf-8"))
for mod in wdata.get("modules", []):
    if mod["id"] == "mod-new-ward-calls":
        mod["briefing"][0]["media"] = []
wp.write_text(json.dumps(wdata, indent=2, ensure_ascii=False), encoding="utf-8")

# 5. Fix videos.json 5th ICS / rib phrasing
vp = DATA / "new" / "videos.json"
vdata = json.loads(vp.read_text(encoding="utf-8"))
for v in vdata.get("videos", []):
    if v["id"] == "vid-icd-insertion":
        for fr in v.get("storyboard", []):
            if fr.get("step") == 2:
                fr["caption"] = fr["caption"].replace(
                    "superior border of the 5th rib",
                    "superior border of the lower rib (e.g., 6th rib for the 5th ICS)"
                )
vp.write_text(json.dumps(vdata, indent=2, ensure_ascii=False), encoding="utf-8")

# 6. Fix viva-03 Courvoisier note
vvp = DATA / "new" / "pack_new_viva_labs.json"
vvdata = json.loads(vvp.read_text(encoding="utf-8"))
for d in vvdata["modules"][0]["drills"]:
    if d["id"] == "viva-03-obstructive-jaundice":
        d["stages"][0]["modelAnswer"] = (
            "Courvoisier's Law: palpable non-tender gallbladder in a jaundiced patient is unlikely to be due to gallstones "
            "(think periampullary / pancreatic head carcinoma). Classic exceptions: double stone impaction (CBD + cystic duct), "
            "Mirizzi syndrome / Oriental cholangiohepatitis (mucocele/empyema alone typically lacks jaundice!)."
        )
vvp.write_text(json.dumps(vvdata, indent=2, ensure_ascii=False), encoding="utf-8")

print("ALL DATA FIXES APPLIED CLEANLY!")
