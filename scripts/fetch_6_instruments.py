#!/usr/bin/env python3
"""
Targeted fetcher for the 6 missing instruments:
  - Babcock forceps
  - Backhaus towel clip
  - Kelly / Mosquito hemostat (artery forceps)
  - Endotracheal tube (ETT)
  - Tracheostomy tube
  - Surgical hernia mesh
Searches Wikimedia Commons carefully and downloads up to 2 candidates each
into scripts/candidates/ for visual verification before wiring into public/images/.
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
CAND_DIR = ROOT / "scripts" / "candidates"
CAND_DIR.mkdir(parents=True, exist_ok=True)
UA = "JR1SurgeryQuestBot/1.0 (educational surgery app; local verification)"

TARGETS = {
    "babcock": ["Babcock forceps", "Babcock tissue", "Pinza Babcock", "Babcock clamp"],
    "backhaus": ["Backhaus", "towel clamp", "towel clip", "Pinza Backhaus", "Tuchklemme"],
    "hemostat": ["Mosquito forceps", "Kelly clamp", "Artery forceps", "Hemostatic forceps", "Arterienklemme", "Halsted mosquito"],
    "ett": ["Endotracheal tube", "Tracheal tube", "Tubus intubation", "Endotrachealtubus"],
    "trach": ["Tracheostomy tube", "Trachealkanüle", "Shiley tracheostomy", "Tracheostomy cannula"],
    "mesh": ["Hernia mesh", "Surgical mesh", "Polypropylene mesh", "Netz Hernie"],
}

BAD_WORDS = (
    "wisconsin", "sign", "senator", "congress", "portrait", "museum", "patent",
    "18", "190", "191", "192", "193", "wellcome", "stamp", "coin", "logo",
    "building", "street", "river", "statue", "house", "grave", "painting",
    "drawing", "coat of arms", "flag", "map", "chart", "flower", "plant",
)


def api_get(params: dict) -> dict:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def strip_html(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "").strip()


def find_candidates(queries: list[str]) -> list[dict]:
    seen = set()
    found = []
    for q in queries:
        try:
            data = api_get({
                "action": "query",
                "list": "search",
                "srnamespace": 6,
                "srsearch": f"{q} filetype:bitmap",
                "srlimit": 10,
                "format": "json",
            })
        except Exception:
            continue
        titles = [h["title"] for h in data.get("query", {}).get("search", []) if h["title"] not in seen]
        titles = [t for t in titles if not any(b in t.lower() for b in BAD_WORDS)]
        if not titles:
            continue
        try:
            info_data = api_get({
                "action": "query",
                "titles": "|".join(titles[:8]),
                "prop": "imageinfo",
                "iiprop": "url|extmetadata|mime|size",
                "iiurlwidth": 1000,
                "format": "json",
            })
        except Exception:
            continue
        for p in info_data.get("query", {}).get("pages", {}).values():
            if "imageinfo" not in p:
                continue
            title = p["title"]
            if title in seen:
                continue
            seen.add(title)
            info = p["imageinfo"][0]
            if info.get("mime") not in ("image/jpeg", "image/png", "image/webp"):
                continue
            if info.get("width", 0) < 350 or info.get("height", 0) < 220:
                continue
            lic = strip_html(info.get("extmetadata", {}).get("LicenseShortName", {}).get("value", ""))
            lu = lic.upper()
            if not any(k in lu for k in ("CC", "PUBLIC DOMAIN", "PD")):
                continue
            if "NC" in lu or "ND" in lu:
                continue
            found.append({"title": title, "info": info, "license": lic, "query": q})
            if len(found) >= 3:
                return found
    return found


def main() -> None:
    manifest = {}
    for key, queries in TARGETS.items():
        cands = find_candidates(queries)
        print(f"\n=== {key} ({len(cands)} candidates) ===")
        manifest[key] = []
        for idx, c in enumerate(cands[:2]):
            info = c["info"]
            dl_url = info.get("thumburl") or info.get("url")
            artist = re.sub(r"\s+", " ", strip_html(info.get("extmetadata", {}).get("Artist", {}).get("value", "")))[:65] or "Wikimedia Commons"
            attr_url = info.get("descriptionurl") or ""
            out = CAND_DIR / f"{key}_{idx}.webp"
            try:
                req = urllib.request.Request(dl_url, headers={"User-Agent": UA})
                raw = urllib.request.urlopen(req, timeout=25).read()
                with Image.open(BytesIO(raw)) as img:
                    img = ImageOps.exif_transpose(img)
                    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
                        img = img.convert("RGBA")
                    elif img.mode != "RGB":
                        img = img.convert("RGB")
                    img.thumbnail((1000, 1000), Image.Resampling.LANCZOS)
                    img.save(out, format="WEBP", quality=82, method=6)
                print(f"  [{idx}] {out.name} | {c['license']} | {c['title']}")
                manifest[key].append({
                    "file": str(out),
                    "title": c["title"],
                    "license": c["license"],
                    "sourceName": f"Wikimedia Commons ({artist})",
                    "attributionUrl": attr_url,
                })
            except Exception as e:
                print(f"  [FAIL] {c['title']}: {e}")
    (CAND_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
