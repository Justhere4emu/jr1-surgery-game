#!/usr/bin/env python3
"""
Wave E: Search YouTube & strictly verify every video ID via official oEmbed API.
Emits scripts/wave_e_verified.json with real verified videoId, title, and author.
"""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(r"C:\JR1Temp\jr1-surgery-game\scripts\wave_e_verified.json")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126.0 Safari/537.36"

TARGETS = [
    ("vid-knot-two-hand", "Two-Hand Surgical Knot Tying Tutorial", "Bedside Skills", "Night Duty Skills", ["skill-suturing-knots"], "two hand surgical knot tying tutorial square knot"),
    ("vid-instrument-tie", "Instrument Tie Surgical Suturing", "Bedside Skills", "Night Duty Skills", ["skill-suturing-knots"], "instrument tie suture surgical skills tutorial"),
    ("vid-vertical-mattress", "Vertical Mattress Suture — OSCE Guide", "Bedside Skills", "Night Duty Skills", ["skill-suturing-knots"], "vertical mattress suture Geeky Medics OR surgical"),
    ("vid-subcuticular", "Subcuticular Continuous Suture Technique", "Bedside Skills", "Night Duty Skills", ["skill-suturing-knots"], "subcuticular suture technique surgical tutorial"),
    ("vid-abscess-id", "Incision and Drainage (I&D) of Skin Abscess", "Bedside Skills", "Night Duty Skills", ["skill-id-debride"], "incision and drainage abscess procedure Larry Mellick OR Behind the Knife"),
    ("vid-ng-tube", "Nasogastric (NG / Ryle's) Tube Insertion OSCE", "Bedside Skills", "Night Duty Skills", ["skill-ryles-foley"], "Geeky Medics NG tube nasogastric insertion OSCE"),
    ("vid-female-foley", "Female Urethral Catheterisation (Foley) OSCE", "Bedside Skills", "Night Duty Skills", ["skill-ryles-foley"], "Geeky Medics female catheterisation OSCE"),
    ("vid-piv-cannula", "Peripheral IV Cannulation — OSCE Guide", "Bedside Skills", "Night Duty Skills", ["skill-piv-abg"], "Geeky Medics cannulation OSCE guide"),
    ("vid-paracentesis", "Abdominal Paracentesis (Diagnostic & Therapeutic)", "Bedside Skills", "Night Duty Skills", ["gs-shock-resus", "gs-biliary-pancreatitis"], "paracentesis procedure Behind the Knife OR Larry Mellick"),
    ("vid-thoracentesis", "Thoracentesis (Pleural Aspiration) Procedure", "Bedside Skills", "Night Duty Skills", ["skill-icd-insertion"], "thoracentesis ultrasound guided procedure Behind the Knife OR EM:RAP"),
    ("vid-lp", "Lumbar Puncture Procedure & Landmarks", "Bedside Skills", "Night Duty Skills", ["reg-as-pitviper-je"], "lumbar puncture procedure Geeky Medics OR Larry Mellick"),
    ("vid-trauma-xabcde", "Trauma Primary Survey (ATLS xABCDE) Demo", "Trauma & ER", "Trauma & Resus", ["gs-trauma-xabcde"], "ATLS trauma primary survey ABCDE OSCE simulation"),
    ("vid-cric", "Emergency Cricothyroidotomy (Surgical Airway)", "Trauma & ER", "Trauma & Resus", ["ent-airway-deep-neck", "anes-preop-airway"], "surgical cricothyroidotomy bougie procedure Behind the Knife OR EM:RAP"),
    ("vid-io-access", "Intraosseous (IO) Vascular Access in Shock", "Trauma & ER", "Trauma & Resus", ["gs-trauma-xabcde", "gs-shock-resus"], "EZ-IO intraosseous access emergency medicine procedure"),
    ("vid-lap-appy", "Laparoscopic Appendectomy — Step-by-Step", "Laparoscopic & OT", "Acute Abdomen", ["gs-acute-appendicitis"], "laparoscopic appendectomy step by step SAGES OR surgical"),
    ("vid-lichtenstein", "Open Lichtenstein Inguinal Hernia Mesh Repair", "Laparoscopic & OT", "Core Surgery", ["mod-new-hernias", "prep-hernia-jaundice-viva"], "Lichtenstein inguinal hernia repair step by step surgical"),
    ("vid-thyroidectomy", "Total Thyroidectomy & RLN Identification", "Laparoscopic & OT", "Core Surgery", ["mod-new-thyroid", "prep-thyroid-bethesda"], "total thyroidectomy recurrent laryngeal nerve anatomy surgical"),
    ("vid-abdo-exam", "Abdominal Examination — Surgery OSCE Guide", "Exam & OSCE", "Viva & OSCE", ["gs-acute-appendicitis", "viva-labs-core"], "Geeky Medics abdominal examination OSCE guide"),
    ("vid-breast-exam", "Breast Examination — Surgery OSCE Guide", "Exam & OSCE", "Viva & OSCE", ["mod-new-breast", "prep-breast-triple"], "Geeky Medics breast examination OSCE guide"),
    ("vid-thyroid-exam", "Thyroid / Neck Examination — Surgery OSCE Guide", "Exam & OSCE", "Viva & OSCE", ["mod-new-thyroid", "prep-thyroid-bethesda"], "Geeky Medics thyroid examination OSCE guide"),
    ("vid-arterial-exam", "Lower Limb Arterial Examination — OSCE Guide", "Exam & OSCE", "Viva & OSCE", ["prep-ali-rutherford", "mod-new-hpb-vascular"], "Geeky Medics lower limb arterial examination OSCE"),
    ("vid-venous-exam", "Lower Limb Venous / Varicose Veins Exam OSCE", "Exam & OSCE", "Viva & OSCE", ["mod-new-hpb-vascular"], "Geeky Medics venous system examination varicose veins OSCE"),
    ("vid-hernia-exam", "Groin / Inguinal Hernia Examination — OSCE Guide", "Exam & OSCE", "Viva & OSCE", ["mod-new-hernias", "prep-hernia-jaundice-viva"], "Geeky Medics hernia examination OSCE guide"),
]

