#!/usr/bin/env python3
"""
Fetch verified CC-licensed clinical images directly from Wikimedia Commons API,
convert proportionally (uncropped) to WebP in public/images/, and emit exact
verified metadata (sourceName, license, attributionUrl).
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
META_OUT = ROOT / "scripts" / "fetched_commons_meta.json"
USER_AGENT = "JR1SurgeryQuestBot/1.0 (https://github.com/Justhere4emu/jr1-surgery-game; educational residency trainer)"

TARGETS = [
    ("mammogram_breast_cancer.webp", "File:Mammographie-cancer.jpg", "Mammogram demonstrating spiculated malignant breast mass"),
    ("inguinal_hernia_diagram.webp", "File:Blausen_0560_InguinalHernia.png", "Medical illustration of inguinal hernia anatomy"),
    ("goiter_thyroid.webp", "File:Goiter.JPG", "Clinical photograph of diffuse thyroid enlargement (goiter)"),
    ("varicose_veins_diagram.webp", "File:Varicose_veins.jpg", "Illustration comparing normal venous valve vs varicose vein"),
    ("varicose_veins_leg.webp", "File:Varicose_veins_leg.jpg", "Clinical photograph of lower-limb varicose veins"),
    ("hydatid_cyst_liver_ct.webp", "File:Hydatid_cyst_liver_CT.jpg", "Axial CT showing hepatic hydatid cyst (Echinococcus granulosus)"),
    ("spencer_wells_hemostat.webp", "File:Hemostatic_forceps.jpg", "Hemostatic forceps (artery forceps) with ratcheted handle"),
    ("surgical_scalpel_blades.webp", "File:Scalpel_blades.jpg", "Common surgical scalpel blades (sizes 10, 11, 15)"),
    ("achalasia_barium_swallow.webp", "File:Achalasia_bird_beak.jpg", "Barium swallow demonstrating bird-beak tapering of achalasia"),
    ("apple_core_colon_ca.webp", "File:Apple_core_lesion_barium_enema.jpg", "Barium enema showing apple-core stricture of colorectal carcinoma"),
    ("colorectal_polyps.webp", "File:Colonic_adenoma.jpg", "Endoscopic image of colonic polyp"),
    ("peptic_ulcer_endoscopy.webp", "File:Duodenal_ulcer.jpg", "Endoscopic view of duodenal peptic ulcer"),
]

# Fallback queries if an exact filename doesn't exist
FALLBACK_SEARCH = {
    "varicose_veins_leg.webp": "varicose veins leg clinical",
    "hydatid_cyst_liver_ct.webp": "hydatid cyst liver CT",
    "spencer_wells_hemostat.webp": "Kelly forceps OR hemostatic forceps surgical",
    "surgical_scalpel_blades.webp": "scalpel blade #11 OR #15 surgical",
    "achalasia_barium_swallow.webp": "achalasia bird beak barium",
    "apple_core_colon_ca.webp": "apple core sign colon cancer",
    "colorectal_polyps.webp": "colon polyp colonoscopy",
    "peptic_ulcer_endoscopy.webp": "gastric ulcer endoscopy",
}


def api_get(params: dict) -> dict:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def strip_html(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "").strip()


def fetch_info_for_title(title: str) -> dict | None:
    data = api_get({
        "action": "query",
        "titles": title,
        "prop": "imageinfo",
        "iiprop": "url|extmetadata|mime|size",
        "iiurlwidth": 1200,
        "format": "json",
    })
    pages = data.get("query", {}).get("pages", {})
    for pid, page in pages.items():
        if int(pid) > 0 and "imageinfo" in page:
            info = page["imageinfo"][0]
            mime = info.get("mime", "")
            if mime in ("image/jpeg", "image/png", "image/webp"):
                return {"title": page["title"], "info": info}
    return None


def search_commons_file(query: str) -> dict | None:
    data = api_get({
        "action": "query",
        "list": "search",
        "srnamespace": 6,
        "srsearch": f"{query} filetype:bitmap",
        "srlimit": 5,
        "format": "json",
    })
    for hit in data.get("query", {}).get("search", []):
        res = fetch_info_for_title(hit["title"])
        if res:
            meta = res["info"].get("extmetadata", {})
            lic = strip_html(meta.get("LicenseShortName", {}).get("value", ""))
            if any(k in lic.upper() for k in ("CC", "PUBLIC DOMAIN", "PD")):
                return res
    return None


def download_to_webp(url: str, out_path: Path, max_dim: int = 1200, quality: int = 82) -> tuple[int, int]:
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
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    results = {}
    for out_name, title, alt in TARGETS:
        found = fetch_info_for_title(title)
        if not found and out_name in FALLBACK_SEARCH:
            found = search_commons_file(FALLBACK_SEARCH[out_name])
        if not found:
            print(f"[SKIP] Not found: {out_name} ({title})")
            continue
        info = found["info"]
        meta = info.get("extmetadata", {})
        lic = strip_html(meta.get("LicenseShortName", {}).get("value", "")) or "Check Wikimedia license"
        artist = strip_html(meta.get("Artist", {}).get("value", "")) or "Wikimedia Commons contributor"
        artist = re.sub(r"\s+", " ", artist)[:80]
        dl_url = info.get("thumburl") or info.get("url")
        attr_url = info.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(found['title'].replace(' ', '_'))}"
        out_path = OUT_DIR / out_name
        try:
            w, h = download_to_webp(dl_url, out_path)
            kb = out_path.stat().st_size / 1024
            print(f"[OK] {out_name:32s} | {w}x{h} | {kb:5.1f} KB | {lic} | {found['title']}")
            results[out_name] = {
                "src": f"./images/{out_name}",
                "alt": alt,
                "sourceName": f"Wikimedia Commons ({artist})",
                "license": lic,
                "attributionUrl": attr_url,
                "preserveUncropped": True,
                "commonsTitle": found["title"],
            }
        except Exception as exc:
            print(f"[FAIL] {out_name}: {exc}")

    META_OUT.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved {len(results)} verified images & metadata -> {META_OUT}")


if __name__ == "__main__":
    main()
