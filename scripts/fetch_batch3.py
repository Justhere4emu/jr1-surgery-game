#!/usr/bin/env python3
"""Focused round-3 Wikimedia Commons fetcher using concise 1-2 word queries."""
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
META_OUT = ROOT / "scripts" / "fetched_batch3_meta.json"
USER_AGENT = "JR1SurgeryQuestBot/1.0 (https://github.com/Justhere4emu/jr1-surgery-game; educational residency trainer)"

ITEMS = [
    ("inst_scalpel.webp", "surgical scalpel", "Surgical scalpel (Bard-Parker handle & blade)", ["scalpel"]),
    ("inst_kelly_forceps.webp", "hemostat", "Hemostatic / Artery forceps (Kelly / Mosquito)", ["hemostat", "kelly", "artery", "mosquito", "pean"]),
    ("inst_babcock_forceps.webp", "Babcock", "Babcock atraumatic tissue forceps", ["babcock"]),
    ("inst_towel_clip.webp", "Backhaus", "Backhaus towel clip", ["backhaus", "towel"]),
    ("inst_adson_forceps.webp", "Adson forceps", "Adson dissecting forceps", ["adson"]),
    ("inst_metzenbaum_scissors.webp", "Metzenbaum", "Metzenbaum dissecting scissors", ["metzenbaum"]),
    ("inst_langenbeck_retractor.webp", "Langenbeck retractor", "Langenbeck right-angle retractor", ["langenbeck", "retractor"]),
    ("inst_laryngoscope.webp", "laryngoscope", "Macintosh curved laryngoscope", ["laryngoscope", "macintosh"]),
    ("inst_endotracheal_tube.webp", "endotracheal tube", "Cuffed endotracheal tube (ETT)", ["endotracheal", "tracheal"]),
    ("inst_tracheostomy_tube.webp", "tracheostomy tube", "Tracheostomy tube", ["tracheostom"]),
    ("inst_ng_tube.webp", "nasogastric tube", "Nasogastric (Ryle's / NG) tube", ["nasogastric", "levin", "ryle"]),
    ("inst_lap_trocar.webp", "trocar", "Surgical laparoscopic trocar & cannula", ["trocar"]),
    ("inst_hernia_mesh.webp", "surgical mesh", "Polypropylene surgical hernia mesh", ["mesh"]),
    ("clin_abscess_skin.webp", "skin abscess", "Cutaneous skin abscess", ["abscess"]),
    ("clin_dry_gangrene.webp", "gangrene", "Dry ischemic gangrene of extremity", ["gangrene"]),
    ("clin_melanoma.webp", "melanoma", "Cutaneous malignant melanoma", ["melanoma"]),
    ("clin_basal_cell_ca.webp", "basal cell carcinoma", "Basal cell carcinoma (BCC)", ["basal", "carcinoma"]),
    ("clin_hydatid_liver_ct.webp", "hydatid liver", "Hepatic hydatid cyst imaging", ["hydatid", "echinococ"]),
    ("clin_malaria_smear.webp", "falciparum smear", "Plasmodium falciparum peripheral blood smear", ["falciparum", "malaria", "plasmodium"]),
    ("clin_blood_bag.webp", "blood bag transfusion", "Packed red blood cell transfusion bag", ["blood", "transfusion", "pack"]),
    ("clin_pleural_effusion_cxr.webp", "pleural effusion", "Chest X-ray demonstrating pleural effusion", ["effusion"]),
    ("clin_umbilical_hernia.webp", "umbilical hernia", "Umbilical hernia clinical photo", ["umbilical", "hernia"]),
    ("clin_calot_triangle.webp", "biliary tract", "Extrahepatic biliary tree & gallbladder anatomy", ["biliary", "gallbladder", "calot", "duct"]),
    ("clin_skin_graft.webp", "skin graft", "Split-thickness skin graft", ["graft"]),
    ("clin_dvt_leg.webp", "deep vein thrombosis", "Unilateral leg swelling in DVT", ["thrombosis", "dvt"]),
    ("clin_hand_wash.webp", "handwashing diagram", "Hand hygiene steps diagram", ["hand"]),
]


def api_get(params: dict) -> dict:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def strip_html(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "").strip()


def find_best_image(query: str, required_any: list[str]) -> dict | None:
    data = api_get({
        "action": "query",
        "list": "search",
        "srnamespace": 6,
        "srsearch": f"{query} filetype:bitmap",
        "srlimit": 12,
        "format": "json",
    })
    hits = data.get("query", {}).get("search", [])
    titles = [
        h["title"] for h in hits
        if any(k in h["title"].lower() for k in required_any)
        and not any(bad in h["title"].lower() for bad in ("logo", "icon", "museum", "historic", "18", "190", "191", "192", "patent", "stamp", "statue", "coat_of_arms"))
    ]
    if not titles:
        return None
    info_data = api_get({
        "action": "query",
        "titles": "|".join(titles[:8]),
        "prop": "imageinfo",
        "iiprop": "url|extmetadata|mime|size",
        "iiurlwidth": 1100,
        "format": "json",
    })
    pages = info_data.get("query", {}).get("pages", {})
    by_title = {p["title"]: p for p in pages.values() if "imageinfo" in p}
    for t in titles:
        p = by_title.get(t)
        if not p:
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
        return {"title": p["title"], "info": info, "license": lic}
    return None


def download_to_webp(url: str, out_path: Path, max_dim: int = 1100, quality: int = 80) -> tuple[int, int]:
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
    saved = {}
    used = set()
    for out_name, query, alt, req_any in ITEMS:
        found = find_best_image(query, req_any)
        if not found or found["title"] in used:
            print(f"[SKIP] {out_name:32s}")
            continue
        used.add(found["title"])
        info = found["info"]
        artist = re.sub(r"\s+", " ", strip_html(info.get("extmetadata", {}).get("Artist", {}).get("value", "")))[:65] or "Wikimedia Commons"
        dl_url = info.get("thumburl") or info.get("url")
        attr_url = info.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(found['title'].replace(' ', '_'))}"
        out_path = OUT_DIR / out_name
        try:
            w, h = download_to_webp(dl_url, out_path)
            kb = out_path.stat().st_size / 1024
            print(f"[OK  ] {out_name:32s} | {w:4d}x{h:<4d} | {kb:5.1f} KB | {found['license']:11s} | {found['title']}")
            saved[out_name] = {
                "src": f"./images/{out_name}",
                "alt": alt,
                "sourceName": f"Wikimedia Commons ({artist})",
                "license": found["license"],
                "attributionUrl": attr_url,
                "preserveUncropped": True,
                "commonsTitle": found["title"],
            }
        except Exception as exc:
            print(f"[FAIL] {out_name:32s} | {exc}")

    META_OUT.write_text(json.dumps(saved, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nSaved {len(saved)}/{len(ITEMS)} verified images -> {META_OUT}")


if __name__ == "__main__":
    main()
