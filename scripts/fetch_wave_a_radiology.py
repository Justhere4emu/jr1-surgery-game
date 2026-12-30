#!/usr/bin/env python3
"""
Wave A: Politely throttled fetcher for classic Radiology, CT, USG & ECG images
from Wikimedia Commons (preferring trusted CC medical authors like James Heilman MD,
Hellerhoff, Mikael Häggström, Frank Gaillard, OpenStax).
Downloads into scripts/wave_a_candidates/ AND creates labeled contact sheets
so every single image can be visually verified BEFORE entering public/images/.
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
CAND_DIR = ROOT / "scripts" / "wave_a_candidates"
CAND_DIR.mkdir(parents=True, exist_ok=True)
UA = "JR1SurgeryQuestBot/1.0 (https://github.com/Justhere4emu/jr1-surgery-game; educational surgery trainer)"

# (slug, exact_query, required_keywords_any, alt_text, target_category)
TARGETS = [
    ("rad_pleural_effusion_cxr", "pleural effusion X-ray Heilman OR CXR", ["effusion", "pleural"], "Chest X-ray demonstrating pleural effusion", "Radiology"),
    ("rad_pneumonia_cxr", "lobar pneumonia chest X-ray", ["pneumonia"], "Chest radiograph showing lobar consolidation/pneumonia", "Radiology"),
    ("rad_rigler_sign", "Rigler sign pneumoperitoneum", ["rigler", "pneumoperitoneum", "double"], "Abdominal X-ray demonstrating Rigler's double-wall sign", "Radiology"),
    ("rad_cecal_volvulus", "cecal volvulus X-ray OR CT", ["cecal", "caecal", "volvulus"], "Radiograph/CT showing cecal volvulus", "Radiology"),
    ("rad_pneumomediastinum", "pneumomediastinum chest X-ray", ["pneumomediastinum"], "Chest radiograph showing pneumomediastinum", "Radiology"),
    ("rad_pulm_edema_cxr", "pulmonary edema chest X-ray", ["edema", "oedema", "heart_failure", "congestion"], "Chest X-ray showing pulmonary edema / bat-wing infiltrates", "Radiology"),
    ("rad_subcut_emphysema", "subcutaneous emphysema X-ray", ["subcutaneous", "emphysema"], "Chest X-ray showing subcutaneous emphysema", "Radiology"),
    ("rad_rib_fracture_cxr", "rib fracture chest X-ray", ["rib", "fracture"], "Chest radiograph demonstrating rib fractures", "Radiology"),
    ("rad_hip_fracture_xr", "hip fracture neck of femur X-ray", ["femur", "hip", "fracture"], "Pelvic/hip X-ray demonstrating femoral neck fracture", "Radiology"),
    ("rad_pelvic_fracture_xr", "pelvic fracture open book X-ray", ["pelvi", "fracture"], "AP pelvis radiograph showing pelvic fracture", "Radiology"),
    ("rad_colles_fracture", "Colles fracture wrist X-ray", ["colles", "radius", "wrist"], "Wrist X-ray showing distal radius (Colles) fracture", "Radiology"),
    ("rad_femur_shaft_fx", "femur shaft fracture X-ray", ["femur", "femoral", "fracture"], "X-ray demonstrating femoral shaft fracture", "Radiology"),
    ("rad_achalasia_barium", "achalasia barium swallow bird beak", ["achalasia", "barium"], "Barium swallow demonstrating bird-beak narrowing in achalasia", "Radiology"),
    ("rad_apple_core_colon", "apple core colon cancer barium OR CT", ["apple", "colon", "carcinoma"], "Imaging showing apple-core stricture of colon carcinoma", "Radiology"),
    ("rad_gallstone_usg", "gallstone ultrasound cholelithiasis", ["gallstone", "cholelithiasis", "biliary"], "Abdominal ultrasound showing gallstone with acoustic shadowing", "USG"),
    ("rad_hydronephrosis_usg", "hydronephrosis ultrasound", ["hydronephrosis"], "Renal ultrasound showing hydronephrosis", "USG"),
    ("rad_hydronephrosis_ct", "hydronephrosis CT stone", ["hydronephrosis", "urolith", "calculus", "stone"], "CT scan demonstrating hydronephrosis / obstructing calculus", "CT"),
    ("rad_aaa_ct", "abdominal aortic aneurysm CT", ["aneurysm", "aortic", "aaa"], "Axial CT showing abdominal aortic aneurysm (AAA)", "CT"),
    ("rad_liver_abscess_ct", "liver abscess CT amoebic OR pyogenic", ["abscess", "liver", "hepatic"], "CT scan demonstrating hepatic abscess", "CT"),
    ("rad_hydatid_ct", "hydatid cyst liver CT", ["hydatid", "echinococ"], "CT scan demonstrating hepatic hydatid cyst", "CT"),
    ("rad_splenic_lac_ct", "splenic laceration rupture CT", ["spleen", "splenic", "rupture", "laceration"], "Axial CT showing traumatic splenic laceration", "CT"),
    ("rad_sah_ct", "subarachnoid hemorrhage CT", ["subarachnoid", "sah"], "Non-contrast CT head demonstrating subarachnoid hemorrhage", "CT"),
    ("rad_bowel_ischemia_ct", "pneumatosis intestinalis CT", ["pneumatosis", "ischemia", "mesenteric"], "CT demonstrating pneumatosis intestinalis", "CT"),
    ("rad_diverticulitis_ct", "diverticulitis CT sigmoid", ["diverticul"], "Axial CT demonstrating acute colonic diverticulitis", "CT"),
    ("rad_pneumoperitoneum_ct", "pneumoperitoneum CT abdomen", ["pneumoperitoneum", "free_air", "free air"], "Abdominal CT demonstrating pneumoperitoneum (free air)", "CT"),
    ("rad_hemothorax_cxr", "hemothorax chest X-ray OR CT", ["hemothorax", "haemothorax"], "Chest imaging showing hemothorax", "Radiology"),
    ("rad_ascites_usg", "ascites ultrasound", ["ascites"], "Abdominal ultrasound demonstrating free intraperitoneal fluid (ascites)", "USG"),
    ("rad_dvt_usg", "deep vein thrombosis ultrasound", ["thrombosis", "dvt", "femoral"], "Venous Doppler/compression USG showing DVT", "USG"),
    ("ecg_afib", "atrial fibrillation ECG", ["atrial", "fibrillation", "afib", "ecg"], "12-lead ECG showing atrial fibrillation (irregularly irregular)", "ECG"),
    ("ecg_stemi_anterior", "STEMI myocardial infarction ECG", ["stemi", "infarction", "elevation", "ecg"], "12-lead ECG showing acute ST-elevation myocardial infarction", "ECG"),
    ("ecg_vtach", "ventricular tachycardia ECG", ["ventricular", "tachycardia", "vt"], "ECG strip demonstrating ventricular tachycardia", "ECG"),
    ("ecg_lbbb", "LBBB left bundle branch block ECG", ["bundle", "lbbb", "ecg"], "12-lead ECG showing left bundle branch block", "ECG"),
    ("ecg_rbbb", "RBBB right bundle branch block ECG", ["bundle", "rbbb", "ecg"], "12-lead ECG showing right bundle branch block", "ECG"),
    ("ecg_svt", "SVT supraventricular tachycardia ECG", ["supraventricular", "svt", "ecg"], "ECG demonstrating supraventricular tachycardia", "ECG"),
    ("ecg_pe_s1q3t3", "pulmonary embolism S1Q3T3 ECG", ["embolism", "s1q3t3", "ecg"], "12-lead ECG showing S1Q3T3 pattern in pulmonary embolism", "ECG"),
    ("ecg_av_block_3", "complete heart block 3rd degree ECG", ["block", "heart_block", "ecg"], "ECG demonstrating complete (3rd-degree) AV block", "ECG"),
]

BAD = (
    "logo", "icon", "stamp", "coin", "map", "chart", "museum", "historic",
    "18", "190", "191", "192", "wellcome", "portrait", "drawing", "cartoon",
    "diagram", "illustration", "blausen", "smart-servier", "graph", "poster",
)
TRUSTED = ("heilman", "hellerhoff", "häggström", "haggstrom", "gaillard", "dawes", "openstax", "cdc", "radiopaedia")


def api_get(params: dict) -> dict:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def strip_html(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s or "").strip()


def score_candidate(title: str, artist: str, lic: str, w: int, h: int, req_any: list[str]) -> int:
    tl = title.lower()
    if not any(k in tl for k in req_any):
        return -100
    if any(b in tl for b in BAD):
        return -100
    lu = lic.upper()
    if not any(k in lu for k in ("CC", "PUBLIC DOMAIN", "PD")):
        return -100
    if "NC" in lu or "ND" in lu:
        return -100
    if w < 380 or h < 240:
        return -100
    sc = 10
    comb = f"{title} {artist}".lower()
    if any(t in comb for t in TRUSTED):
        sc += 25
    if "cc0" in lu or "public domain" in lu:
        sc += 8
    if w >= 700:
        sc += 5
    return sc


def make_contact_sheets(saved_items: list[dict], per_sheet: int = 12) -> list[Path]:
    sheets = []
    cols, rows = 3, 4
    tw, th = 420, 320
    for s_idx in range(0, len(saved_items), per_sheet):
        chunk = saved_items[s_idx:s_idx + per_sheet]
        sheet = Image.new("RGB", (cols * tw, rows * th), (15, 22, 32))
        draw = ImageDraw.Draw(sheet)
        for i, item in enumerate(chunk):
            col, row = i % cols, i // cols
            x0, y0 = col * tw, row * th
            try:
                with Image.open(item["local_path"]) as im:
                    im = im.convert("RGB")
                    im.thumbnail((tw - 16, th - 48), Image.Resampling.LANCZOS)
                    px = x0 + (tw - im.width) // 2
                    py = y0 + 8 + (th - 48 - im.height) // 2
                    sheet.paste(im, (px, py))
            except Exception:
                pass
            draw.rectangle([x0 + 2, y0 + th - 36, x0 + tw - 2, y0 + th - 2], fill=(8, 13, 20))
            draw.text((x0 + 8, y0 + th - 32), f"{item['slug']} [{item['category']}]", fill=(56, 189, 248))
            draw.text((x0 + 8, y0 + th - 17), item["commonsTitle"][:52], fill=(226, 232, 240))
        out_p = CAND_DIR / f"contact_sheet_{s_idx // per_sheet + 1}.jpg"
        sheet.save(out_p, quality=86)
        sheets.append(out_p)
    return sheets


def main() -> None:
    saved = []
    used_titles = set()
    for slug, query, req_any, alt, cat in TARGETS:
        time.sleep(1.5)
        try:
            d = api_get({
                "action": "query",
                "list": "search",
                "srnamespace": 6,
                "srsearch": f"{query} filetype:bitmap",
                "srlimit": 12,
                "format": "json",
            })
        except Exception as e:
            print(f"[ERR ] {slug:26s} | {e}")
            continue
        titles = [h["title"] for h in d.get("query", {}).get("search", []) if h["title"] not in used_titles]
        if not titles:
            print(f"[MISS] {slug:26s}")
            continue
        time.sleep(0.8)
        try:
            id_data = api_get({
                "action": "query",
                "titles": "|".join(titles[:10]),
                "prop": "imageinfo",
                "iiprop": "url|extmetadata|mime|size",
                "iiurlwidth": 1100,
                "format": "json",
            })
        except Exception as e:
            print(f"[ERR2] {slug:26s} | {e}")
            continue

        best = None
        best_sc = -1
        for p in id_data.get("query", {}).get("pages", {}).values():
            if "imageinfo" not in p:
                continue
            title = p["title"]
            if title in used_titles:
                continue
            inf = p["imageinfo"][0]
            if inf.get("mime") not in ("image/jpeg", "image/png", "image/webp"):
                continue
            meta = inf.get("extmetadata", {})
            lic = strip_html(meta.get("LicenseShortName", {}).get("value", ""))
            art = re.sub(r"\s+", " ", strip_html(meta.get("Artist", {}).get("value", "")))[:65] or "Wikimedia Commons"
            sc = score_candidate(title, art, lic, inf.get("width", 0), inf.get("height", 0), req_any)
            if sc > best_sc:
                best_sc = sc
                best = (title, inf, lic, art)

        if not best:
            print(f"[SKIP] {slug:26s} (no clean CC match)")
            continue

        title, inf, lic, art = best
        used_titles.add(title)
        dl_url = inf.get("thumburl") or inf.get("url")
        attr_url = inf.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(title.replace(' ', '_'))}"
        out_p = CAND_DIR / f"{slug}.webp"
        try:
            req = urllib.request.Request(dl_url, headers={"User-Agent": UA})
            raw = urllib.request.urlopen(req, timeout=25).read()
            with Image.open(BytesIO(raw)) as im:
                im = ImageOps.exif_transpose(im)
                if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
                    im = im.convert("RGBA")
                elif im.mode != "RGB":
                    im = im.convert("RGB")
                im.thumbnail((1200, 1200), Image.Resampling.LANCZOS)
                im.save(out_p, format="WEBP", quality=82, method=6)
                w, h = im.size
            kb = out_p.stat().st_size / 1024
            print(f"[OK  ] {slug:26s} | {w:4d}x{h:<4d} | {kb:5.1f} KB | {lic:10s} | {title[:60]}")
            saved.append({
                "slug": slug,
                "category": cat,
                "alt": alt,
                "local_path": str(out_p),
                "src": f"./images/{slug}.webp",
                "sourceName": f"Wikimedia Commons ({art})",
                "license": lic,
                "attributionUrl": attr_url,
                "preserveUncropped": True,
                "commonsTitle": title,
            })
        except Exception as e:
            print(f"[FAIL] {slug:26s} | {e}")

    (CAND_DIR / "manifest.json").write_text(json.dumps(saved, indent=2, ensure_ascii=False), encoding="utf-8")
    sheets = make_contact_sheets(saved)
    print(f"\nDownloaded {len(saved)}/{len(TARGETS)} Wave A candidates | Contact sheets: {[s.name for s in sheets]}")


if __name__ == "__main__":
    main()
