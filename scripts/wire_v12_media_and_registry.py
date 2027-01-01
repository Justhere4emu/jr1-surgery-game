#!/usr/bin/env python3
"""Wire exact verified Wikimedia attributions into v1.2 packs, update registry.json & abbreviations.json."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "public" / "data"
NEW = DATA / "new"
NEW_META = json.loads(
    Path(r"C:\Users\Tushar\.gemini\antigravity\brain\51c2988d-412c-46d0-9376-729a702309bf\scratch\v12_candidates\approved_copied_meta.json").read_text(encoding="utf-8")
)

# Exact verified metadata for reused images (extracted from existing repo packs)
REUSED_META = {
    "path_pleomorphic_adenoma.webp": {
        "src": "./images/path_pleomorphic_adenoma.webp",
        "alt": "Cytopathology of pleomorphic adenoma (fibrillary stroma & myoepithelial cells)",
        "sourceName": "Wikimedia Commons (Mikael Häggström, M.D.)",
        "license": "CC0",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Cytopathology_of_pleomorphic_adenoma.png",
    },
    "clin_thyroglossal_cyst.webp": {
        "src": "./images/clin_thyroglossal_cyst.webp",
        "alt": "Midline neck swelling: thyroglossal duct cyst",
        "sourceName": "Wikimedia Commons (Klaus D. Peter, Gummersbach, Germany)",
        "license": "CC BY 3.0 de",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Thyreoglossal_duct_cyst.jpg",
    },
    "diag_cervical_lymph_nodes.webp": {
        "src": "./images/diag_cervical_lymph_nodes.webp",
        "alt": "Gray's Anatomy cervical and supraclavicular lymph node drainage diagram",
        "sourceName": "Wikimedia Commons (Henry Vandyke Carter)",
        "license": "Public domain",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Gray602.png",
        "preserveUncropped": True,
    },
    "spec_splenic_rupture.webp": {
        "src": "./images/spec_splenic_rupture.webp",
        "alt": "Gross surgical specimen of traumatic splenic rupture/laceration",
        "sourceName": "Wikimedia Commons (Thomas Zimmermann (THWZ))",
        "license": "CC BY-SA 3.0 de",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Milzruptur_THWZ.JPG",
    },
    "endo_esophageal_varices.webp": {
        "src": "./images/endo_esophageal_varices.webp",
        "alt": "Endoscopic view of dilated esophageal varices",
        "sourceName": "Wikimedia Commons (Samir, English Wikipedia)",
        "license": "Public domain",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Esophageal_varices_-_wale.jpg",
    },
    "usg_hydrocele.webp": {
        "src": "./images/usg_hydrocele.webp",
        "alt": "Scrotal ultrasound demonstrating large anechoic hydrocele surrounding testis",
        "sourceName": "Wikimedia Commons (Mikael Häggström, M.D.)",
        "license": "CC0",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Ultrasonography_of_hydrocele.jpg",
    },
    "clin_cleft_lip.webp": {
        "src": "./images/clin_cleft_lip.webp",
        "alt": "Clinical photograph of unilateral congenital cleft lip",
        "sourceName": "Wikimedia Commons (James Heilman, MD)",
        "license": "CC BY-SA 3.0",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Cleftlipandpalate.JPG",
    },
    "ct_flail_chest_3d.webp": {
        "src": "./images/ct_flail_chest_3d.webp",
        "alt": "3D CT chest reconstruction demonstrating multiple contiguous rib fractures (flail chest)",
        "sourceName": "Wikimedia Commons (James Heilman, MD)",
        "license": "CC BY-SA 4.0",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Flailchest3to9.png",
    },
    "cxr_left_hemothorax.webp": {
        "src": "./images/cxr_left_hemothorax.webp",
        "alt": "CXR demonstrating large left hemothorax with opacified hemithorax",
        "sourceName": "Wikimedia Commons (Salim S)",
        "license": "CC BY 2.0",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:PMC2567296_1757-1626-1-225-2.png",
    },
    "derm_pressure_ulcer_s4.webp": {
        "src": "./images/derm_pressure_ulcer_s4.webp",
        "alt": "Stage 4 sacral pressure (decubitus) ulcer",
        "sourceName": "Wikimedia Commons (Noles1984)",
        "license": "Public domain",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Decubitus_ulcer_stage_4.jpg",
    },
    "keloid_earlobe.webp": {
        "src": "./images/keloid_earlobe.webp",
        "alt": "Keloid scar extending beyond original wound margin on the earlobe",
        "sourceName": "Wikimedia Commons (Bobjgalindo)",
        "license": "CC BY 4.0",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:A_keloid_scar_on_ear_lobe.jpg",
        "preserveUncropped": True,
    },
    "gen_laparoscopy_diagram.webp": {
        "src": "./images/gen_laparoscopy_diagram.webp",
        "alt": "Sagittal diagram showing CO2 pneumoperitoneum lifting anterior abdominal wall with laparoscope inserted",
        "sourceName": "Wikimedia Commons (BruceBlaus)",
        "license": "CC BY 3.0",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Blausen_0602_Laparoscopy_02.png",
    },
    "inguinal_hernia_diagram.webp": {
        "src": "./images/inguinal_hernia_diagram.webp",
        "alt": "Medical illustration of inguinal hernia anatomy",
        "sourceName": "Wikimedia Commons (BruceBlaus)",
        "license": "CC BY 3.0",
        "attributionUrl": "https://commons.wikimedia.org/wiki/File:Blausen_0560_InguinalHernia.png",
    },
}

def m_new(fname: str, alt: str, uncropped: bool = False) -> dict:
    info = dict(NEW_META[fname])
    info["alt"] = alt
    if uncropped:
        info["preserveUncropped"] = True
    return info

MOD_MEDIA = {
    "mod-v12-salivary": [
        REUSED_META["path_pleomorphic_adenoma.webp"],
        m_new("v12_sialolithiasis.webp", "Radiopaque salivary stone visible at the submandibular (Wharton's) duct orifice (arrow)"),
    ],
    "mod-v12-neck-swellings": [
        REUSED_META["clin_thyroglossal_cyst.webp"],
        REUSED_META["diag_cervical_lymph_nodes.webp"],
        m_new("v12_cystic_hygroma_usg.webp", "Ultrasound of multiseptated anechoic cystic hygroma (lymphangioma) of the neck"),
    ],
    "mod-v12-adrenal-endocrine": [
        m_new("v12_pheo_histology.webp", "Histopathology of adrenal pheochromocytoma demonstrating classic nested (Zellballen) architecture"),
    ],
    "mod-v12-spleen-portal-htn": [
        m_new("v12_splenic_rupture_ct.webp", "Contrast-enhanced abdominal CT showing traumatic splenic laceration/rupture"),
        REUSED_META["spec_splenic_rupture.webp"],
        REUSED_META["endo_esophageal_varices.webp"],
    ],
    "mod-v12-uro-onco-andrology": [
        m_new("v12_clear_cell_rcc.webp", "Clear cell renal cell carcinoma histology showing lipid/glycogen-rich clear cytoplasm and capillary network"),
        m_new("v12_bladder_ucc_histology.webp", "Papillary urothelial carcinoma of the urinary bladder (pT1) histopathology"),
        m_new("v12_seminoma_histology.webp", "Testicular seminoma histology showing uniform clear cells divided by lymphocytic fibrous septa"),
        REUSED_META["usg_hydrocele.webp"],
    ],
    "mod-v12-oral-hn-cleft": [
        m_new("v12_oral_leukoplakia.webp", "Oral leukoplakia: persistent white mucosal plaque that cannot be scraped off"),
        REUSED_META["clin_cleft_lip.webp"],
    ],
    "mod-v12-thoracic-beyond-icd": [
        REUSED_META["ct_flail_chest_3d.webp"],
        REUSED_META["cxr_left_hemothorax.webp"],
        m_new("v12_pericardial_effusion_echo.webp", "Parasternal long-axis echocardiogram showing large pericardial effusion (PE) around the heart"),
        m_new("v12_aortic_dissection_mra.webp", "MR angiography showing aortic dissection intimal flap separating true and false lumens"),
    ],
    "mod-v12-sarcomas-retroperitoneal": [
        m_new("v12_sarcoma_histology.webp", "High-magnification histopathology of soft tissue clear cell sarcoma"),
    ],
    "mod-v12-reconstructive-deep": [
        m_new("v12_z_plasty_diagram.webp", "Four-step Z-plasty flap transposition diagram demonstrating scar lengthening and rotation", uncropped=True),
        REUSED_META["derm_pressure_ulcer_s4.webp"],
        REUSED_META["keloid_earlobe.webp"],
    ],
    "mod-v12-operative-steps": [
        m_new("v12_biliary_tree_diagram.webp", "OpenStax diagram of gallbladder, cystic duct, hepatic ducts, and common bile duct (hepatocystic anatomy)", uncropped=True),
        m_new("v12_cholangiogram_ioc.webp", "Intraoperative cholangiogram (IOC) opacifying the cystic duct and biliary tree during laparoscopic cholecystectomy"),
        REUSED_META["gen_laparoscopy_diagram.webp"],
        REUSED_META["inguinal_hernia_diagram.webp"],
    ],
}

def main() -> int:
    # 1. Patch media arrays in both v1.2 packs
    for pfn in ("pack_new_organ_specialties_a.json", "pack_new_organ_specialties_b.json"):
        fp = NEW / pfn
        pack = json.loads(fp.read_text(encoding="utf-8"))
        for mod in pack["modules"]:
            mid = mod["id"]
            if mid in MOD_MEDIA:
                mod["briefing"][0]["media"] = MOD_MEDIA[mid]
                print(f"MEDIA WIRED {mid}: {len(MOD_MEDIA[mid])} images")
        fp.write_text(json.dumps(pack, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # 2. Register both packs in public/data/new/registry.json
    reg_p = NEW / "registry.json"
    reg = json.loads(reg_p.read_text(encoding="utf-8"))
    existing_ids = {p["packId"] for p in reg["packs"]}
    new_entries = [
        {
            "packId": "pack_new_organ_specialties_a",
            "title": "Organ Specialties A — Head/Neck, Endocrine, Spleen & Urology (v1.2)",
            "priority": "P5",
            "path": "./data/new/pack_new_organ_specialties_a.json",
            "origin": "new",
            "expectedModules": 5,
            "summary": "Salivary glands, non-thyroid neck swellings & neck dissections, adrenal/pheo/MEN, spleen/AAST/portal HTN/TIPSS & urologic oncology/andrology."
        },
        {
            "packId": "pack_new_organ_specialties_b",
            "title": "Organ Specialties B — H&N/Cleft, Thoracic, Sarcoma, Flaps & OT Steps (v1.2)",
            "priority": "P5",
            "path": "./data/new/pack_new_organ_specialties_b.json",
            "origin": "new",
            "expectedModules": 5,
            "summary": "Oral cavity/OSMF/cleft lip & palate, thoracic beyond ICD (empyema, tamponade, dissection, TEF), sarcomas/GIST, flaps/Z-plasty & classic OT steps."
        },
    ]
    for e in new_entries:
        if e["packId"] not in existing_ids:
            reg["packs"].append(e)
            print(f"REGISTERED {e['packId']}")
    reg_p.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # 3. Merge v1.2 abbreviations into public/data/abbreviations.json (zero duplicates!)
    ab_p = DATA / "abbreviations.json"
    ab = json.loads(ab_p.read_text(encoding="utf-8"))
    by_key = {row[0].lower(): row for row in ab}

    # Enrich 3 dual-meaning entries
    enrich = {
        "acc": ["ACC", "American College of Cardiology / Adrenocortical Carcinoma", "Guidelines", "Context-dependent: cardiology college or malignant adrenal tumor (>4 cm, >10 HU)"],
        "alt": ["ALT", "Alanine Aminotransferase / Anterolateral Thigh Flap", "Labs/Rad", "Context-dependent: hepatocellular LFT marker or workhorse microsurgical free flap"],
        "arr": ["ARR", "Absolute Risk Reduction / Aldosterone-to-Renin Ratio", "Guidelines", "Context-dependent: NNT = 1 / ARR, or primary aldosteronism (Conn) screen"],
    }
    for k, val in enrich.items():
        if k in by_key:
            by_key[k] = val

    add_rows = [
        ["SAN", "Spinal Accessory Nerve (CN XI)", "Surgery", "Crosses Level V (posterior triangle); injury causes winged/drooping shoulder"],
        ["MRND", "Modified Radical Neck Dissection", "Surgery", "Clears Levels I–V; Type I spares SAN, II spares SAN+IJV, III spares SAN+IJV+SCM"],
        ["SND", "Selective Neck Dissection", "Surgery", "Preserves 1+ lymph node levels (e.g. supraomohyoid I–III for oral SCC)"],
        ["RND", "Radical Neck Dissection", "Surgery", "Clears Levels I–V + sacrifices SAN, IJV, and SCM"],
        ["RCC", "Renal Cell Carcinoma", "Clinical", "Classic triad: hematuria + flank pain + mass (10%); Stauffer syndrome; VHL"],
        ["TURBT", "Transurethral Resection of Bladder Tumor", "Surgery", "Staging & initial treatment for bladder urothelial carcinoma"],
        ["NSGCT", "Non-Seminomatous Germ Cell Tumor", "Clinical", "Testicular GCT (elevated AFP overrides pure seminoma histology!)"],
        ["GCT", "Germ Cell Tumor", "Clinical", "Testicular/ovarian/mediastinal tumor (seminoma vs NSGCT)"],
        ["ADT", "Androgen Deprivation Therapy", "Surgery", "Standard systemic backbone for metastatic prostate cancer"],
        ["BCG", "Bacillus Calmette-Guérin", "Surgery", "Intravesical immunotherapy for high-risk NMIBC (or TB vaccine)"],
        ["OSMF", "Oral Submucous Fibrosis", "Clinical", "Areca-nut premalignant fibrotic bands + progressive trismus (India)"],
        ["DOI", "Depth of Invasion", "Guidelines", "AJCC 8e Oral SCC T-stage modifier (>3–4 mm → elective neck dissection)"],
        ["ENE", "Extranodal Extension", "Guidelines", "AJCC 8e Head & Neck N-stage modifier (tumor breaching lymph node capsule)"],
        ["EA", "Esophageal Atresia", "Clinical", "Neonatal drooling/choking; coiled NG tube (pure EA = gasless abdomen)"],
        ["EA/TEF", "Esophageal Atresia / Tracheoesophageal Fistula", "Clinical", "Type C (~85%): upper blind pouch + distal TEF (air in stomach!)"],
        ["VATS", "Video-Assisted Thoracoscopic Surgery", "Surgery", "Minimally invasive thoracic approach (e.g. Stage 2 empyema, biopsy)"],
        ["STS", "Soft Tissue Sarcoma", "Clinical", "Red flags: >5 cm, deep, growing, painful — MRI + longitudinal CNB!"],
        ["GIST", "Gastrointestinal Stromal Tumor", "Clinical", "CD117 (c-KIT)+ / DOG1+; wedge resection (no lymphadenectomy) + imatinib"],
        ["TRAM", "Transverse Rectus Abdominis Myocutaneous Flap", "Surgery", "Autologous breast reconstruction pedicled on superior epigastric a."],
        ["TFL", "Tensor Fasciae Latae Flap", "Surgery", "Classic myocutaneous flap for Stage 4 trochanteric pressure ulcers"],
        ["DCS", "Damage Control Surgery", "Surgery", "Triggered by lethal triad (hypothermia, acidosis, coagulopathy); pack & ICU fix"],
        ["HVPG", "Hepatic Venous Pressure Gradient", "Labs/Rad", "Normal 1–5 mmHg; portal HTN ≥10 mmHg; variceal bleed ≥12 mmHg"],
        ["TIPSS", "Transjugular Intrahepatic Portosystemic Shunt", "Surgery", "Rescue bridge for refractory variceal bleed; increases encephalopathy"],
        ["DSRS", "Distal Splenorenal Shunt (Warren Shunt)", "Surgery", "Selective portal-systemic shunt preserving hepatopetal liver flow"],
        ["OPSI", "Overwhelming Post-Splenectomy Infection", "Clinical", "Fulminant encapsulated sepsis (SHiN); prevent with 2-wk pre/post vaccines"],
        ["NCPF", "Non-Cirrhotic Portal Fibrosis", "Clinical", "Indian cause of intrahepatic non-cirrhotic portal hypertension"],
        ["SHiN", "S. pneumoniae, H. influenzae b, N. meningitidis", "Clinical", "Mnemonic for encapsulated organisms causing OPSI post-splenectomy"],
        ["ZES", "Zollinger-Ellison Syndrome", "Clinical", "Gastrinoma → severe/jejunal ulcers + diarrhea; fasting gastrin >1,000 + pH <2"],
        ["CN VII", "Facial Nerve (Cranial Nerve VII)", "Clinical", "Main trunk landmark in parotidectomy: tragal pointer / tympanomastoid suture"],
        ["CN XI", "Spinal Accessory Nerve (Cranial Nerve XI)", "Clinical", "Traverses Level V posterior triangle; trapezius/shoulder shrug"],
        ["CN XII", "Hypoglossal Nerve (Cranial Nerve XII)", "Clinical", "At risk in submandibular excision; tongue deviates TOWARD injured side"],
        ["H&N", "Head and Neck", "Surgery", "Head & neck surgical oncology / airway subspecialty"],
        ["NMIBC", "Non-Muscle-Invasive Bladder Cancer", "Clinical", "Ta / CIS / T1 bladder urothelial carcinoma (TURBT + intravesical BCG)"],
        ["MIBC", "Muscle-Invasive Bladder Cancer", "Clinical", "≥T2 bladder carcinoma (neoadjuvant chemo + radical cystectomy)"],
        ["BEP", "Bleomycin, Etoposide, Cisplatin", "Surgery", "Standard chemotherapy regimen for metastatic testicular GCT / NSGCT"],
        ["LBO", "Large Bowel Obstruction", "Clinical", "Closed-loop cecal diameter >10–12 cm risks perforation (Laplace's law)"],
        ["BDI", "Bile Duct Injury", "Surgery", "Major lap chole complication prevented by Strasberg's CVS & bailout"],
    ]
    added_ab = 0
    for row in add_rows:
        if row[0].lower() not in by_key:
            by_key[row[0].lower()] = row
            added_ab += 1

    sorted_ab = sorted(by_key.values(), key=lambda r: r[0].lower())
    ab_p.write_text(json.dumps(sorted_ab, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"ABBREVIATIONS: added {added_ab}, total now {len(sorted_ab)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
