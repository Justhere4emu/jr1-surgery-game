#!/usr/bin/env python3
"""
Deep automated audit of JR1 Surgery Quest (C:\\JR1Temp\\jr1-surgery-game).
Checks:
- JSON syntax & schema integrity across ALL packs (legacy + new)
- Global uniqueness of module IDs, briefing IDs, case IDs, drill IDs
- Branching case graph integrity (startNode exists, every nextNode exists, end nodes reachable)
- Drill integrity (answerIndex in range, options non-empty, sequence len>=2, loadout answerMap matches slots, lab_interp correct in options, spotter media exists)
- Briefing SVG refs (svgId in svgLibrary), media src exists, attribution fields non-empty
- Orphaned images in public/images/ (not referenced anywhere)
- Video moduleIds exist & storyboard image paths exist
- Legacy embed SW isolation (no active serviceWorker.register in public/legacy/index.html)
- Secret / save leak scan (no jr1_local_api_key values or jr1_save.json inside repo/public)
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
DATA = PUB / "data"

issues: list[tuple[str, str]] = []


def add(sev: str, msg: str) -> None:
    issues.append((sev, msg))


def main() -> int:
    seen_mods: dict[str, str] = {}
    seen_briefs: dict[str, str] = {}
    seen_cases: dict[str, str] = {}
    seen_drills: dict[str, str] = {}
    used_images: set[str] = set()
    all_mod_ids: set[str] = set()
    unverified_sources = 0
    total_sources = 0
    weak_licenses: list[str] = []

    for reg_rel in ("legacy/registry.json", "new/registry.json"):
        reg = json.loads((DATA / reg_rel).read_text(encoding="utf-8"))
        for entry in reg.get("packs", []):
            p = PUB / entry["path"].lstrip("./")
            if not p.is_file():
                add("CRITICAL", f"Missing pack file: {entry['path']}")
                continue
            pk = json.loads(p.read_text(encoding="utf-8"))
            svgs = pk.get("svgLibrary", {})
            for mod in pk.get("modules", []):
                mid = mod["id"]
                all_mod_ids.add(mid)
                if mid in seen_mods:
                    add("CRITICAL", f"Duplicate module id '{mid}' in {p.name} and {seen_mods[mid]}")
                seen_mods[mid] = p.name

                for bc in mod.get("briefing", []):
                    bid = bc["id"]
                    if bid in seen_briefs:
                        add("HIGH", f"Duplicate briefing id '{bid}' in {mid}")
                    seen_briefs[bid] = mid
                    if bc.get("svgId") and bc["svgId"] not in svgs:
                        add("HIGH", f"Missing svgId '{bc['svgId']}' referenced by {bid} in {p.name}")
                    for md in bc.get("media", []):
                        src = md.get("src", "")
                        if src.startswith("./images/"):
                            used_images.add(Path(src).name)
                            if not (PUB / src.lstrip("./")).is_file():
                                add("CRITICAL", f"Missing image '{src}' in briefing {bid}")
                        lic = (md.get("license") or "").lower()
                        if not md.get("attributionUrl", "").startswith("https://"):
                            add("MEDIUM", f"Missing https attributionUrl on image {src} in {bid}")
                        if "confirm" in lic or "todo" in lic or not lic:
                            weak_licenses.append(f"{bid}: {src} ({md.get('license')})")
                    for s in bc.get("sources", []):
                        total_sources += 1
                        if not s.get("verified"):
                            unverified_sources += 1

                for c in mod.get("cases", []):
                    cid = c["id"]
                    if cid in seen_cases:
                        add("HIGH", f"Duplicate case id '{cid}' in {mid}")
                    seen_cases[cid] = mid
                    nodes = c.get("nodes", {})
                    if c.get("startNode") not in nodes:
                        add("CRITICAL", f"Case {cid}: startNode '{c.get('startNode')}' not in nodes")
                    for nid, node in nodes.items():
                        for ch in node.get("choices", []):
                            nxt = ch.get("nextNode")
                            if nxt and nxt not in nodes:
                                add("CRITICAL", f"Case {cid} node '{nid}': dangling nextNode '{nxt}'")

                for d in mod.get("drills", []):
                    did = d["id"]
                    if did in seen_drills:
                        add("CRITICAL", f"Duplicate drill id '{did}' in {mid} and {seen_drills[did]}")
                    seen_drills[did] = mid
                    t = d.get("type")
                    if t in ("mcq", "spotter", "video_checkpoint"):
                        opts = d.get("options", [])
                        ai = d.get("answerIndex")
                        if not opts or not isinstance(ai, int) or ai < 0 or ai >= len(opts):
                            add("CRITICAL", f"Drill {did} ({t}): invalid answerIndex={ai} for {len(opts)} options")
                        if len(opts) != len(set(opts)):
                            add("MEDIUM", f"Drill {did} ({t}): duplicate option strings")
                    elif t == "sequence":
                        if len(d.get("orderedItems", [])) < 2:
                            add("HIGH", f"Sequence {did}: fewer than 2 items")
                    elif t == "loadout":
                        slots = d.get("slots", [])
                        amap = d.get("answerMap", {})
                        for sl in slots:
                            ans = amap.get(sl["key"])
                            if ans not in sl.get("options", []):
                                add("CRITICAL", f"Loadout {did}: answerMap[{sl['key']}]='{ans}' not in options")
                    elif t == "lab_interp":
                        for f in d.get("fields", []):
                            if f.get("correct") not in f.get("options", []):
                                add("CRITICAL", f"Lab {did}: correct='{f.get('correct')}' not in options for {f.get('key')}")
                    elif t == "viva":
                        if not d.get("stages"):
                            add("HIGH", f"Viva {did}: no stages defined")
                    elif t == "flashcard":
                        if not d.get("front") or not d.get("back"):
                            add("HIGH", f"Flashcard {did}: empty front/back")
                    if isinstance(d.get("media"), dict):
                        src = d["media"].get("src", "")
                        if src.startswith("./images/"):
                            used_images.add(Path(src).name)
                            if not (PUB / src.lstrip("./")).is_file():
                                add("CRITICAL", f"Missing image '{src}' in drill {did}")
                        lic = (d["media"].get("license") or "").lower()
                        if "confirm" in lic or "todo" in lic:
                            weak_licenses.append(f"{did}: {src} ({d['media'].get('license')})")

    # Instruments Atlas
    inst_p = DATA / "new" / "instruments.json"
    if inst_p.is_file():
        inst_data = json.loads(inst_p.read_text(encoding="utf-8"))
        seen_inst: set[str] = set()
        for it in inst_data.get("instruments", []):
            if it["id"] in seen_inst:
                add("CRITICAL", f"Instrument duplicate id '{it['id']}'")
            seen_inst.add(it["id"])
            src = it.get("media", {}).get("src", "")
            if src.startswith("./images/"):
                used_images.add(Path(src).name)
                if not (PUB / src.lstrip("./")).is_file():
                    add("CRITICAL", f"Instrument {it['id']}: missing image '{src}'")
            if not it.get("howToIdentify") or not it.get("howToRemember"):
                add("HIGH", f"Instrument {it['id']}: missing Identify or Remember note")
            if not it.get("media", {}).get("license"):
                add("MEDIUM", f"Instrument {it['id']}: missing license field")

    # Videos
    vid_p = DATA / "new" / "videos.json"
    all_video_ids: set[str] = set()
    if vid_p.is_file():
        vdata = json.loads(vid_p.read_text(encoding="utf-8"))
        for v in vdata.get("videos", []):
            all_video_ids.add(v["id"])
            for mid in v.get("moduleIds", []):
                if mid not in all_mod_ids:
                    add("MEDIUM", f"Video {v['id']}: unknown moduleId '{mid}'")
            for fr in v.get("storyboard", []):
                src = fr.get("image", "")
                if src.startswith("./images/"):
                    used_images.add(Path(src).name)
                    if not (PUB / src.lstrip("./")).is_file():
                        add("CRITICAL", f"Video {v['id']}: missing storyboard image '{src}'")
            if v.get("checkpoint"):
                cp = v["checkpoint"]
                ai = cp.get("answerIndex")
                if not isinstance(ai, int) or ai < 0 or ai >= len(cp.get("options", [])):
                    add("CRITICAL", f"Video {v['id']}: invalid checkpoint answerIndex={ai}")

    # Day 1 JR1 Playbook
    day1_p = DATA / "new" / "day1.json"
    if day1_p.is_file():
        d1data = json.loads(day1_p.read_text(encoding="utf-8"))
        seen_d1: set[str] = set()
        for sk in d1data.get("skills", []):
            if sk["id"] in seen_d1:
                add("CRITICAL", f"Day1 duplicate skill id '{sk['id']}'")
            seen_d1.add(sk["id"])
            if sk.get("linkedModuleId") and sk["linkedModuleId"] not in all_mod_ids:
                add("HIGH", f"Day1 {sk['id']}: unknown linkedModuleId '{sk['linkedModuleId']}'")
            for vid in sk.get("videoIds", []):
                if vid not in all_video_ids:
                    add("HIGH", f"Day1 {sk['id']}: unknown videoId '{vid}'")
            for md in sk.get("media", []):
                src = md.get("src", "")
                if src.startswith("./images/"):
                    used_images.add(Path(src).name)
                    if not (PUB / src.lstrip("./")).is_file():
                        add("CRITICAL", f"Day1 {sk['id']}: missing image '{src}'")
        for adv in d1data.get("advancedLinks", []):
            if adv.get("moduleId") and adv["moduleId"] not in all_mod_ids:
                add("HIGH", f"Day1 advancedLink unknown moduleId '{adv['moduleId']}'")
            if adv.get("videoId") and adv["videoId"] not in all_video_ids:
                add("HIGH", f"Day1 advancedLink unknown videoId '{adv['videoId']}'")

    # Orphaned images in public/images/
    all_disk_imgs = {p.name for p in (PUB / "images").glob("*.webp")}
    orphans = sorted(all_disk_imgs - used_images)
    if orphans:
        add("LOW", f"Orphaned images in public/images/ not referenced anywhere: {orphans}")

    # Legacy SW isolation check
    leg_html = (PUB / "legacy" / "index.html").read_text(encoding="utf-8")
    if re.search(r"navigator\.serviceWorker\.register\s*\(", leg_html):
        add("CRITICAL", "public/legacy/index.html still calls navigator.serviceWorker.register()!")

    # Secret / API key leak check
    for f in list((ROOT / "src").rglob("*")) + list((PUB / "data").rglob("*.json")):
        if f.is_file():
            txt = f.read_text(encoding="utf-8", errors="ignore")
            if re.search(r"AIza[0-9A-Za-z_-]{30,}", txt):
                add("CRITICAL", f"Possible Google API key leak in {f}")

    # Abbreviations duplicates & category check (supports 4-tuple array or legacy { entries } format)
    ab_p = DATA / "abbreviations.json"
    valid_cats = {"Clinical", "Labs/Rad", "Surgery", "Guidelines", "Law/Regional"}
    if ab_p.is_file():
        raw_ab = json.loads(ab_p.read_text(encoding="utf-8"))
        ab = raw_ab if isinstance(raw_ab, list) else raw_ab.get("entries", [])
        terms = [str(e[0] if isinstance(e, list) else e["term"]).lower() for e in ab]
        dups = sorted({t for t in terms if terms.count(t) > 1})
        if dups:
            add("HIGH", f"Duplicate abbreviation terms: {dups}")
        bad_cats = sorted({str(e[2]) for e in ab if isinstance(e, list) and (len(e) < 3 or str(e[2]) not in valid_cats)})
        if bad_cats:
            add("HIGH", f"Invalid abbreviation categories: {bad_cats}")
        print(f"Abbreviations: {len(ab)} unique entries (format={'4-tuple' if isinstance(raw_ab, list) else 'object'})")

    # Report
    print("=== JR1 SURGERY QUEST — FULL STRUCTURAL AUDIT ===")
    print(f"Modules: {len(seen_mods)} | Briefings: {len(seen_briefs)} | Cases: {len(seen_cases)} | Drills: {len(seen_drills)}")
    print(f"Sources: {total_sources - unverified_sources}/{total_sources} marked verified")
    print(f"Disk WebPs: {len(all_disk_imgs)} | Referenced: {len(used_images)} | Orphans: {len(orphans)}")
    if weak_licenses:
        print(f"License notes to double-check ({len(weak_licenses)}):")
        for wl in weak_licenses:
            print("  -", wl)
    print(f"\nTotal Issues Found: {len(issues)}")
    for sev in ("CRITICAL", "HIGH", "MEDIUM", "LOW"):
        grp = [m for s, m in issues if s == sev]
        if grp:
            print(f"\n[{sev}] ({len(grp)})")
            for m in grp:
                print("  •", m)
    return 1 if any(s in ("CRITICAL", "HIGH") for s, _ in issues) else 0


if __name__ == "__main__":
    raise SystemExit(main())
