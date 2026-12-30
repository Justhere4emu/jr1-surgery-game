#!/usr/bin/env python3
"""
Waves B, C, D: Fast, polite, zero-429 fetcher using English Wikipedia lead images
+ Commons license verification. Saves uncropped WebPs and labeled contact sheets
into scripts/waves_bcd_candidates/ for mandatory visual QA BEFORE wiring!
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
CAND_DIR = ROOT / "scripts" / "waves_bcd_candidates"
CAND_DIR.mkdir(parents=True, exist_ok=True)
UA = "JR1SurgeryQuestBot/1.0 (https://github.com/Justhere4emu/jr1-surgery-game; educational)"

# (slug, wiki_title, wave, category_label, alt_text)
ARTICLES = [
    # === WAVE B: Clinical Photos, Derm, Wounds, Head/Neck, Urology, Anorectal ===
    ("wb_gynecomastia", "Gynecomastia", "B", "Clinical Photo", "Clinical photograph of gynecomastia"),
    ("wb_peau_dorange", "Inflammatory breast cancer", "B", "Clinical Photo", "Peau d'orange skin changes in inflammatory breast cancer"),
    ("wb_mastitis", "Mastitis", "B", "Clinical Photo", "Clinical photo of acute breast mastitis"),
    ("wb_graves_eye", "Graves' ophthalmopathy", "B", "Clinical Photo", "Graves' orbitopathy / proptosis in hyperthyroidism"),
    ("wb_thyroglossal", "Thyroglossal cyst", "B", "Clinical Photo", "Midline neck swelling: thyroglossal duct cyst"),
    ("wb_branchial_cyst", "Branchial cleft cyst", "B", "Clinical Photo", "Lateral neck swelling: branchial cleft cyst"),
    ("wb_lipoma", "Lipoma", "B", "Clinical Photo", "Benign subcutaneous lipoma"),
    ("wb_ganglion", "Ganglion cyst", "B", "Clinical Photo", "Dorsal wrist ganglion cyst"),
    ("wb_dupuytren", "Dupuytren's contracture", "B", "Clinical Photo", "Dupuytren's palmar fascial contracture"),
    ("wb_pilonidal", "Pilonidal disease", "B", "Clinical Photo", "Sacrococcygeal pilonidal sinus/cyst"),
    ("wb_hydrocele", "Hydrocele", "B", "Clinical Photo", "Scrotal hydrocele / transillumination reference"),
    ("wb_varicocele", "Varicocele", "B", "Clinical Photo", "Varicocele / scrotal venous plexus illustration"),
    ("wb_paraphimosis", "Paraphimosis", "B", "Clinical Photo", "Paraphimosis urologic emergency reference"),
    ("wb_arterial_ulcer", "Arterial insufficiency ulcer", "B", "Derm", "Punched-out arterial ischemic leg ulcer"),
    ("wb_cellulitis", "Cellulitis", "B", "Derm", "Acute spreading bacterial cellulitis of the limb"),
    ("wb_erysipelas", "Erysipelas", "B", "Derm", "Well-demarcated raised erythema of erysipelas"),
    ("wb_herpes_zoster", "Shingles", "B", "Derm", "Dermatomal vesicles of herpes zoster (shingles)"),
    ("wb_pressure_ulcer", "Pressure ulcer", "B", "Derm", "Sacral/heel pressure (decubitus) ulcer"),
    ("wb_paronychia", "Paronychia", "B", "Derm", "Acute paronychia periungual infection"),
    ("wb_spider_angioma", "Spider angioma", "B", "Derm", "Spider angioma (stigmata of chronic liver disease)"),
    ("wb_caput_medusae", "Caput medusae", "B", "Clinical Photo", "Caput medusae engorged periumbilical veins in portal HTN"),
    ("wb_grey_turner", "Grey Turner's sign", "B", "Clinical Photo", "Grey Turner's flank ecchymosis in hemorrhagic pancreatitis"),
    ("wb_cullen_sign", "Cullen's sign", "B", "Clinical Photo", "Cullen's periumbilical ecchymosis in retroperitoneal hemorrhage"),
    ("wb_jaundice", "Jaundice", "B", "Clinical Photo", "Scleral icterus / jaundice"),
    ("wb_lymphoedema", "Lymphedema", "B", "Clinical Photo", "Chronic lower-limb lymphedema"),
    ("wb_ingrown_nail", "Ingrown nail", "B", "Derm", "Ingrown toenail (onychocryptosis)"),
    ("wb_sebaceous_cyst", "Epidermoid cyst", "B", "Derm", "Epidermoid (sebaceous) cyst with central punctum"),
    ("wb_carbuncle", "Carbuncle", "B", "Derm", "Carbuncle multi-headed cutaneous abscess"),

    # === WAVE C: Surgical Instruments & OT Equipment ===
    ("wc_surgical_stapler", "Surgical staple", "C", "Instruments", "Surgical skin/linear stapler and staples"),
    ("wc_electrosurgery", "Electrosurgery", "C", "Instruments", "Electrosurgical unit / cautery pencil"),
    ("wc_yankauer", "Yankauer suction tip", "C", "Instruments", "Yankauer rigid surgical suction tip"),
    ("wc_jp_drain", "Jackson-Pratt drain", "C", "Instruments", "Jackson-Pratt closed-suction surgical drain bulb"),
    ("wc_veress", "Veress needle", "C", "Instruments", "Veress insufflation needle for laparoscopy"),
    ("wc_guedel", "Oropharyngeal airway", "C", "Instruments", "Guedel oropharyngeal airway adjunct"),
    ("wc_npa", "Nasopharyngeal airway", "C", "Instruments", "Nasopharyngeal airway (NPA)"),
    ("wc_lma", "Laryngeal mask airway", "C", "Instruments", "Laryngeal mask airway (LMA) supraglottic device"),
    ("wc_bvm", "Bag valve mask", "C", "Instruments", "Bag-valve-mask (Ambu bag) manual resuscitator"),
    ("wc_tourniquet", "Tourniquet", "C", "Instruments", "Combat application / emergency arterial tourniquet"),
    ("wc_anoscope", "Anoscope", "C", "Instruments", "Anoscope / proctoscope for anorectal exam"),
    ("wc_colonoscope", "Colonoscopy", "C", "Instruments", "Endoscopic colonoscopy procedure/view"),
    ("wc_surgical_drape", "Hemostat", "C", "Instruments", "Hemostat clamp"),
    ("wc_speculum", "Speculum (medical)", "C", "Instruments", "Surgical/vaginal speculum"),
    ("wc_chest_valve", "Heimlich valve", "C", "Instruments", "Heimlich one-way chest drain flutter valve"),
    ("wc_central_line", "Central venous catheter", "C", "Instruments", "Triple-lumen central venous catheter (CVC)"),

    # === WAVE D: ECG, Lab, Microbiology & Surgical Pathology ===
    ("wd_malaria_smear", "Plasmodium falciparum", "D", "Clinical Photo", "Peripheral blood smear showing Plasmodium falciparum rings"),
    ("wd_filariasis", "Wuchereria bancrofti", "D", "Clinical Photo", "Blood smear showing Wuchereria bancrofti microfilaria"),
    ("wd_hydatid_scolex", "Echinococcus granulosus", "D", "Clinical Photo", "Hydatid cyst / Echinococcus pathology"),
    ("wd_amoebic_abscess", "Amoebic liver abscess", "D", "CT", "CT/imaging of amoebic liver abscess"),
    ("wd_crohns", "Crohn's disease", "D", "Clinical Photo", "Endoscopic / gross appearance of Crohn's disease"),
    ("wd_uc", "Ulcerative colitis", "D", "Clinical Photo", "Endoscopic / gross appearance of ulcerative colitis"),
    ("wd_meckel", "Meckel's diverticulum", "D", "Clinical Photo", "Surgical specimen of Meckel's diverticulum"),
    ("wd_barrett", "Barrett's esophagus", "D", "Clinical Photo", "Endoscopic view of Barrett's esophagus"),
    ("wd_esoph_varices", "Esophageal varices", "D", "Clinical Photo", "Endoscopic view of bleeding/dilated esophageal varices"),
    ("wd_ptc_histology", "Papillary thyroid cancer", "D", "Clinical Photo", "Histopathology of papillary thyroid carcinoma (Orphan Annie nuclei)"),
    ("wd_reed_sternberg", "Reed–Sternberg cell", "D", "Clinical Photo", "Classic binucleated Reed-Sternberg cell (Hodgkin lymphoma)"),
    ("wd_tb_granuloma", "Caseous necrosis", "D", "Clinical Photo", "Caseating granuloma pathology in tuberculosis"),
    ("wd_atrial_flutter", "Atrial flutter", "D", "ECG", "ECG showing classic sawtooth atrial flutter waves"),
    ("wd_wpw_ecg", "Wolff–Parkinson–White syndrome", "D", "ECG", "ECG demonstrating WPW delta wave & short PR interval"),
    ("wd_torsades", "Torsades de pointes", "D", "ECG", "ECG strip showing polymorphic VT (Torsades de pointes)"),
    ("wd_sinus_brady", "Sinus bradycardia", "D", "ECG", "ECG demonstrating sinus bradycardia"),
    ("wd_intussusception_gross", "Intussusception (medical disorder)", "D", "Clinical Photo", "Gross pathology / imaging of intussusception"),
    ("wd_peutz_jeghers", "Peutz–Jeghers syndrome", "D", "Derm", "Mucocutaneous melanin macules in Peutz-Jeghers syndrome"),
    ("wd_virchow_node", "Troisier's sign", "D", "Clinical Photo", "Enlarged left supraclavicular Virchow's node"),
    ("wd_paget_breast", "Paget's disease of the breast", "D", "Clinical Photo", "Eczematous nipple-areola changes in Paget's disease of the breast"),
    ("wd_pleomorphic_ad", "Pleomorphic adenoma", "D", "Clinical Photo", "Parotid pleomorphic adenoma clinical/pathology photo"),
    ("wd_cleft_lip", "Cleft lip and cleft palate", "D", "Clinical Photo", "Congenital cleft lip reference"),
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
            draw.text((x0 + 8, y0 + th - 32), f"[{it['wave']}] {it['slug']} ({it['category']})", fill=(56, 189, 248))
            draw.text((x0 + 8, y0 + th - 17), it["commonsTitle"][:52], fill=(226, 232, 240))
        out = CAND_DIR / f"bcd_sheet_{si // per_sheet + 1}.jpg"
        sheet.save(out, quality=84)
        names.append(out.name)
    return names


def main() -> None:
    titles_map: dict[str, dict] = {}
    for i in range(0, len(ARTICLES), 20):
        chunk = ARTICLES[i:i + 20]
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
        for slug, orig_t, wave, cat, alt in chunk:
            final_t = redirects.get(orig_t, orig_t)
            p = pages_by_title.get(final_t)
            if p and p.get("pageimage") and p.get("thumbnail"):
                titles_map[slug] = {
                    "pageimage": f"File:{p['pageimage']}",
                    "thumb": p["thumbnail"]["source"],
                    "wpTitle": final_t,
                    "wave": wave,
                    "category": cat,
                    "alt": alt,
                }
        time.sleep(0.4)

    print(f"Found {len(titles_map)}/{len(ARTICLES)} Wikipedia lead images!")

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
        time.sleep(0.4)

    saved = []
    for slug, info_wp in titles_map.items():
        ft = info_wp["pageimage"].replace("_", " ")
        ci = meta_by_file.get(ft)
        if not ci:
            continue
        mime = ci.get("mime", "")
        if mime not in ("image/jpeg", "image/png", "image/webp"):
            continue
        lic = strip_h(ci.get("extmetadata", {}).get("LicenseShortName", {}).get("value", ""))
        lu = lic.upper()
        if not any(k in lu for k in ("CC", "PUBLIC DOMAIN", "PD")) or "NC" in lu or "ND" in lu:
            continue
        art = re.sub(r"\s+", " ", strip_h(ci.get("extmetadata", {}).get("Artist", {}).get("value", "")))[:65] or "Wikimedia Commons"
        attr_url = ci.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(ft.replace(' ', '_'))}"
        out = CAND_DIR / f"{slug}.webp"
        try:
            raw = urllib.request.urlopen(urllib.request.Request(info_wp["thumb"], headers={"User-Agent": UA}), timeout=25).read()
            with Image.open(BytesIO(raw)) as im:
                im = ImageOps.exif_transpose(im)
                if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
                    im = im.convert("RGBA")
                elif im.mode != "RGB":
                    im = im.convert("RGB")
                im.thumbnail((1100, 1100), Image.Resampling.LANCZOS)
                im.save(out, format="WEBP", quality=82, method=6)
                w, h = im.size
            print(f"[OK  ] [{info_wp['wave']}] {slug:24s} | {w:4d}x{h:<4d} | {out.stat().st_size/1024:5.1f} KB | {lic:10s} | {ft[:46]}")
            saved.append({
                "slug": slug,
                "wave": info_wp["wave"],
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
        time.sleep(0.2)

    (CAND_DIR / "manifest.json").write_text(json.dumps(saved, indent=2, ensure_ascii=False), encoding="utf-8")
    sheets = make_sheets(saved)
    print(f"\nTOTAL SAVED: {len(saved)} | Sheets: {sheets}")


if __name__ == "__main__":
    main()
