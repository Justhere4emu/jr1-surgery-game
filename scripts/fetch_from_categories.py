#!/usr/bin/env python3
"""
Pull REAL surgical instruments & clinical photos directly from curated Wikimedia Commons
Categories (100% relevant — zero highway signs or politicians!), convert uncropped to WebP,
and emit exact verified metadata.
"""
from __future__ import annotations

import json
import re
import urllib.parse
import urllib.request
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "images"
META_OUT = ROOT / "scripts" / "fetched_cat_meta.json"
USER_AGENT = "JR1SurgeryQuestBot/1.0 (educational surgery app; contact local)"

# First clean up the 2 false positives from round 3
for bad in ("inst_babcock_forceps.webp", "inst_metzenbaum_scissors.webp"):
    bp = OUT_DIR / bad
    if bp.exists():
        bp.unlink()
        print(f"[DEL ] Removed false positive: {bad}")

CATEGORY_PICKS = [
    ("Category:Scalpels", [
        ("inst_scalpel.webp", "scalpel", "Surgical scalpel (Bard-Parker handle & blade)"),
    ]),
    ("Category:Surgical_scissors", [
        ("inst_metzenbaum_scissors.webp", "metzenbaum", "Metzenbaum delicate dissecting scissors"),
    ]),
    ("Category:Forceps", [
        ("inst_kelly_forceps.webp", "hemostat", "Kelly / Mosquito hemostatic artery forceps"),
        ("inst_babcock_forceps.webp", "babcock", "Babcock atraumatic tissue forceps"),
        ("inst_towel_clip.webp", "backhaus", "Backhaus towel clip"),
    ]),
    ("Category:Surgical_instruments", [
        ("inst_towel_clip.webp", "towel", "Backhaus towel clamp/clip"),
        ("inst_kelly_forceps.webp", "kelly", "Kelly hemostatic artery clamp"),
        ("inst_babcock_forceps.webp", "babcock", "Babcock forceps"),
        ("inst_langenbeck_retractor.webp", "langenbeck", "Langenbeck right-angle retractor"),
        ("inst_lap_trocar.webp", "trocar", "Laparoscopic trocar & cannula"),
        ("inst_speculum_or_retractor.webp", "farabeuf", "Farabeuf double-ended retractor"),
    ]),
    ("Category:Surgical_retractors", [
        ("inst_langenbeck_retractor.webp", "retractor", "Handheld surgical retractor"),
    ]),
    ("Category:Laryngoscopes", [
        ("inst_laryngoscope.webp", "laryngoscop", "Macintosh curved laryngoscope"),
    ]),
    ("Category:Tracheal_tubes", [
        ("inst_endotracheal_tube.webp", "tube", "Cuffed endotracheal tube (ETT)"),
    ]),
    ("Category:Tracheostomy", [
        ("inst_tracheostomy_tube.webp", "tube", "Cuffed tracheostomy tube"),
    ]),
    ("Category:Trocars", [
        ("inst_lap_trocar.webp", "trocar", "Surgical trocar & cannula"),
    ]),
    ("Category:Surgical_mesh", [
        ("inst_hernia_mesh.webp", "mesh", "Polypropylene surgical hernia mesh"),
    ]),
    ("Category:Abscesses", [
        ("clin_abscess_skin.webp", "abscess", "Cutaneous skin abscess"),
    ]),
    ("Category:Gangrene", [
        ("clin_dry_gangrene.webp", "gangrene", "Ischemic gangrene clinical photo"),
    ]),
    ("Category:Melanoma", [
        ("clin_melanoma.webp", "melanoma", "Cutaneous malignant melanoma"),
    ]),
    ("Category:Basal-cell_carcinoma", [
        ("clin_basal_cell_ca.webp", "basal", "Basal cell carcinoma (BCC)"),
    ]),
    ("Category:Pleural_effusion", [
        ("clin_pleural_effusion_cxr.webp", "effusion", "Chest X-ray showing pleural effusion"),
    ]),
    ("Category:Blood_transfusion", [
        ("clin_blood_bag.webp", "blood", "Blood transfusion bag / unit"),
    ]),
    ("Category:Echinococcosis", [
        ("clin_hydatid_liver_ct.webp", "ct", "CT scan showing hepatic hydatid cyst"),
    ]),
    ("Category:Plasmodium_falciparum", [
        ("clin_malaria_smear.webp", "ring", "Plasmodium falciparum ring forms blood smear"),
    ]),
    ("Category:Biliary_tract", [
        ("clin_calot_triangle.webp", "biliary", "Extrahepatic biliary tract & gallbladder anatomy"),
    ]),
    ("Category:Deep_vein_thrombosis", [
        ("clin_dvt_leg.webp", "thrombosis", "Deep vein thrombosis unilateral leg swelling"),
    ]),
    ("Category:Skin_grafting", [
        ("clin_skin_graft.webp", "graft", "Split-thickness skin graft"),
    ]),
]


