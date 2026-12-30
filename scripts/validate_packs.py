#!/usr/bin/env python3
"""Validate all JSON content packs, image references, unique IDs, videos, and abbreviations."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
DATA = PUB / "data"


def main() -> int:
    errors = 0
    seen_mod_ids: set[str] = set()
    seen_drill_ids: set[str] = set()
    drill_counts: dict[str, int] = {}
    mod_count = 0
    legacy_mods = 0
    new_mods = 0
    img_refs = 0

    for reg_path in (DATA / "legacy" / "registry.json", DATA / "new" / "registry.json"):
        reg = json.loads(reg_path.read_text(encoding="utf-8"))
        for entry in reg["packs"]:
            p = PUB / entry["path"].lstrip("./")
            if not p.is_file():
                print(f"[ERR] Missing pack file: {p}")
                errors += 1
                continue
            pack = json.loads(p.read_text(encoding="utf-8"))
            for mod in pack.get("modules", []):
                mod_count += 1
                mid = mod["id"]
                if mid in seen_mod_ids:
                    print(f"[ERR] Duplicate module ID: {mid}")
                    errors += 1
                seen_mod_ids.add(mid)
                if (mod.get("origin") or pack.get("origin")) == "new":
                    new_mods += 1
                else:
                    legacy_mods += 1

                for bc in mod.get("briefing", []):
                    for md in bc.get("media", []):
                        src = md.get("src", "")
                        img_refs += 1
                        if src.startswith("./images/"):
                            img_path = PUB / src.lstrip("./")
                            if not img_path.is_file():
                                print(f"[ERR] Missing briefing image: {src} in {mid}")
                                errors += 1

                for d in mod.get("drills", []):
                    did = d["id"]
                    if did in seen_drill_ids:
                        print(f"[ERR] Duplicate drill ID: {did}")
                        errors += 1
                    seen_drill_ids.add(did)
                    t = d.get("type", "unknown")
                    drill_counts[t] = drill_counts.get(t, 0) + 1
                    if "media" in d and isinstance(d["media"], dict):
                        src = d["media"].get("src", "")
                        img_refs += 1
                        if src.startswith("./images/") and not (PUB / src.lstrip("./")).is_file():
                            print(f"[ERR] Missing drill image: {src} in {did}")
                            errors += 1

    # Videos & abbreviations
    vids = json.loads((DATA / "new" / "videos.json").read_text(encoding="utf-8"))
    for v in vids.get("videos", []):
        for fr in v.get("storyboard", []):
            img = fr.get("image")
            if img and img.startswith("./images/") and not (PUB / img.lstrip("./")).is_file():
                print(f"[ERR] Missing storyboard image: {img} in {v['id']}")
                errors += 1

    abbrs = json.loads((DATA / "abbreviations.json").read_text(encoding="utf-8"))
    abbr_count = len(abbrs.get("entries", []))

    print(f"Modules: {mod_count} total ({legacy_mods} legacy, {new_mods} new)")
    print(f"Drills:  {sum(drill_counts.values())} total -> {drill_counts}")
    print(f"Videos:  {len(vids.get('videos', []))}")
    print(f"Legend:  {abbr_count} abbreviations")
    print(f"Image refs checked: {img_refs}")
    print(f"Errors: {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
