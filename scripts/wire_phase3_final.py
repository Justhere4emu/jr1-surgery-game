#!/usr/bin/env python3
"""Wire the 5 visually verified instruments, 5 new spotters, hernia mesh image,
and 8 oEmbed-verified direct YouTube embeds into JR1 Surgery Quest."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(r"C:\JR1Temp\jr1-surgery-game")
PUB = ROOT / "public"
IMG = PUB / "images"
CAND = ROOT / "scripts" / "candidates"
DATA = PUB / "data"

# 1. Copy visually verified candidates -> public/images/
MAPPING = [
    ("babcock_0.webp", "inst_babcock.webp"),
    ("hemostat2.webp", "inst_hemostat.webp"),
    ("ett.webp", "inst_ett.webp"),
    ("trach_0.webp", "inst_tracheostomy.webp"),
    ("mesh.webp", "inst_hernia_mesh.webp"),
]
for src_name, dst_name in MAPPING:
    src = CAND / src_name
    if src.is_file():
        shutil.copy2(src, IMG / dst_name)
        print(f"[OK] {src_name} -> public/images/{dst_name}")

# Load verified metadata
m1 = json.loads((CAND / "manifest.json").read_text(encoding="utf-8"))
m2 = json.loads((CAND / "round2.json").read_text(encoding="utf-8"))
m3 = json.loads((CAND / "final2.json").read_text(encoding="utf-8"))

META = {
    "inst_babcock.webp": {
        "src": "./images/inst_babcock.webp",
        "alt": "Babcock atraumatic tissue forceps with fenestrated triangular loop jaws",
        "sourceName": m1["babcock"][0]["sourceName"],
        "license": m1["babcock"][0]["license"],
        "attributionUrl": m1["babcock"][0]["attributionUrl"],
        "preserveUncropped": True,
    },
    "inst_hemostat.webp": {
        "src": "./images/inst_hemostat.webp",
        "alt": "Straight and curved hemostatic artery forceps showing transverse blade serrations",
        "sourceName": m3["hemostat2.webp"]["sourceName"],
        "license": m3["hemostat2.webp"]["license"],
        "attributionUrl": m3["hemostat2.webp"]["attributionUrl"],
        "preserveUncropped": True,
    },
    "inst_ett.webp": {
        "src": "./images/inst_ett.webp",
        "alt": "Cuffed 7.5 mm endotracheal tube (ETT) showing Murphy eye, pilot balloon, and cm depth markings",
        "sourceName": m2["images"]["ett"]["sourceName"],
        "license": m2["images"]["ett"]["license"],
        "attributionUrl": m2["images"]["ett"]["attributionUrl"],
        "preserveUncropped": True,
    },
    "inst_tracheostomy.webp": {
        "src": "./images/inst_tracheostomy.webp",
        "alt": "Metallic double-lumen Jackson tracheostomy tube showing outer cannula, inner cannula, and neck flange",
        "sourceName": m1["trach"][0]["sourceName"],
        "license": m1["trach"][0]["license"],
        "attributionUrl": m1["trach"][0]["attributionUrl"],
        "preserveUncropped": True,
    },
    "inst_hernia_mesh.webp": {
        "src": "./images/inst_hernia_mesh.webp",
        "alt": "Polypropylene surgical groin hernia mesh (15 cm) shaped for Lichtenstein tension-free repair",
        "sourceName": m2["images"]["mesh"]["sourceName"],
        "license": m2["images"]["mesh"]["license"],
        "attributionUrl": m2["images"]["mesh"]["attributionUrl"],
        "preserveUncropped": True,
    },
}

# 2. Append 5 new cards to instruments.json (18 -> 23!)
ip = DATA / "new" / "instruments.json"
idata = json.loads(ip.read_text(encoding="utf-8"))
existing_inst = {x["id"] for x in idata["instruments"]}
new_insts = [
    {
        "id": "inst-babcock",
        "name": "Babcock Tissue Forceps",
        "aka": "Atraumatic Loop / Hollow-Organ Clamp",
        "category": "Clamping & Holding",
        "howToIdentify": "Curved tubular/triangular **fenestrated loop jaws** with smooth rounded transverse tips and **NO teeth**, long slender shanks, and ratchet lock.",
        "howToRemember": "'BABCOCK = BOWEL & BABY-GENTLE' — no teeth! Cradles soft tubular organs cleanly without crushing their blood supply.",
        "primaryUse": "Holding **viable bowel**, **appendix**, **fallopian tube**, **ureter**, or vas deferens gently during surgery.",
        "vivaTrap": "Examiner classic: Never hold viable bowel with Allis (toothed/traumatic) — **always reach for Babcock**!",
        "media": META["inst_babcock.webp"],
    },
    {
        "id": "inst-hemostat",
        "name": "Hemostatic / Artery Forceps (Kelly / Mosquito)",
        "aka": "Snap / Artery Clamp (Curved or Straight)",
        "category": "Clamping & Holding",
        "howToIdentify": "Tapered jaws with **parallel transverse serrations** (NO interlocking tip teeth like Kocher, NO cross-hatch like Needle Holder!) + locking ratchet. Mosquito = tiny & fully serrated; Kelly = larger & ~1/2 serrated.",
        "howToRemember": "'TRANSVERSE ONLY = ARTERY FORCEPS.' Kelly = half-serrated; Mosquito = tiny & full-serrated; Crile = mid-size & full-serrated; Kocher = adds killer teeth!",
        "primaryUse": "Clamping bleeding vessels before ligation, blunt dissection (ICD insertion, I&D cavity loculi), holding stay sutures/tags.",
        "vivaTrap": "Never use your delicate hemostat tips to forcefully grip curved steel needles — ruins the lock and springs the jaws!",
        "media": META["inst_hemostat.webp"],
    },
    {
        "id": "inst-ett",
        "name": "Cuffed Endotracheal Tube (ETT)",
        "aka": "Oral/Nasal Airway Tube (7.0–7.5 F, 7.5–8.0 M)",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Curved clear PVC tube with **universal 15 mm connector**, **centimeter depth marks**, **radiopaque line**, distal **inflatable cuff + blue pilot balloon**, and side **Murphy eye**.",
        "howToRemember": "'21 for Women, 23 for Men' at the teeth (rule of thumb!) — inflate pilot balloon ONLY until gentle seal (no air leak); confirm with **waveform EtCO2**!",
        "primaryUse": "Definitive airway in GCS ≤8, trauma/RSI, burns with inhalation injury, general anesthesia, respiratory failure.",
        "vivaTrap": "Unilateral breath sounds post-intubation = **right mainstem bronchus intubation** (pull back 2–3 cm and re-auscultate!).",
        "media": META["inst_ett.webp"],
    },
    {
        "id": "inst-tracheostomy",
        "name": "Tracheostomy Tube (Jackson Metallic Shown)",
        "aka": "Double-Lumen Airway Cannula",
        "category": "Airway, Tubes & Access",
        "howToIdentify": "Short, strongly curved neck airway tube with **neck flange (tape slots)**, **outer cannula**, removable **inner cannula** (for easy bedside cleaning!), and blunt **obturator** (for insertion).",
        "howToRemember": "'INNER CANNULA SAVES LIVES' — if a tracheostomy blocks with mucus plug, unlock & pull the inner cannula FIRST while oxygenating!",
        "primaryUse": "Prolonged mechanical ventilation, upper airway obstruction, head & neck surgery, severe facial trauma.",
        "vivaTrap": "Fresh (<7 days) accidental dislodgement: do NOT blindly force tube back in (creates false tract in neck!). Re-secure airway orally if in doubt and call senior/ENT.",
        "media": META["inst_tracheostomy.webp"],
    },
    {
        "id": "inst-hernia-mesh",
        "name": "Polypropylene Surgical Hernia Mesh",
        "aka": "Synthetic Tension-Free Mesh (e.g., 7.5×15 cm)",
        "category": "Laparoscopic & Hernia",
        "howToIdentify": "Flat woven synthetic **monofilament polypropylene** net (typically macroporous, lightweight or heavyweight) with a slit keyhole for the spermatic cord in Lichtenstein repair.",
        "howToRemember": "'LICHTENSTEIN = TENSION-FREE PATCH' — overlap pubic tubercle by ~1.5–2 cm medially (most common recurrence site if missed!).",
        "primaryUse": "Tension-free open Lichtenstein, laparoscopic TEP/TAPP groin hernia, and clean ventral/incisional hernia repairs.",
        "vivaTrap": "Avoid placing permanent synthetic mesh directly in **grossly fecal/contaminated strangulated bowel** fields (high mesh infection risk — use primary tissue repair e.g., Bassini/Shouldice!).",
        "media": META["inst_hernia_mesh.webp"],
    },
]
for ni in new_insts:
    if ni["id"] not in existing_inst:
        idata["instruments"].append(ni)
ip.write_text(json.dumps(idata, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"[OK] instruments.json now has {len(idata['instruments'])} cards")

# 3. Append 5 new Instrument Spotters (31 -> 36!)
sp = DATA / "new" / "pack_new_spotters.json"
sdata = json.loads(sp.read_text(encoding="utf-8"))
drills = sdata["modules"][0]["drills"]
seen_d = {d["id"] for d in drills}
new_sp = [
    {
        "id": "spot-33-babcock",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Identify this classic atraumatic hollow-organ clamp with triangular fenestrated loop jaws and NO teeth:",
        "media": META["inst_babcock.webp"],
        "options": ["Kocher's forceps", "Babcock tissue forceps", "Allis forceps", "Backhaus towel clip"],
        "answerIndex": 1,
        "findingTitle": "Babcock Tissue Forceps ('Bowel & Baby-Gentle')",
        "rationale": "Zero sharp teeth! Ideal for gently holding viable bowel, appendix, ureter, and fallopian tube without crushing blood supply."
    },
    {
        "id": "spot-34-hemostat",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "Close-up shows **parallel transverse serrations ONLY** (no cross-hatch, no tip teeth). Identify:",
        "media": META["inst_hemostat.webp"],
        "options": ["Needle holder", "Hemostatic / Artery forceps (Kelly / Mosquito family)", "Kocher's forceps", "Metzenbaum scissors"],
        "answerIndex": 1,
        "findingTitle": "Hemostatic / Artery Forceps",
        "rationale": "Transverse serrations distinguish artery forceps from the cross-hatched jaws of a needle holder and the interlocking tip tooth of a Kocher!"
    },
    {
        "id": "spot-35-ett",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "What does the **blue pilot balloon** on this cuffed endotracheal tube (ETT) let you monitor?",
        "media": META["inst_ett.webp"],
        "options": ["Blood pressure", "Rough inflation state/pressure of the distal tracheal cuff", "End-tidal CO2 level", "Core temperature"],
        "answerIndex": 1,
        "findingTitle": "Endotracheal Tube (ETT) — Pilot Balloon & Murphy Eye",
        "rationale": "Always check the pilot balloon & cuff integrity before intubation. The side hole at the tip (Murphy eye) prevents complete occlusion if the bevel abuts the tracheal wall."
    },
    {
        "id": "spot-36-tracheostomy",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "A patient with this metallic double-lumen **Jackson tracheostomy tube** suddenly develops loud noisy breathing from a thick mucus plug. Immediate first move?",
        "media": META["inst_tracheostomy.webp"],
        "options": ["Push the tube deeper blindly", "Remove & clean the **inner cannula** while delivering O2", "Cut the neck ties", "Order abdominal CT"],
        "answerIndex": 1,
        "findingTitle": "Metallic Double-Lumen Tracheostomy Tube",
        "rationale": "The inner cannula can be unlocked and removed rapidly at bedside to clear obstructing mucus crusts immediately without losing the airway!"
    },
    {
        "id": "spot-37-hernia-mesh",
        "type": "spotter",
        "category": "Instruments",
        "prompt": "In open Lichtenstein groin hernia repair using this polypropylene mesh, covering which landmark by **1.5–2 cm** prevents the #1 cause of recurrence?",
        "media": META["inst_hernia_mesh.webp"],
        "options": ["Umbilicus", "Pubic tubercle (medially)", "Xiphoid process", "Costal margin"],
        "answerIndex": 1,
        "findingTitle": "Lichtenstein Polypropylene Hernia Mesh",
        "rationale": "Insufficient medial overlap over the **pubic tubercle** is the classic technical cause of direct medial recurrence after Lichtenstein repair!"
    },
]
for ns in new_sp:
    if ns["id"] not in seen_d:
        drills.append(ns)
sdata["modules"][0]["title"] = f"Real Medical Image Spotter Atlas ({len(drills)} Classics)"
sp.write_text(json.dumps(sdata, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"[OK] Spotters now has {len(drills)} real scans")

# 4. Attach hernia mesh photo to mod-new-hernias briefing
cp = DATA / "new" / "pack_new_core_surgery.json"
cdata = json.loads(cp.read_text(encoding="utf-8"))
for mod in cdata.get("modules", []):
    if mod["id"] == "mod-new-hernias":
        b0 = mod["briefing"][0]
        b0.setdefault("media", [])
        if not any("inst_hernia_mesh.webp" in m.get("src", "") for m in b0["media"]):
            b0["media"].append(META["inst_hernia_mesh.webp"])
cp.write_text(json.dumps(cdata, indent=2, ensure_ascii=False), encoding="utf-8")

# 5. Upgrade videos.json with 8 oEmbed-verified direct embeddable YouTube IDs!
vp = DATA / "new" / "videos.json"
vdata = json.loads(vp.read_text(encoding="utf-8"))
yt_map = {
    "vid-icd-insertion": ("cDGmYXsY95s", "DrFRADZI (YouTube Embedded)", "Verified oEmbed — embeds directly inside app + full offline storyboard below."),
    "vid-efast-trauma": ("F88B5-w0qAY", "POCUS 101 (YouTube Embedded)", "Verified oEmbed — embeds directly inside app + full offline storyboard below."),
    "vid-lap-chole-cvs": ("wd8NnqnMS68", "SAGES — Minimally Invasive Surgery Videos", "Official SAGES lecture embedded directly + CVS checkpoint quiz."),
    "vid-suturing-osce": ("z8oWv-nVO6g", "Geeky Medics (YouTube Embedded)", "Verified oEmbed — Simple interrupted suture OSCE guide."),
    "vid-piv-abg-foley": ("0BSv4iN8T2E", "Geeky Medics (YouTube Embedded)", "Verified oEmbed — How to take an ABG OSCE guide."),
    "vid-airway-mallampati": ("0e8etMhOLOY", "YouTube Embedded (Airway Assessment)", "Verified oEmbed — Mallampati classification guide."),
}
existing_vids = {v["id"] for v in vdata["videos"]}
for v in vdata["videos"]:
    if v["id"] in yt_map:
        yid, sname, note = yt_map[v["id"]]
        v["accessType"] = "youtube"
        v["youtubeId"] = yid
        v["sourceName"] = sname
        v["licenseNote"] = note

extra_vids = [
    {
        "id": "vid-central-line-btk",
        "title": "Central Venous Catheter (CVC) Placement — Bedside Procedure",
        "category": "Trauma & ER",
        "wing": "Critical Care & Resus",
        "sourceName": "Behind The Knife: The Surgery Podcast",
        "licenseNote": "Verified oEmbed — Surgeon-led bedside procedure walkthrough.",
        "accessType": "youtube",
        "youtubeId": "DgQbQSBYeQU",
        "durationLabel": "Embedded",
        "moduleIds": ["gs-shock-resus", "skill-piv-abg"],
        "chapters": [
          {"time": "00:00", "title": "Positioning & Ultrasound Setup", "note": "Trendelenburg + sterile full-barrier drape."},
          {"time": "05:00", "title": "Seldinger Technique", "note": "Never let go of the guidewire!"}
        ],
        "storyboard": [],
        "checkpoint": {
            "prompt": "What is the single most critical manual safety rule while inserting a central line via the Seldinger technique?",
            "options": [
                "Always keep one hand on the guidewire at all times",
                "Push the dilator as far as possible past the guidewire",
                "Skip ultrasound to save 2 minutes",
                "Advance without checking venous return"
            ],
            "answerIndex": 0,
            "rationale": "Losing grip of the guidewire causes intravascular guidewire embolization — keep constant visual & physical control of the wire until removed!"
        }
    },
    {
        "id": "vid-male-foley-osce",
        "title": "Male Urethral Catheterisation (Foley) — OSCE Guide",
        "category": "Bedside Skills",
        "wing": "Night Duty Skills",
        "sourceName": "Geeky Medics (YouTube Embedded)",
        "licenseNote": "Verified oEmbed — Step-by-step sterile technique.",
        "accessType": "youtube",
        "youtubeId": "hKiakPX6AdQ",
        "durationLabel": "Embedded",
        "moduleIds": ["skill-ryles-foley"],
        "chapters": [
          {"time": "00:00", "title": "Aseptic Prep & Lignocaine Gel", "note": "Wait 3–5 min for lubrication/analgesia."},
          {"time": "04:00", "title": "Advance to Y-Junction", "note": "Confirm urine flow BEFORE inflating balloon."}
        ],
        "storyboard": [
          {"step": 1, "title": "Confirm Foley Balloon Inside Bladder", "caption": "Advance to the hub/bifurcation and see urine return BEFORE inflating with sterile water.", "image": "./images/foley_catheter_diagram.webp"}
        ]
    },
]
for ev in extra_vids:
    if ev["id"] not in existing_vids:
        vdata["videos"].append(ev)
vp.write_text(json.dumps(vdata, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"[OK] videos.json now has {len(vdata['videos'])} direct embedded YouTube videos!")

# 6. Clean up temporary candidates folder
shutil.rmtree(CAND, ignore_errors=True)
print("[OK] Cleaned up scripts/candidates/")