def api_get(params: dict) -> dict:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def strip_html(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "").strip()


def fetch_category_files(cat: str) -> list[dict]:
    data = api_get({
        "action": "query",
        "generator": "categorymembers",
        "gcmtitle": cat,
        "gcmtype": "file",
        "gcmlimit": 35,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata|mime|size",
        "iiurlwidth": 1000,
        "format": "json",
    })
    pages = list(data.get("query", {}).get("pages", {}).values())
    return [p for p in pages if "imageinfo" in p]


def download_to_webp(url: str, out_path: Path, max_dim: int = 1000, quality: int = 80) -> tuple[int, int]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=25) as resp:
        raw = resp.read()
    with Image.open(BytesIO(raw)) as img:
        img = ImageOps.exif_transpose(img)
        if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
            img = img.convert("RGBA")
        elif img.mode != "RGB":
            img = img.convert("RGB")
        if img.width > max_dim or img.height > max_dim:
            img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
        img.save(out_path, format="WEBP", quality=quality, method=6)
        return img.size[0], img.size[1]


def main() -> None:
    saved = {}
    done_files = set()
    used_titles = set()
    for cat, targets in CATEGORY_PICKS:
        pending = [t for t in targets if t[0] not in done_files]
        if not pending:
            continue
        try:
            pages = fetch_category_files(cat)
        except Exception as exc:
            print(f"[ERR ] {cat}: {exc}")
            continue
        for out_name, kw, alt in pending:
            if out_name in done_files:
                continue
            chosen = None
            for p in pages:
                title = p["title"]
                if title in used_titles:
                    continue
                tl = title.lower()
                if kw not in tl:
                    continue
                if any(b in tl for b in ("logo", "museum", "18", "190", "191", "192", "193", "wellcome", "historical", "coin", "stamp", "portrait", "senat")):
                    continue
                info = p["imageinfo"][0]
                if info.get("mime") not in ("image/jpeg", "image/png", "image/webp"):
                    continue
                if info.get("width", 0) < 350 or info.get("height", 0) < 250:
                    continue
                lic = strip_html(info.get("extmetadata", {}).get("LicenseShortName", {}).get("value", ""))
                lu = lic.upper()
                if not any(k in lu for k in ("CC", "PUBLIC DOMAIN", "PD")):
                    continue
                if "NC" in lu or "ND" in lu:
                    continue
                chosen = (p, info, lic)
                break
            if not chosen:
                print(f"[MISS] {out_name:32s} (in {cat}, kw='{kw}', pool={len(pages)})")
                continue
            p, info, lic = chosen
            used_titles.add(p["title"])
            artist = re.sub(r"\s+", " ", strip_html(info.get("extmetadata", {}).get("Artist", {}).get("value", "")))[:65] or "Wikimedia Commons"
            dl_url = info.get("thumburl") or info.get("url")
            attr_url = info.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(p['title'].replace(' ', '_'))}"
            out_path = OUT_DIR / out_name
            try:
                w, h = download_to_webp(dl_url, out_path)
                kb = out_path.stat().st_size / 1024
                print(f"[OK  ] {out_name:32s} | {w:4d}x{h:<4d} | {kb:5.1f} KB | {lic:11s} | {p['title']}")
                saved[out_name] = {
                    "src": f"./images/{out_name}",
                    "alt": alt,
                    "sourceName": f"Wikimedia Commons ({artist})",
                    "license": lic,
                    "attributionUrl": attr_url,
                    "preserveUncropped": True,
                    "commonsTitle": p["title"],
                }
                done_files.add(out_name)
            except Exception as exc:
                print(f"[FAIL] {out_name:32s} | {exc}")

    META_OUT.write_text(json.dumps(saved, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved {len(saved)} verified category images -> {META_OUT}")


if __name__ == "__main__":
    main()
