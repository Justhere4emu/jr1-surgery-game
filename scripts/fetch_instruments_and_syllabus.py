#!/usr/bin/env python3
"""
Batch-fetch verified CC0 / PD / CC BY / CC BY-SA real medical & surgical instrument
images from Wikimedia Commons API, convert uncropped to WebP in public/images/,
and save exact verified attribution metadata for manual inspection.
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
META_OUT = ROOT / "scripts" / "fetched_batch2_meta.json"
USER_AGENT = "JR1SurgeryQuestBot/1.0 (https://github.com/Justhere4emu/jr1-surgery-game; educational residency trainer)"

# (output_filename, search_query, alt_text, required_keywords_in_title_any)
ITEMS = [
    # --- SURGICAL INSTRUMENTS ---
    ("inst_scalpel.webp", "scalpel surgical stainless steel", "Surgical scalpel handle and blade", ["scalpel", "bistouri", "blade"]),
    ("inst_kelly_forceps.webp", "Kelly forceps hemostat curved", "Kelly / Mosquito curved artery hemostatic forceps", ["kelly", "hemostat", "mosquito", "artery", "clamp"]),
    ("inst_allis_forceps.webp", "Allis forceps surgical", "Allis tissue-holding forceps", ["allis"]),
    ("inst_babcock_forceps.webp", "Babcock forceps surgical", "Babcock atraumatic tissue forceps", ["babcock"]),
    ("inst_kocher_forceps.webp", "Kocher forceps surgical", "Kocher heavy toothed hemostatic forceps", ["kocher"]),
    ("inst_sponge_forceps.webp", "Foerster sponge forceps Rampley", "Sponge-holding (Foerster / Rampley) forceps", ["sponge", "foerster", "rampley"]),
    ("inst_towel_clip.webp", "Backhaus towel clamp clip", "Backhaus towel clip", ["backhaus", "towel"]),
    ("inst_adson_forceps.webp", "Adson forceps toothed surgical", "Adson dissecting tissue forceps", ["adson"]),
    ("inst_metzenbaum_scissors.webp", "Metzenbaum scissors surgical", "Metzenbaum delicate dissecting scissors", ["metzenbaum"]),
    ("inst_langenbeck_retractor.webp", "Langenbeck retractor OR Richardson retractor", "Langenbeck / Richardson handheld right-angle retractor", ["langenbeck", "richardson", "retractor"]),
    ("inst_deaver_retractor.webp", "Deaver retractor OR Balfour retractor", "Deep abdominal surgical retractor", ["deaver", "balfour", "retractor"]),
    ("inst_laryngoscope.webp", "Macintosh laryngoscope blade", "Macintosh curved laryngoscope for intubation", ["laryngoscope", "macintosh"]),
    ("inst_endotracheal_tube.webp", "endotracheal tube cuffed", "Cuffed endotracheal tube (ETT)", ["endotracheal", "tracheal_tube", "ett"]),
    ("inst_tracheostomy_tube.webp", "tracheostomy tube cuffed", "Cuffed tracheostomy tube", ["tracheostomy"]),
    ("inst_ng_tube.webp", "nasogastric tube Ryles", "Nasogastric (NG / Ryle's) tube", ["nasogastric", "ng_tube", "levin", "ryle"]),
    ("inst_lap_trocar.webp", "laparoscopic trocar cannula", "Laparoscopic surgical trocar and cannula", ["trocar", "laparoscop"]),
    ("inst_hernia_mesh.webp", "polypropylene surgical mesh hernia", "Polypropylene surgical hernia mesh", ["mesh", "hernia"]),
    # --- MISSING SYLLABUS / MODULES ---
    ("clin_abscess_skin.webp", "cutaneous abscess skin", "Cutaneous skin abscess requiring incision and drainage", ["abscess", "furuncle"]),
    ("clin_surgical_knot.webp", "surgeon's knot diagram OR square knot", "Surgical reef / surgeon's knot tying diagram", ["surgeon", "square_knot", "reef_knot", "knot"]),
    ("clin_open_fracture.webp", "open fracture tibia xray OR compound fracture", "Open fracture radiograph / clinical image", ["fracture", "tibia", "compound"]),
    ("clin_dry_gangrene.webp", "dry gangrene toe foot", "Dry ischemic gangrene of toes", ["gangrene"]),
    ("clin_melanoma.webp", "malignant melanoma skin ABCDE", "Cutaneous malignant melanoma showing asymmetry and irregular borders", ["melanoma"]),
    ("clin_basal_cell_ca.webp", "basal cell carcinoma pearly rolled edge", "Basal cell carcinoma (BCC) clinical photo", ["basal_cell", "bcc"]),
    ("clin_colon_polyp.webp", "colon polyp colonoscopy adenoma", "Endoscopic view of colonic polyp", ["polyp", "adenoma", "colon"]),
    ("clin_hydatid_liver_ct.webp", "hydatid cyst liver CT echinococcus", "CT scan of hepatic hydatid cyst", ["hydatid", "echinococc"]),
    ("clin_malaria_smear.webp", "Plasmodium falciparum ring form blood smear", "Peripheral blood smear showing Plasmodium falciparum rings", ["falciparum", "malaria", "plasmodium"]),
    ("clin_sickle_cell_smear.webp", "sickle cell anemia blood smear", "Peripheral blood smear showing sickled erythrocytes", ["sickle"]),
    ("clin_blood_bag.webp", "blood transfusion bag red blood cells", "Packed red blood cell transfusion bag", ["blood", "transfusion", "rbc", "pack"]),
    ("clin_hand_hygiene.webp", "WHO 5 moments hand hygiene", "WHO 5 Moments for Hand Hygiene diagram", ["hand", "hygiene", "who", "moments"]),
    ("clin_calot_triangle.webp", "Calot triangle gallbladder anatomy", "Hepatocystic (Calot's) triangle anatomy diagram", ["calot", "biliary", "gallbladder", "cystic"]),
    ("clin_pleural_effusion_cxr.webp", "pleural effusion chest xray", "Chest X-ray showing pleural effusion with blunted costophrenic angle", ["effusion", "pleural"]),
    ("clin_biohazard_sharps.webp", "sharps container biohazard medical waste", "Biohazard sharps waste container", ["sharps", "biohazard", "waste"]),
    ("clin_wound_dehiscence.webp", "surgical site infection OR wound dehiscence", "Post-operative surgical wound complication", ["wound", "dehiscence", "surgical_site", "ssi"]),
    ("clin_chest_retractor_bone.webp", "surgical bone saw OR osteotome OR rongeur", "Orthopedic surgical instrument", ["rongeur", "osteotome", "bone", "orthop"]),
    ("clin_umbilical_hernia.webp", "umbilical hernia adult clinical", "Clinical photograph of umbilical hernia", ["umbilical", "hernia"]),
    ("clin_renal_stone_ct.webp", "kidney stone CT hydronephrosis", "CT scan demonstrating renal calculus / hydronephrosis", ["stone", "calcul", "nephrolith", "hydronephros"]),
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
        "srlimit": 10,
        "format": "json",
    })
    hits = data.get("query", {}).get("search", [])
    titles = [h["title"] for h in hits if any(k in h["title"].lower() for k in required_any)]
    if not titles:
        return None
    # Batch query imageinfo
    info_data = api_get({
        "action": "query",
        "titles": "|".join(titles[:8]),
        "prop": "imageinfo",
        "iiprop": "url|extmetadata|mime|size",
        "iiurlwidth": 1100,
        "format": "json",
    })
    pages = info_data.get("query", {}).get("pages", {})
    # Keep search order preference
    by_title = {p["title"]: p for p in pages.values() if "imageinfo" in p}
    for t in titles:
        p = by_title.get(t)
        if not p:
            continue
        info = p["imageinfo"][0]
        if info.get("mime") not in ("image/jpeg", "image/png", "image/webp"):
            continue
        if info.get("width", 0) < 300 or info.get("height", 0) < 200:
            continue
        meta = info.get("extmetadata", {})
        lic = strip_html(meta.get("LicenseShortName", {}).get("value", ""))
        lic_up = lic.upper()
        if not any(k in lic_up for k in ("CC", "PUBLIC DOMAIN", "PD")):
            continue
        if "NC" in lic_up or "ND" in lic_up:
            continue  # Prefer fully free reuse licenses (CC0, PD, CC BY, CC BY-SA)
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
    used_titles = set()
    for out_name, query, alt, req_any in ITEMS:
        found = find_best_image(query, req_any)
        if not found:
            print(f"[SKIP] {out_name:32s} | query={query}")
            continue
        if found["title"] in used_titles:
            print(f"[DUP ] {out_name:32s} | dup of {found['title']}")
            continue
        used_titles.add(found["title"])
        info = found["info"]
        meta = info.get("extmetadata", {})
        artist = re.sub(r"\s+", " ", strip_html(meta.get("Artist", {}).get("value", "")))[:70] or "Wikimedia Commons contributor"
        dl_url = info.get("thumburl") or info.get("url")
        attr_url = info.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(found['title'].replace(' ', '_'))}"
        out_path = OUT_DIR / out_name
        try:
            w, h = download_to_webp(dl_url, out_path)
            kb = out_path.stat().st_size / 1024
            print(f"[OK  ] {out_name:32s} | {w:4d}x{h:<4d} | {kb:5.1f} KB | {found['license']:12s} | {found['title']}")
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
