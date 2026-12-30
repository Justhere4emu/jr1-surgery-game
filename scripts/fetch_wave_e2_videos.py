#!/usr/bin/env python3
"""Wave E2: Verify 12 more high-yield surgical/OT/ER YouTube videos via official oEmbed."""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(r"C:\JR1Temp\jr1-surgery-game\scripts\wave_e2_verified.json")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"

EXISTING_VIDS = set()
vdata = json.loads((Path(r"C:\JR1Temp\jr1-surgery-game\public\data\new\videos.json")).read_text(encoding="utf-8"))
for v in vdata["videos"]:
    if v.get("youtubeId"):
        EXISTING_VIDS.add(v["youtubeId"])

TARGETS = [
    ("vid-scrub-gown", "Surgical Scrubbing, Gowning & Gloving (Closed)", "Bedside Skills", "OT Prep", ["micro-ssi-prophylaxis", "skill-suturing-knots"], "Geeky Medics surgical scrubbing gowning gloving OSCE"),
    ("vid-horiz-mattress", "Horizontal Mattress Suture Technique", "Bedside Skills", "Night Duty Skills", ["skill-suturing-knots"], "horizontal mattress suture technique tutorial surgical"),
    ("vid-surgical-inst-tour", "Common Surgical Instruments Tour (OT/Ward)", "Bedside Skills", "OT Prep", ["skill-instruments-sutures"], "surgical instruments identification names uses MBBS surgery"),
    ("vid-local-anesthesia", "Local Anesthesia & Wound Infiltration", "Bedside Skills", "Night Duty Skills", ["skill-id-debride", "skill-suturing-knots"], "local anaesthetic infiltration suturing Geeky Medics OR EM"),
    ("vid-burn-resus", "Burn %TBSA Assessment & Fluid Resuscitation", "Trauma & ER", "Core Surgery", ["mod-new-burns-deep", "prep-burns-resus"], "burn resuscitation rule of nines Parkland ATLS"),
    ("vid-fasciotomy", "Lower Leg 4-Compartment Fasciotomy Overview", "Laparoscopic & OT", "Trauma & Resus", ["ortho-compartment-open-fx", "mod-new-ali-uro-neuro-deep"], "four compartment fasciotomy lower leg anatomy procedure"),
    ("vid-tourniquet-bleed", "Catastrophic Bleed & Arterial Tourniquet", "Trauma & ER", "Trauma & Resus", ["gs-trauma-xabcde"], "how to apply combat tourniquet CAT stop the bleed"),
    ("vid-mastectomy-slnb", "Sentinel Lymph Node Biopsy & Breast Cancer Surgery", "Laparoscopic & OT", "Core Surgery", ["mod-new-breast", "prep-breast-triple"], "sentinel lymph node biopsy breast cancer surgery explained"),
    ("vid-tapp-tep", "Laparoscopic Inguinal Hernia Repair (TEP / TAPP)", "Laparoscopic & OT", "Core Surgery", ["mod-new-hernias"], "SAGES laparoscopic inguinal hernia TEP TAPP anatomy"),
    ("vid-colorectal-tme", "Rectal Cancer — Total Mesorectal Excision (TME)", "Laparoscopic & OT", "Core Surgery", ["mod-new-colorectal"], "SAGES total mesorectal excision TME rectal cancer"),
    ("vid-scrotal-exam", "Testicular & Scrotal Examination OSCE", "Exam & OSCE", "Viva & OSCE", ["prep-urology-emergencies", "mod-new-ali-uro-neuro-deep"], "Geeky Medics testicular examination OSCE guide"),
    ("vid-lump-exam", "Lump & Swelling Examination OSCE", "Exam & OSCE", "Viva & OSCE", ["viva-labs-core", "mod-new-onc-plastics-uro"], "Geeky Medics lump examination OSCE guide"),
    ("vid-hand-hygiene-who", "WHO Hand Hygiene Technique (6 Steps)", "Bedside Skills", "Ward Safety", ["psm-ic-ebm-tetanus"], "WHO hand hygiene rub technique steps"),
    ("vid-ecg-interp", "Systematic 12-Lead ECG Interpretation OSCE", "Exam & OSCE", "Diagnostics", ["biochem-electrolytes-acute"], "Geeky Medics ECG interpretation systematic OSCE"),
]


def search_yt_ids(q: str) -> list[str]:
    u = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(q)
    html = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=15).read().decode("utf-8", errors="ignore")
    ids = []
    for m in re.finditer(r'"videoId":"([a-zA-Z0-9_-]{11})"', html):
        vid = m.group(1)
        if vid not in ids:
            ids.append(vid)
        if len(ids) >= 6:
            break
    return ids


def verify_oe(vid: str) -> dict | None:
    try:
        u = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json"
        d = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=8).read().decode())
        return {"youtubeId": vid, "title": d.get("title", ""), "author": d.get("author_name", "")}
    except Exception:
        return None


def main() -> None:
    out = []
    used = set(EXISTING_VIDS)
    for vid_id, label, cat, wing, mods, q in TARGETS:
        try:
            cands = search_yt_ids(q)
        except Exception as e:
            print(f"[ERR ] {vid_id}: {e}")
            continue
        picked = None
        for cid in cands:
            if cid in used:
                continue
            oe = verify_oe(cid)
            if oe:
                picked = oe
                break
        if picked:
            used.add(picked["youtubeId"])
            print(f"[OK  ] {vid_id:24s} | {picked['youtubeId']} | {picked['author'][:28]:28s} | {picked['title'][:58]}")
            out.append({
                "id": vid_id,
                "label": label,
                "category": cat,
                "wing": wing,
                "moduleIds": mods,
                "youtubeId": picked["youtubeId"],
                "ytTitle": picked["title"],
                "author": picked["author"],
            })
        else:
            print(f"[MISS] {vid_id}")
        time.sleep(0.3)
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nVerified {len(out)}/{len(TARGETS)} Wave E2 YouTube embeds -> {OUT}")


if __name__ == "__main__":
    main()