BLOCK_AUTHORS = ("news", "music", "vevo", "movie", "trailer", "tiktok")


def search_yt_ids(query: str) -> list[str]:
    u = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)
    req = urllib.request.Request(u, headers={"User-Agent": UA})
    html = urllib.request.urlopen(req, timeout=15).read().decode("utf-8", errors="ignore")
    ids: list[str] = []
    for m in re.finditer(r'"videoId":"([a-zA-Z0-9_-]{11})"', html):
        vid = m.group(1)
        if vid not in ids:
            ids.append(vid)
        if len(ids) >= 6:
            break
    return ids


def verify_oembed(vid: str) -> dict | None:
    u = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json"
    try:
        req = urllib.request.Request(u, headers={"User-Agent": UA})
        d = json.loads(urllib.request.urlopen(req, timeout=8).read().decode("utf-8"))
        return {"youtubeId": vid, "title": d.get("title", ""), "author": d.get("author_name", "")}
    except Exception:
        return None


def main() -> None:
    results = []
    used_ids: set[str] = {"cDGmYXsY95s", "F88B5-w0qAY", "wd8NnqnMS68", "z8oWv-nVO6g", "0BSv4iN8T2E", "0e8etMhOLOY", "DgQbQSBYeQU", "hKiakPX6AdQ"}
    for vid_id, label, cat, wing, mod_ids, q in TARGETS:
        try:
            cands = search_yt_ids(q)
        except Exception as e:
            print(f"[ERR ] {vid_id}: {e}")
            continue
        picked = None
        for cid in cands:
            if cid in used_ids:
                continue
            oe = verify_oembed(cid)
            if not oe:
                continue
            if any(b in oe["author"].lower() for b in BLOCK_AUTHORS):
                continue
            picked = oe
            break
        if picked:
            used_ids.add(picked["youtubeId"])
            print(f"[OK  ] {vid_id:24s} | {picked['youtubeId']} | {picked['author'][:32]:32s} | {picked['title'][:65]}")
            results.append({
                "id": vid_id,
                "label": label,
                "category": cat,
                "wing": wing,
                "moduleIds": mod_ids,
                "youtubeId": picked["youtubeId"],
                "ytTitle": picked["title"],
                "author": picked["author"],
            })
        else:
            print(f"[MISS] {vid_id}")
        time.sleep(0.4)

    OUT.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nVerified {len(results)}/{len(TARGETS)} new YouTube embeds -> {OUT}")


if __name__ == "__main__":
    main()
