#!/usr/bin/env python3
"""
Non-destructive migration from C:\\JR1Temp\\jr1-night-duty into jr1-surgery-game.
- Copies all 34 WebP clinical images -> public/images/
- Copies app icons -> public/icons/
- Copies all 12 packs + registry -> public/data/legacy/ (with origin: "legacy" metadata)
- Copies process_images.py -> scripts/process_images.py
- Copies the complete legacy app -> public/legacy/ (SW registration disabled + Back button)
"""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

SRC = Path(r"C:\JR1Temp\jr1-night-duty")
DST = Path(__file__).resolve().parent.parent


def copy_images_and_icons() -> None:
    src_imgs = SRC / "images"
    dst_imgs = DST / "public" / "images"
    dst_imgs.mkdir(parents=True, exist_ok=True)
    count = 0
    for f in sorted(src_imgs.glob("*.webp")):
        shutil.copy2(f, dst_imgs / f.name)
        count += 1
    print(f"[OK] Copied {count} clinical .webp images -> public/images/")

    src_icons = SRC / "icons"
    dst_icons = DST / "public" / "icons"
    dst_icons.mkdir(parents=True, exist_ok=True)
    ic = 0
    for f in sorted(src_icons.glob("*.png")):
        shutil.copy2(f, dst_icons / f.name)
        ic += 1
    print(f"[OK] Copied {ic} icons -> public/icons/")

    shutil.copy2(SRC / "scripts" / "process_images.py", DST / "scripts" / "process_images.py")
    print("[OK] Copied scripts/process_images.py")


def copy_legacy_packs() -> None:
    src_packs = SRC / "packs"
    dst_packs = DST / "public" / "data" / "legacy"
    dst_packs.mkdir(parents=True, exist_ok=True)

    reg = json.loads((src_packs / "registry.json").read_text(encoding="utf-8"))
    new_reg_packs = []
    for entry in reg["packs"]:
        fn = Path(entry["path"]).name
        src_file = src_packs / fn
        pack_data = json.loads(src_file.read_text(encoding="utf-8"))
        pack_data["origin"] = "legacy"
        for mod in pack_data.get("modules", []):
            mod["origin"] = "legacy"
        (dst_packs / fn).write_text(
            json.dumps(pack_data, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        new_entry = dict(entry)
        new_entry["path"] = f"./data/legacy/{fn}"
        new_entry["origin"] = "legacy"
        new_reg_packs.append(new_entry)

    out_reg = {
        "registryVersion": reg.get("registryVersion", "1.4.0"),
        "origin": "legacy",
        "packs": new_reg_packs,
    }
    (dst_packs / "registry.json").write_text(
        json.dumps(out_reg, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"[OK] Migrated {len(new_reg_packs)} legacy packs + registry -> public/data/legacy/")


def copy_legacy_app_shell() -> None:
    """Embed untouched legacy app under public/legacy/ so 1-button switch works safely."""
    dst_leg = DST / "public" / "legacy"
    if dst_leg.exists():
        shutil.rmtree(dst_leg)
    dst_leg.mkdir(parents=True, exist_ok=True)

    # Copy packs, images, icons, manifest into legacy/
    for sub in ("packs", "images", "icons"):
        shutil.copytree(SRC / sub, dst_leg / sub)
    shutil.copy2(SRC / "manifest.json", dst_leg / "manifest.json")

    html = (SRC / "index.html").read_text(encoding="utf-8")

    # Disable async serviceWorker registration cleanly (match full function body through boot)
    html = re.sub(
        r"async function registerSW\(\)\s*\{[\s\S]*?(?=\n\s*async function boot\(\))",
        "async function registerSW() { /* Disabled inside embedded /legacy/ view to protect main PWA SW */ }\n\n    ",
        html,
        count=1,
    )

    # Inject a subtle floating 'Back to JR1 Quest' button
    back_btn = """
<a href="../" id="jr1BackToNew" style="
  position:fixed;right:12px;bottom:76px;z-index:99999;
  background:#0ea5e9;color:#04101a;font:700 12px/1 system-ui,sans-serif;
  padding:9px 12px;border-radius:999px;text-decoration:none;
  box-shadow:0 6px 20px rgba(0,0,0,.45);display:flex;align-items:center;gap:6px;
  border:1px solid rgba(255,255,255,.3);
">← New Game</a>
</body>"""
    html = html.replace("</body>", back_btn, 1)

    (dst_leg / "index.html").write_text(html, encoding="utf-8")
    print("[OK] Embedded classic JR1 app -> public/legacy/ (SW disabled + Back button added)")


def main() -> None:
    copy_images_and_icons()
    copy_legacy_packs()
    copy_legacy_app_shell()
    print("\nMigration complete! Legacy source repo remains untouched.")


if __name__ == "__main__":
    main()
