#!/usr/bin/env python3
"""
Pull physician-curated, real, CC-licensed lead medical images straight from
English Wikipedia articles via the official REST/Action API (zero noise, zero 429!).
Creates labeled contact sheets for visual QA before wiring into public/images/.
"""
from __future__ import annotations

import json
import re
import time
import urllib.parse
import urllib.request
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

ROOT = Path(r"C:\JR1Temp\jr1-surgery-game")
CAND_DIR = ROOT / "scripts" / "wiki_wave_a"
CAND_DIR.mkdir(parents=True, exist_ok=True)
UA = "JR1SurgeryQuestBot/1.0 (https://github.com/Justhere4emu/jr1-surgery-game; educational)"

# (slug, Wikipedia article title, category_label, alt_text)
ARTICLES = [
    ("wiki_pleural_effusion", "Pleural effusion", "Radiology", "Chest X-ray demonstrating pleural effusion"),
    ("wiki_pulm_edema", "Pulmonary edema", "Radiology", "Chest radiograph showing acute pulmonary edema"),
    ("wiki_hemothorax", "Hemothorax", "Radiology", "Chest imaging showing hemothorax"),
    ("wiki_subcut_emphysema", "Subcutaneous emphysema", "Radiology", "Chest radiograph demonstrating subcutaneous emphysema"),
    ("wiki_flail_chest", "Flail chest", "Radiology", "Chest radiograph showing rib fractures / flail chest"),
    ("wiki_rigler_sign", "Rigler's sign", "Radiology", "Abdominal radiograph showing Rigler's double-wall sign"),
    ("wiki_achalasia", "Achalasia", "Radiology", "Barium swallow demonstrating bird-beak narrowing in achalasia"),
    ("wiki_colles_fx", "Colles' fracture", "Radiology", "Wrist radiograph demonstrating distal radius (Colles) fracture"),
    ("wiki_hip_fx", "Hip fracture", "Radiology", "Hip radiograph demonstrating proximal femoral fracture"),
    ("wiki_pelvic_fx", "Pelvic fracture", "Radiology", "AP pelvis radiograph showing pelvic fracture"),
    ("wiki_aaa_ct", "Abdominal aortic aneurysm", "CT", "CT scan showing abdominal aortic aneurysm (AAA)"),
    ("wiki_sah_ct", "Subarachnoid hemorrhage", "CT", "Non-contrast CT head demonstrating subarachnoid hemorrhage"),
    ("wiki_liver_abscess", "Pyogenic liver abscess", "CT", "CT scan demonstrating pyogenic liver abscess"),
    ("wiki_splenic_injury", "Blunt splenic trauma", "CT", "CT scan demonstrating traumatic splenic injury"),
    ("wiki_diverticulitis", "Diverticulitis", "CT", "Axial CT demonstrating acute colonic diverticulitis"),
    ("wiki_pneumatosis", "Pneumatosis intestinalis", "CT", "CT scan demonstrating pneumatosis intestinalis"),
    ("wiki_hydronephrosis", "Hydronephrosis", "CT", "Imaging demonstrating hydronephrosis"),
    ("wiki_gallstone", "Gallstone", "USG", "Gallstone / cholelithiasis medical image"),
    ("wiki_ascites", "Ascites", "USG", "Abdominal imaging demonstrating ascites"),
    ("wiki_dvt", "Deep vein thrombosis", "Clinical Photo", "Deep vein thrombosis clinical/imaging reference"),
    ("wiki_afib_ecg", "Atrial fibrillation", "ECG", "12-lead ECG demonstrating atrial fibrillation"),
    ("wiki_stemi_ecg", "Myocardial infarction", "ECG", "12-lead ECG demonstrating acute ST-elevation myocardial infarction"),
    ("wiki_vtach_ecg", "Ventricular tachycardia", "ECG", "ECG demonstrating ventricular tachycardia"),
    ("wiki_vfib_ecg", "Ventricular fibrillation", "ECG", "ECG strip demonstrating ventricular fibrillation"),
    ("wiki_lbbb_ecg", "Left bundle branch block", "ECG", "12-lead ECG showing left bundle branch block (LBBB)"),
    ("wiki_rbbb_ecg", "Right bundle branch block", "ECG", "12-lead ECG showing right bundle branch block (RBBB)"),
    ("wiki_avblock_ecg", "Third-degree atrioventricular block", "ECG", "ECG demonstrating complete (3rd-degree) AV block"),
    ("wiki_long_qt", "Long QT syndrome", "ECG", "ECG showing prolonged QT interval"),
    ("wiki_pe_ecg", "Pulmonary embolism", "ECG", "Pulmonary embolism imaging/reference"),
    ("wiki_bcc", "Basal-cell carcinoma", "Derm", "Basal cell carcinoma clinical photo"),
    ("wiki_scc", "Squamous-cell carcinoma", "Derm", "Squamous cell carcinoma clinical photo"),
    ("wiki_melanoma_clin", "Melanoma", "Derm", "Cutaneous malignant melanoma clinical photo"),
    ("wiki_varicose_clin", "Varicose veins", "Clinical Photo", "Clinical photograph of lower-limb varicose veins"),
    ("wiki_hemorrhoids", "Hemorrhoid", "Clinical Photo", "Hemorrhoid clinical/anatomical reference"),
    ("wiki_fournier", "Fournier gangrene", "Clinical Photo", "Surgical emergency clinical reference"),
    ("wiki_hypertrophic_scar", "Hypertrophic scar", "Derm", "Hypertrophic scar clinical photo"),
]


