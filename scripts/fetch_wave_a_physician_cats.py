#!/usr/bin/env python3
"""
Fetch high-yield verified real radiology/CT/USG/ECG scans in minimal API calls
from curated Wikimedia Commons physician/medical categories!
Generates labeled contact sheets for visual QA before wiring into public/images/.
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
CAND_DIR = ROOT / "scripts" / "wave_a2_candidates"
CAND_DIR.mkdir(parents=True, exist_ok=True)
UA = "JR1SurgeryQuestBot/1.0 (https://github.com/Justhere4emu/jr1-surgery-game; educational)"

# Category -> list of (slug, keyword_regex, category_label, alt)
SOURCES = [
    ("Category:Medical_X-rays", 50, [
        ("cxr_effusion", r"pleural.?effusion", "Radiology", "Chest X-ray demonstrating pleural effusion"),
        ("cxr_cardiomegaly", r"cardiomegal|heart.?failure|pulmonary.?edema", "Radiology", "Chest X-ray showing cardiomegaly / pulmonary congestion"),
        ("cxr_hemothorax", r"hemothora|haemothora", "Radiology", "Chest imaging showing hemothorax"),
        ("axr_rigler", r"rigler|pneumoperiton", "Radiology", "Abdominal radiograph showing pneumoperitoneum / Rigler sign"),
        ("xr_colles", r"colles|distal.?radius", "Radiology", "Wrist radiograph demonstrating distal radius (Colles) fracture"),
        ("xr_pelvis_fx", r"pelvi.*fractur|open.?book", "Radiology", "AP pelvis radiograph showing pelvic fracture"),
        ("xr_rib_fx", r"rib.?fractur|flail", "Radiology", "Chest radiograph demonstrating rib fractures"),
    ]),
    ("Category:CT_scans_of_the_abdomen", 50, [
        ("ct_aaa", r"aneurysm|aaa", "CT", "Axial CT showing abdominal aortic aneurysm (AAA)"),
        ("ct_hydatid", r"hydatid|echinococ", "CT", "CT scan showing hepatic hydatid cyst"),
        ("ct_liver_abscess", r"abscess", "CT", "CT scan showing hepatic abscess"),
        ("ct_diverticulitis", r"diverticul", "CT", "Axial CT demonstrating acute diverticulitis"),
        ("ct_hydronephrosis", r"hydronephr|calculus|stone", "CT", "CT scan showing hydronephrosis / ureteric stone"),
        ("ct_splenic_lac", r"spleen|splenic", "CT", "Axial CT showing splenic pathology/injury"),
    ]),
    ("Category:Medical_ultrasonography_of_the_abdomen", 50, [
        ("usg_gallstone", r"gallstone|cholelith|calculus", "USG", "Abdominal ultrasound showing gallstone with acoustic shadowing"),
        ("usg_hydronephrosis", r"hydronephr", "USG", "Renal ultrasound showing hydronephrosis"),
        ("usg_ascites", r"ascites|free.?fluid", "USG", "Abdominal ultrasound demonstrating ascites / free fluid"),
    ]),
    ("Category:X-rays_of_bone_fractures", 50, [
        ("xr_femur_fx", r"femur|femoral", "Radiology", "Radiograph demonstrating femur fracture"),
        ("xr_humerus_fx", r"humer", "Radiology", "Radiograph demonstrating humerus fracture"),
        ("xr_clavicle_fx", r"clavic", "Radiology", "Radiograph demonstrating clavicle fracture"),
        ("xr_tibia_fx", r"tibia", "Radiology", "Radiograph demonstrating tibial fracture"),
    ]),
    ("Category:ECG_images", 50, [
        ("ecg_stemi", r"stemi|infarct|elevation", "ECG", "12-lead ECG showing acute myocardial infarction / ST elevation"),
        ("ecg_vtach", r"ventricular.?tach|vtach|\bvt\b", "ECG", "ECG strip showing ventricular tachycardia"),
        ("ecg_lbbb", r"lbbb|left.?bundle", "ECG", "12-lead ECG showing left bundle branch block (LBBB)"),
        ("ecg_rbbb", r"rbbb|right.?bundle", "ECG", "12-lead ECG showing right bundle branch block (RBBB)"),
        ("ecg_block", r"heart.?block|av.?block|3rd.?degree", "ECG", "ECG showing AV conduction block"),
        ("ecg_afib_std", r"atrial.?fib|\bafib\b", "ECG", "12-lead ECG showing atrial fibrillation"),
    ]),
    ("Category:Subarachnoid_hemorrhage", 40, [
        ("ct_sah", r"ct|hemorrhag|haemorrhag", "CT", "Non-contrast CT head demonstrating subarachnoid hemorrhage"),
    ]),
    ("Category:Pleural_effusion", 40, [
        ("cxr_effusion2", r"x.?ray|cxr|radiograph|effusion", "Radiology", "Chest radiograph demonstrating pleural effusion"),
    ]),
    ("Category:Achalasia", 40, [
        ("rad_achalasia", r"barium|swallow|achalasia|esophag|oesophag", "Radiology", "Barium swallow demonstrating bird-beak tapering in achalasia"),
    ]),
    ("Category:Cholelithiasis", 40, [
        ("usg_cholelith2", r"usg|ultraso|sono|gallstone", "USG", "Ultrasound demonstrating gallstone(s) / cholelithiasis"),
    ]),
    ("Category:Hydronephrosis", 40, [
        ("usg_hydro2", r"usg|ultraso|sono|ct|hydronephr", "USG", "Imaging demonstrating hydronephrosis"),
    ]),
    ("Category:Abdominal_aortic_aneurysm", 40, [
        ("ct_aaa2", r"ct|aneurysm|aaa", "CT", "CT scan demonstrating abdominal aortic aneurysm (AAA)"),
    ]),
    ("Category:Gallstones", 40, [
        ("clin_gallstones", r"gallstone|cholesterol|pigment", "Clinical Photo", "Surgical specimen of excised gallstones"),
    ]),
    ("Category:Diverticulitis", 40, [
        ("ct_divert2", r"ct|diverticul", "CT", "CT scan demonstrating acute colonic diverticulitis"),
    ]),
    ("Category:Echinococcosis", 40, [
        ("ct_hydatid2", r"ct|liver|cyst|echino|hydatid", "CT", "Imaging demonstrating hepatic hydatid cyst"),
    ]),
]


def api_get(params: dict) -> dict:
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def strip_html(s: str) -> str:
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
        out = CAND_DIR / f"sheet_{si // per_sheet + 1}.jpg"
        sheet.save(out, quality=85)
        names.append(out.name)
    return names


def main() -> None:
    saved = []
    used_titles = set()
    used_base = set()
    for cat, lim, rules in SOURCES:
        time.sleep(2.0)
        try:
            d = api_get({
                "action": "query",
                "generator": "categorymembers",
                "gcmtitle": cat,
                "gcmtype": "file",
                "gcmlimit": lim,
                "prop": "imageinfo",
                "iiprop": "url|extmetadata|mime|size",
                "iiurlwidth": 1100,
                "format": "json",
            })
        except Exception as e:
            print(f"[ERR ] {cat}: {e}")
            continue
        pages = [p for p in d.get("query", {}).get("pages", {}).values() if "imageinfo" in p]
        print(f"--- {cat} (pool={len(pages)}) ---")
        for slug, pat, label, alt in rules:
            base_key = slug.rstrip("0123456789")
            if base_key in used_base:
                continue
            rx = re.compile(pat, re.I)
            pick = None
            for p in pages:
                title = p["title"]
                if title in used_titles:
                    continue
                tl = title.lower()
                if not rx.search(title):
                    continue
                if any(b in tl for b in ("logo", "icon", "blausen", "smart-servier", "diagram", "drawing", "190", "191", "192", "18")):
                    continue
                inf = p["imageinfo"][0]
                if inf.get("mime") not in ("image/jpeg", "image/png", "image/webp"):
                    continue
                if inf.get("width", 0) < 350 or inf.get("height", 0) < 220:
                    continue
                lic = strip_html(inf.get("extmetadata", {}).get("LicenseShortName", {}).get("value", ""))
                lu = lic.upper()
                if not any(k in lu for k in ("CC", "PUBLIC DOMAIN", "PD")) or "NC" in lu or "ND" in lu:
                    continue
                pick = (title, inf, lic)
                break
            if not pick:
                continue
            title, inf, lic = pick
            used_titles.add(title)
            used_base.add(base_key)
            art = re.sub(r"\s+", " ", strip_html(inf.get("extmetadata", {}).get("Artist", {}).get("value", "")))[:65] or "Wikimedia Commons"
            dl_url = inf.get("thumburl") or inf.get("url")
            attr_url = inf.get("descriptionurl") or ""
            out = CAND_DIR / f"{slug}.webp"
            try:
                raw = urllib.request.urlopen(urllib.request.Request(dl_url, headers={"User-Agent": UA}), timeout=25).read()
                with Image.open(BytesIO(raw)) as im:
                    im = ImageOps.exif_transpose(im)
                    if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
                        im = im.convert("RGBA")
                    elif im.mode != "RGB":
                        im = im.convert("RGB")
                    im.thumbnail((1200, 1200), Image.Resampling.LANCZOS)
                    im.save(out, format="WEBP", quality=82, method=6)
                    w, h = im.size
                print(f"  [OK] {slug:20s} | {w:4d}x{h:<4d} | {out.stat().st_size/1024:5.1f} KB | {lic:10s} | {title[:55]}")
                saved.append({
                    "slug": slug,
                    "category": label,
                    "alt": alt,
                    "local_path": str(out),
                    "src": f"./images/{slug}.webp",
                    "sourceName": f"Wikimedia Commons ({art})",
                    "license": lic,
                    "attributionUrl": attr_url,
                    "preserveUncropped": True,
                    "commonsTitle": title,
                })
            except Exception as e:
                print(f"  [FAIL] {slug}: {e}")

    (CAND_DIR / "manifest.json").write_text(json.dumps(saved, indent=2, ensure_ascii=False), encoding="utf-8")
    sheets = make_sheets(saved)
    print(f"\nTOTAL SAVED: {len(saved)} | Sheets: {sheets}")


if __name__ == "__main__":
    main()