def api(base: str, params: dict) -> dict:
    url = base + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def strip_h(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "").strip()


def make_sheets(items: list[dict], per_sheet: int = 12) -> list[str]:
    names = []
    cols, rows, tw, th = 3, 4, 420, 320
    for si in range(0, len(items), per_sheet):
        chunk = items[si:si + per_sheet]
        sheet = Image.new("RGB", (cols * tw, rows * th), (15, 22, 32))
        draw = ImageDraw.Draw(sheet)
        for i, it in enumerate(chunk):
            c, r = i % cols, i // cols
            x0, y0 = c * tw, r * th
            try:
                with Image.open(it["local_path"]) as im:
                    im = im.convert("RGB")
                    im.thumbnail((tw - 14, th - 48), Image.Resampling.LANCZOS)
                    sheet.paste(im, (x0 + (tw - im.width) // 2, y0 + 6 + (th - 48 - im.height) // 2))
            except Exception:
                pass
            draw.rectangle([x0 + 2, y0 + th - 36, x0 + tw - 2, y0 + th - 2], fill=(8, 13, 20))
            draw.text((x0 + 8, y0 + th - 32), f"{it['slug']} [{it['category']}]", fill=(56, 189, 248))
            draw.text((x0 + 8, y0 + th - 17), it["commonsTitle"][:52], fill=(226, 232, 240))
        out = CAND_DIR / f"wiki_sheet_{si // per_sheet + 1}.jpg"
        sheet.save(out, quality=85)
        names.append(out.name)
    return names


def main() -> None:
    # Step 1: batch query Wikipedia pageimages (2 API calls total for all 36 articles!)
    titles_map: dict[str, dict] = {}
    batch_size = 18
    for i in range(0, len(ARTICLES), batch_size):
        chunk = ARTICLES[i:i + batch_size]
        wp_titles = "|".join(a[1] for a in chunk)
        d = api("https://en.wikipedia.org/w/api.php", {
            "action": "query",
            "titles": wp_titles,
            "redirects": 1,
            "prop": "pageimages",
            "piprop": "name|thumbnail",
            "pithumbsize": 1000,
            "format": "json",
        })
        redirects = {r["from"]: r["to"] for r in d.get("query", {}).get("redirects", [])}
        pages_by_title = {p["title"]: p for p in d.get("query", {}).get("pages", {}).values()}
        for slug, orig_t, cat, alt in chunk:
            final_t = redirects.get(orig_t, orig_t)
            p = pages_by_title.get(final_t)
            if p and p.get("pageimage") and p.get("thumbnail"):
                titles_map[slug] = {
                    "pageimage": f"File:{p['pageimage']}",
                    "thumb": p["thumbnail"]["source"],
                    "wpTitle": final_t,
                    "category": cat,
                    "alt": alt,
                }
        time.sleep(0.5)

    print(f"Found {len(titles_map)}/{len(ARTICLES)} Wikipedia lead images!")

    # Step 2: batch fetch license & artist metadata from Wikimedia Commons (2 API calls!)
    file_titles = list({v["pageimage"] for v in titles_map.values()})
    meta_by_file: dict[str, dict] = {}
    for i in range(0, len(file_titles), 20):
        d = api("https://commons.wikimedia.org/w/api.php", {
            "action": "query",
            "titles": "|".join(file_titles[i:i + 20]),
            "prop": "imageinfo",
            "iiprop": "url|extmetadata|mime|size",
            "format": "json",
        })
        for p in d.get("query", {}).get("pages", {}).values():
            if "imageinfo" in p:
                meta_by_file[p["title"].replace("_", " ")] = p["imageinfo"][0]
        time.sleep(0.5)

    # Step 3: Download clean CC/PD images -> uncropped WebP
    saved = []
    for slug, info_wp in titles_map.items():
        ft = info_wp["pageimage"].replace("_", " ")
        ci = meta_by_file.get(ft)
        if not ci:
            continue
        mime = ci.get("mime", "")
        if mime not in ("image/jpeg", "image/png", "image/webp"):
            print(f"[SKIP-MIME] {slug} ({mime})")
            continue
        meta = ci.get("extmetadata", {})
        lic = strip_h(meta.get("LicenseShortName", {}).get("value", ""))
        lu = lic.upper()
        if not any(k in lu for k in ("CC", "PUBLIC DOMAIN", "PD")) or "NC" in lu or "ND" in lu:
            print(f"[SKIP-LIC ] {slug} ({lic})")
            continue
        art = re.sub(r"\s+", " ", strip_h(meta.get("Artist", {}).get("value", "")))[:65] or "Wikimedia Commons"
        attr_url = ci.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(ft.replace(' ', '_'))}"
        dl_url = info_wp["thumb"]
        out = CAND_DIR / f"{slug}.webp"
        try:
            raw = urllib.request.urlopen(urllib.request.Request(dl_url, headers={"User-Agent": UA}), timeout=25).read()
            with Image.open(BytesIO(raw)) as im:
                im = ImageOps.exif_transpose(im)
                if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
                    im = im.convert("RGBA")
                elif im.mode != "RGB":
                    im = im.convert("RGB")
                im.thumbnail((1100, 1100), Image.Resampling.LANCZOS)
                im.save(out, format="WEBP", quality=82, method=6)
                w, h = im.size
            print(f"[OK  ] {slug:22s} | {w:4d}x{h:<4d} | {out.stat().st_size/1024:5.1f} KB | {lic:10s} | {ft[:50]}")
            saved.append({
                "slug": slug,
                "category": info_wp["category"],
                "alt": info_wp["alt"],
                "local_path": str(out),
                "src": f"./images/{slug}.webp",
                "sourceName": f"Wikimedia Commons ({art})",
                "license": lic,
                "attributionUrl": attr_url,
                "preserveUncropped": True,
                "commonsTitle": ft,
            })
        except Exception as e:
            print(f"[FAIL] {slug}: {e}")
        time.sleep(0.25)

    (CAND_DIR / "manifest.json").write_text(json.dumps(saved, indent=2, ensure_ascii=False), encoding="utf-8")
    sheets = make_sheets(saved)
    print(f"\nTOTAL VERIFIED WIKI IMAGES: {len(saved)} | Sheets: {sheets}")


if __name__ == "__main__":
    main()
