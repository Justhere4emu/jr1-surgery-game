#!/usr/bin/env python3
"""
Build public/data/abbreviations.json as exact 4-tuples: [code, fullForm, category, note]
Merges all 475 legacy JR1 Night Duty entries + all new General Surgery Quest terms
(deduplicated case-insensitively with ZERO duplicate keys, sorted alphabetically).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(r"C:\JR1Temp\jr1-surgery-game")
PUB = ROOT / "public"
DATA = PUB / "data"

# Save existing abbreviations before overwriting so we merge every unique new-game term!
EXISTING_PATH = DATA / "abbreviations.json"
existing_entries = []
if EXISTING_PATH.is_file():
    raw_ex = json.loads(EXISTING_PATH.read_text(encoding="utf-8"))
    if isinstance(raw_ex, list):
        existing_entries = raw_ex
    elif isinstance(raw_ex, dict):
        for e in raw_ex.get("entries", []):
            existing_entries.append([e.get("term", ""), e.get("full", ""), e.get("category", "Clinical"), e.get("note", "")])

RAW_TEXT = """
**Clinical**
- `AACG` — Acute Angle-Closure Glaucoma (Ophthalmology emergency)
- `ABCDE` — Airway, Breathing, Circulation, Disability, Exposure (Primary survey; ATLS 11e adds x)
- `ACS` — Acute Compartment Syndrome (Surgical emergency — do not wait for pulselessness)
- `ADH` — Antidiuretic Hormone (Vasopressin)
- `AES` — Acute Encephalitis Syndrome (Chamki Bukhar — Bihar/UP pediatric alert)
- `AF` — Atrial Fibrillation
- `AFE` — Amniotic Fluid Embolism (OBG emergency)
- `AHTR` — Acute Hemolytic Transfusion Reaction (ABO incompatibility emergency)
- `AKI` — Acute Kidney Injury (Staged by KDIGO criteria)
- `ALI` — Acute Limb Ischemia (6 Ps; staged by Rutherford I–III)
- `ARDS` — Acute Respiratory Distress Syndrome (Non-cardiogenic bilateral pulmonary infiltrates)
- `ASBO` — Adhesive Small Bowel Obstruction (WSC protocol when stable)
- `ATN` — Acute Tubular Necrosis
- `AUD` — Alcohol Use Disorder
- `AV` — Arteriovenous / Atrioventricular (e.g. AV fistula or AV block)
- `AVN` — Avascular Necrosis
- `AVPU` — Alert, Verbal, Pain, Unresponsive (Rapid consciousness check)
- `BCC` — Basal Cell Carcinoma
- `BMI` — Body Mass Index (kg/m²)
- `BP` — Blood Pressure
- `BPH` — Benign Prostatic Hyperplasia
- `C. diff` — Clostridioides difficile (Antibiotic-associated colitis)
- `CAM` — Confusion Assessment Method (Post-op delirium screening tool)
- `CFT` — Capillary Fill Time / Complement Fixation Test (Context-dependent)
- `CHF` — Congestive Heart Failure
- `CICO` — Can't Intubate, Can't Oxygenate (Emergency front-of-neck airway / cricothyroidotomy)
- `CKD` — Chronic Kidney Disease (Adjust renally cleared drug doses)
- `CNS` — Central Nervous System
- `COPD` — Chronic Obstructive Pulmonary Disease
- `CPP` — Cerebral Perfusion Pressure (MAP − ICP; BTF target 60–70 mmHg)
- `CPR` — Cardiopulmonary Resuscitation
- `CVD` — Cardiovascular Disease
- `CVS` — Cardiovascular System / Critical View of Safety (Context-dependent: medical system or Strasberg lap chole landmark)
- `DBP` — Diastolic Blood Pressure
- `DCIS` — Ductal Carcinoma In Situ (Non-invasive breast neoplasia)
- `DFU` — Diabetic Foot Ulcer (Neuropathic/ischemic ulceration)
- `DIC` — Disseminated Intravascular Coagulation (Consumptive coagulopathy)
- `DKA` — Diabetic Ketoacidosis
- `DM` — Diabetes Mellitus
- `DRESS` — Drug Reaction with Eosinophilia and Systemic Symptoms (Severe drug rash)
- `DVT` — Deep Vein Thrombosis
- `E/V/M` — Eye / Verbal / Motor Response (GCS 3–15 components: E1–4, V1–5, M1–6)
- `EDH` — Epidural Hematoma (Biconvex CT, stops at sutures)
- `EHPVO` — Extrahepatic Portal Vein Obstruction (Cause of variceal bleed in India)
- `FES` — Fat Embolism Syndrome (Gurd criteria after long-bone fracture)
- `GBC` — Gallbladder Cancer (High incidence in Gangetic belt: UP/BR/WB/AS)
- `GCS` — Glasgow Coma Scale (Severe TBI = post-resus GCS 3–8)
- `GI` — Gastrointestinal
- `HBV` — Hepatitis B Virus (NSI PEP depends on HBsAg/anti-HBs)
- `HCC` — Hepatocellular Carcinoma
- `HCV` — Hepatitis C Virus (NSI follow-up serology/RNA)
- `HIV` — Human Immunodeficiency Virus (NSI PEP started ASAP within 72 hr)
- `HPA` — Hypothalamic-Pituitary-Adrenal Axis (Peri-op stress steroid consideration)
- `HPS` — Hypertrophic Pyloric Stenosis (Pediatric non-bilious projectile vomiting)
- `HR` — Heart Rate
- `IAP` — Intra-Abdominal Pressure (Abdominal compartment syndrome monitoring)
- `ICP` — Intracranial Pressure (BTF 4e treat threshold >22 mmHg)
- `IOP` — Intraocular Pressure (Elevated in AACG / retrobulbar hemorrhage)
- `IUP` — Intrauterine Pregnancy (Key exclusion in ectopic workup)
- `JE` — Japanese Encephalitis (Endemic acute encephalitis — UP/Assam)
- `JNA` — Juvenile Nasopharyngeal Angiofibroma (ENT vascular tumor — do not biopsy)
- `JVP` — Jugular Venous Pressure
- `LAST` — Local Anesthetic Systemic Toxicity (Treated with 20% lipid emulsion)
- `LMN` — Lower Motor Neuron
- `LMP` — Last Menstrual Period
- `LUQ` — Left Upper Quadrant
- `MAP` — Mean Arterial Pressure (Diastolic + 1/3 pulse pressure)
- `MRSA` — Methicillin-Resistant Staphylococcus aureus
- `N/V` — Nausea / Vomiting
- `NIFTP` — Noninvasive Follicular Thyroid Neoplasm with Papillary-like Nuclear Features (Bethesda 2023 ROM impact)
- `NSF` — Nephrogenic Systemic Fibrosis (Gadolinium risk in severe CKD)
- `NSI` — Needle-Stick Injury (Occupational sharps exposure)
- `NSTI` — Necrotizing Soft Tissue Infection (Surgical debridement emergency)
- `ODS` — Osmotic Demyelination Syndrome (Rapid sodium overcorrection risk)
- `PAD` — Peripheral Artery Disease
- `PE` — Pulmonary Embolism (Also Physical Exam in context)
- `PID` — Pelvic Inflammatory Disease
- `PKDL` — Post-Kala-azar Dermal Leishmaniasis (Eastern UP/Bihar endemic cue)
- `PMH` — Past Medical History
- `PONV` — Post-Operative Nausea and Vomiting
- `PPU` — Perforated Peptic Ulcer (Surgical abdomen emergency)
- `PTX` — Pneumothorax
- `RA` — Room Air (21% FiO2 when documenting SpO2)
- `RAAS` — Renin-Angiotensin-Aldosterone System
- `RAPD` — Relative Afferent Pupillary Defect (Optic nerve / retrobulbar injury sign)
- `RBH` — Retrobulbar Hemorrhage (Emergency lateral canthotomy/cantholysis)
- `RIF` — Right Iliac Fossa (Appendicitis tenderness site)
- `RLQ` — Right Lower Quadrant
- `ROSC` — Return of Spontaneous Circulation
- `RR` — Respiratory Rate
- `RUQ` — Right Upper Quadrant
- `SA` — Subarachnoid / Sinoatrial / Share-Alike (Context-dependent)
- `SAP` — Severe Acute Pancreatitis (or Surgical Antibiotic Prophylaxis; context-dependent)
- `SBO` — Small Bowel Obstruction
- `SBP` — Systolic Blood Pressure (or Spontaneous Bacterial Peritonitis; context-dependent)
- `SCC` — Squamous Cell Carcinoma (or Surviving Sepsis Campaign; context-dependent)
- `SCD` — Sickle Cell Disease (Chhattisgarh tribal screening alert)
- `SCI` — Spinal Cord Injury
- `SDH` — Subdural Hematoma (Crescentic CT, crosses sutures)
- `SI` — Shock Index (HR / SBP; ≥0.9–1.0 raises occult shock concern)
- `SIRS` — Systemic Inflammatory Response Syndrome (Temp, HR, RR/PaCO2, WBC)
- `SJS` — Stevens-Johnson Syndrome (Severe mucocutaneous drug reaction, <10% BSA)
- `SSI` — Surgical Site Infection
- `SSTI` — Skin and Soft Tissue Infection
- `SVR` — Systemic Vascular Resistance
- `TACO` — Transfusion-Associated Circulatory Overload (Differentiate from TRALI)
- `TB` — Tuberculosis
- `TBI` — Traumatic Brain Injury
- `TBSA` — Total Body Surface Area (Burn size — Rule of Nines / Lund-Browder)
- `TEN` — Toxic Epidermal Necrolysis (Severe mucocutaneous reaction, >30% BSA)
- `TOA` — Tubo-Ovarian Abscess
- `TRALI` — Transfusion-Related Acute Lung Injury (Non-cardiogenic edema ≤6 hr post-transfusion)
- `UGI` — Upper Gastrointestinal
- `UGIB` — Upper Gastrointestinal Bleed
- `UOP` — Urine Output (Key resuscitation endpoint)
- `UTI` — Urinary Tract Infection
- `VF` — Ventricular Fibrillation (Shockable cardiac arrest rhythm)
- `VICC` — Venom-Induced Consumption Coagulopathy (Viper envenoming — screened via 20WBCT)
- `VLU` — Venous Leg Ulcer
- `VTE` — Venous Thromboembolism (DVT + PE)
- `xABCDE` — Exsanguinating hemorrhage + Airway, Breathing, Circulation, Disability, Exposure (ATLS 11e primary survey)

**Labs/Rad**
- `20WBCT` — 20-Minute Whole Blood Clotting Test (Clean, dry glass tube — viper coagulopathy screen)
- `AB` — Blood Group AB (Universal plasma — no anti-A / anti-B)
- `ABG` — Arterial Blood Gas (Radial draw in dry heparinized syringe)
- `ABO` — ABO Blood Group System
- `ABPI` — Ankle-Brachial Pressure Index (Arterial vs venous ulcer cutoff)
- `ACTH` — Adrenocorticotropic Hormone
- `AFB` — Acid-Fast Bacilli (TB microscopy)
- `AFP` — Alpha-Fetoprotein (HCC / yolk sac tumor marker)
- `AG` — Anion Gap (Na − (Cl + HCO3))
- `ALP` — Alkaline Phosphatase (Cholestatic LFT marker)
- `ALT` — Alanine Aminotransferase (Hepatocellular LFT marker)
- `ANP` — Atrial Natriuretic Peptide
- `anti-HBs` — Antibody to Hepatitis B Surface Antigen (Confirms HBV immunity, ≥10 mIU/mL)
- `anti-HCV` — Antibody to Hepatitis C Virus (HCV screening test)
- `AP` — Anteroposterior (X-ray projection)
- `aPTT` — Activated Partial Thromboplastin Time (Intrinsic pathway / UFH monitoring)
- `AST` — Aspartate Aminotransferase (Hepatocellular LFT marker)
- `AXR` — Abdominal X-Ray
- `BG` — Blood Glucose / Blood Group (Context-dependent)
- `BNP` — B-Type Natriuretic Peptide (Heart failure / TACO biomarker)
- `BUN` — Blood Urea Nitrogen
- `CA-125` — Cancer Antigen 125 (Ovarian epithelial tumor marker)
- `CBC` — Complete Blood Count
- `CBNAAT` — Cartridge-Based Nucleic Acid Amplification Test (GeneXpert; rapid TB + rifampicin resistance)
- `CEA` — Carcinoembryonic Antigen (Colorectal cancer marker)
- `CECT` — Contrast-Enhanced Computed Tomography
- `CK` — Creatine Kinase (also CPK; rhabdomyolysis / muscle necrosis marker)
- `CO2` — Carbon Dioxide
- `CPK` — Creatine Phosphokinase (same as CK)
- `CRP` — C-Reactive Protein (Inflammatory marker)
- `CSF` — Cerebrospinal Fluid
- `CT` — Computed Tomography
- `CTA` — CT Angiography
- `CTG` — Cardiotocography (Fetal monitoring in pregnancy trauma)
- `CTPA` — CT Pulmonary Angiography (Gold standard for suspected PE)
- `CXR` — Chest X-Ray
- `D-dimer` — Fibrin Degradation Fragment D-dimer (Rule-out test for low pre-test VTE/PE)
- `DNA` — Deoxyribonucleic Acid
- `DPG` — 2,3-Diphosphoglycerate (2,3-BPG; O2-Hb dissociation curve)
- `ECG` — Electrocardiogram
- `EDTA` — Ethylenediaminetetraacetic Acid (Purple-top anticoagulant tube)
- `eFAST` — Extended Focused Assessment with Sonography in Trauma (FAST + bilateral lung US)
- `eGFR` — Estimated Glomerular Filtration Rate
- `EPO` — Erythropoietin
- `ER/PR` — Estrogen Receptor / Progesterone Receptor (Breast cancer IHC on CNB)
- `ESR` — Erythrocyte Sedimentation Rate
- `FAST` — Focused Assessment with Sonography in Trauma (4-view bedside free-fluid exam)
- `FiO2` — Fraction of Inspired Oxygen (Room air = 0.21)
- `FRC` — Functional Residual Capacity
- `GGT` — Gamma-Glutamyl Transferase (Biliary / alcohol LFT marker)
- `HAGMA` — High Anion Gap Metabolic Acidosis
- `Hb` — Hemoglobin
- `HbA` — Adult Hemoglobin (α2β2)
- `HBeAg` — Hepatitis B e-Antigen (High HBV infectivity)
- `HbF` — Fetal Hemoglobin (α2γ2; protective in SCD)
- `HBsAg` — Hepatitis B Surface Antigen (Active HBV marker)
- `HbS` — Sickle Hemoglobin (Mutant β-globin driving SCD)
- `HCO3` — Bicarbonate
- `HER2` — Human Epidermal Growth Factor Receptor 2 (Breast cancer receptor assay)
- `HPLC` — High-Performance Liquid Chromatography (Confirms SCD / trait)
- `IgE` — Immunoglobulin E (Anaphylaxis / type I hypersensitivity)
- `IL-1` — Interleukin-1 (Pro-inflammatory cytokine)
- `IL-6` — Interleukin-6 (Pro-inflammatory / surgical stress cytokine)
- `INR` — International Normalized Ratio
- `IU` — International Unit (TIG, insulin, heparin dosing unit)
- `LFT` — Liver Function Tests
- `LY30` — Lysis at 30 Minutes (TEG hyperfibrinolysis parameter)
- `MA` — Maximum Amplitude (TEG clot strength / platelets)
- `MCF` — Maximum Clot Firmness (ROTEM platelets + fibrinogen)
- `mEq/L` — Milliequivalents per Liter (Electrolyte concentration unit)
- `ML` — Maximum Lysis (ROTEM hyperfibrinolysis marker)
- `mL/hr` — Milliliters per Hour (IV infusion rate)
- `mL/kg/hr` — Milliliters per Kilogram per Hour (Weight-based UOP / fluid target)
- `mmHg` — Millimeters of Mercury (Pressure unit)
- `mmol/L` — Millimoles per Liter (SI concentration unit)
- `MRCP` — Magnetic Resonance Cholangiopancreatography
- `MRI` — Magnetic Resonance Imaging
- `NAGMA` — Normal Anion Gap Metabolic Acidosis (Hyperchloremic acidosis)
- `NBF` — Neutral Buffered Formalin (10% histopathology fixative)
- `NT-proBNP` — N-Terminal pro-B-Type Natriuretic Peptide
- `O2` — Oxygen
- `P/F` — PaO2 / FiO2 Ratio (ARDS oxygenation severity index)
- `PaCO2` — Arterial Partial Pressure of Carbon Dioxide (Normal 35–45 mmHg)
- `PaO2` — Arterial Partial Pressure of Oxygen
- `pH` — Negative Log of Hydrogen Ion Concentration (Normal arterial pH 7.35–7.45)
- `PMN` — Polymorphonuclear Leukocyte (Neutrophil)
- `PO2` — Partial Pressure of Oxygen
- `PO4` — Phosphate (Refeeding syndrome electrolyte)
- `POC` — Point-of-Care (e.g. POC glucose)
- `POCUS` — Point-of-Care Ultrasound
- `PT/INR` — Prothrombin Time / International Normalized Ratio (Extrinsic pathway / warfarin)
- `PTH` — Parathyroid Hormone
- `QRS` — QRS Complex (ECG; widens in severe hyperkalemia)
- `QT` — QT Interval (ECG)
- `QTc` — Corrected QT Interval (ECG; torsades risk if prolonged)
- `RDT` — Rapid Diagnostic Test (e.g. malaria antigen strip)
- `RFT` — Renal Function Tests
- `Rh / RhD` — Rhesus Blood Group / D Antigen
- `RNA` — Ribonucleic Acid
- `ROTEM` — Rotational Thromboelastometry (Viscoelastic coagulation assay)
- `RUG` — Retrograde Urethrogram (Before Foley if urethral injury suspected)
- `S/F` — SpO2 / FiO2 Ratio (Non-invasive oxygenation surrogate)
- `SpO2` — Peripheral Oxygen Saturation
- `T3` — Triiodothyronine
- `T4` — Thyroxine
- `TBI (idx)` — Toe-Brachial Index (Used when calcified vessels falsely elevate ABPI)
- `TEG` — Thromboelastography (Viscoelastic coagulation assay)
- `TSH` — Thyroid-Stimulating Hormone
- `TVS` — Transvaginal Sonography (Ultrasound)
- `US / USG` — Ultrasound / Ultrasonography
- `V/Q` — Ventilation-Perfusion Scan / Ratio (PE imaging option in pregnancy/CKD)
- `VBG` — Venous Blood Gas
- `WBC` — White Blood Cell count
- `WSC` — Water-Soluble Contrast (Gastrografin challenge in ASBO)
- `α-angle` — Alpha Angle (TEG/ROTEM rate of clot formation / fibrinogen activity)
- `β-hCG` — Beta Human Chorionic Gonadotropin (Pregnancy / ectopic / germ cell tumor marker)

**Surgery**
- `ABHR` — Alcohol-Based Hand Rub (WHO 5 Moments hand hygiene)
- `ASV` — Anti-Snake Venom
- `ATT` — Anti-Tetanus Toxoid (Also Anti-Tubercular Therapy in TB context)
- `B1` — Vitamin B1 (Thiamine; give BEFORE glucose in alcohol withdrawal / Wernicke risk)
- `B12` — Vitamin B12 (Cobalamin)
- `Bi-AV` — Bivalent Antivenom (IASST Guwahati NE pit viper antivenom — preclinical research)
- `BID` — Twice Daily (bis in die)
- `CBD` — Common Bile Duct
- `CCY` — Cholecystectomy
- `CDT` — Catheter-Directed Thrombolysis (Rutherford I/IIa ALI)
- `CHD` — Common Hepatic Duct / Coronary Heart Disease (Context-dependent)
- `CNB` — Core Needle Biopsy (Preferred over FNAC for solid breast masses)
- `CPAP` — Continuous Positive Airway Pressure
- `Cryo` — Cryoprecipitate (Fibrinogen-rich blood product)
- `CSSD` — Central Sterile Supply Department (Hospital sterilization / Spaulding)
- `CVC` — Central Venous Catheter
- `D5` — 5% Dextrose in Water (Pediatric burn maintenance add-on)
- `D5LR` — 5% Dextrose in Lactated Ringer's
- `D5W` — 5% Dextrose in Water
- `DAA` — Direct-Acting Antiviral (Hepatitis C therapy)
- `DDAVP` — Desmopressin (1-deamino-8-D-arginine vasopressin)
- `DOAC` — Direct Oral Anticoagulant (Apixaban, rivaroxaban, dabigatran, etc.)
- `EBL` — Estimated Blood Loss
- `EBSLN` — External Branch of Superior Laryngeal Nerve (Thyroid surgery landmark)
- `EFV` — Efavirenz (HIV antiretroviral)
- `EGD` — Esophagogastroduodenoscopy (Upper GI endoscopy)
- `ENT` — Ear, Nose & Throat (Otorhinolaryngology)
- `ERAS` — Enhanced Recovery After Surgery
- `ERCP` — Endoscopic Retrograde Cholangiopancreatography
- `ETT` — Endotracheal Tube
- `F(ab')2` — Divalent Pepsin-Digested IgG Antibody Fragment (Antivenom: 2 Fab arms, Fc removed)
- `FCR` — Flexor Carpi Radialis (Tendon landmark lateral to radial artery)
- `FFP` — Fresh Frozen Plasma (Universal donor = AB plasma)
- `FNAC` — Fine-Needle Aspiration Cytology
- `GA` — General Anesthesia (or Gestational Age; context-dependent)
- `GFN` — Genitofemoral Nerve (Laparoscopic groin triangle of pain)
- `GLP-1` — Glucagon-Like Peptide-1 Receptor Agonist (Pre-op aspiration / hold review)
- `H2O2` — Hydrogen Peroxide
- `HBIG` — Hepatitis B Immune Globulin (NSI PEP for non-immune staff)
- `HFNO` — High-Flow Nasal Oxygen
- `HS` — At Bedtime (hora somni)
- `I&D` — Incision and Drainage (Rule out pseudoaneurysm first)
- `ICD` — Intercostal Drain (Chest Tube; triangle of safety insertion)
- `ICS` — Intercostal Space (ICD insertion landmark: 4th/5th ICS)
- `ICU` — Intensive Care Unit
- `IFU` — Instructions For Use
- `IM` — Intramuscular
- `ISBAR` — Identify, Situation, Background, Assessment, Recommendation (Clinical handover tool)
- `IV` — Intravenous
- `IVC` — Inferior Vena Cava
- `IVF` — Intravenous Fluid(s) (or In Vitro Fertilization; context-dependent)
- `JR1` — Junior Resident Year 1
- `KCl` — Potassium Chloride (Never give undiluted IV push!)
- `LFCN` — Lateral Femoral Cutaneous Nerve (Laparoscopic groin triangle of pain)
- `LMWH` — Low-Molecular-Weight Heparin (e.g. Enoxaparin)
- `LOS` — Length of Stay
- `LR` — Lactated Ringer's (Ringer's Lactate; balanced crystalloid)
- `LUD` — Left Uterine Displacement (Trauma in pregnancy, ≥20 wk)
- `M6G` — Morphine-6-Glucuronide (Active metabolite — accumulates in renal failure)
- `MBP` — Mechanical Bowel Preparation (ERAS colorectal)
- `MDT` — Multidisciplinary Team
- `MTP` — Massive Transfusion Protocol (or Medical Termination of Pregnancy; context-dependent)
- `MTX` — Methotrexate (Medical ectopic pregnancy option)
- `NaCl` — Sodium Chloride (0.9% NaCl = Normal Saline)
- `NEX` — Nose–Earlobe–Xiphoid (External NG tube length estimate)
- `NG` — Nasogastric (Ryle's Tube)
- `NGT` — Nasogastric Tube
- `NJ` — Nasojejunal Tube (Post-pyloric enteral feeding)
- `NMBA` — Neuromuscular Blocking Agent (e.g. Succinylcholine, rocuronium)
- `NOM` — Non-Operative Management (e.g. Solid organ trauma)
- `NPO` — Nil Per Os (Nothing by Mouth)
- `NS` — Normal Saline (0.9% NaCl)
- `NSAID` — Nonsteroidal Anti-Inflammatory Drug
- `OBG` — Obstetrics & Gynecology
- `OD` — Once Daily (omne in die) — or Right Eye (oculus dexter); context-dependent
- `OPD` — Outpatient Department
- `OR / OT` — Operating Room / Operating Theatre
- `ORS` — Oral Rehydration Solution
- `PCA` — Patient-Controlled Analgesia
- `PCN` — Percutaneous Nephrostomy / Penicillin (Context-dependent)
- `PDS` — Polydioxanone Suture (Absorbable monofilament)
- `PEEP` — Positive End-Expiratory Pressure
- `PEP` — Post-Exposure Prophylaxis (After NSI)
- `PIV` — Peripheral Intravenous Cannula
- `PO` — By Mouth (per os)
- `POD` — Post-Operative Day
- `PPI` — Proton Pump Inhibitor
- `PR` — Per Rectum (or PR Interval on ECG; context-dependent)
- `PRBC` — Packed Red Blood Cells (Universal donor = O−)
- `PRN` — As Needed (pro re nata)
- `PTU` — Propylthiouracil (Thyroid storm antithyroid agent)
- `q4h` — Every 4 Hours
- `q6h` — Every 6 Hours
- `q8h` — Every 8 Hours
- `RBC` — Red Blood Cell(s)
- `RL` — Ringer's Lactate (same as LR)
- `RLN` — Recurrent Laryngeal Nerve (Thyroid surgery landmark)
- `RRT` — Renal Replacement Therapy (Dialysis)
- `RSI` — Rapid Sequence Intubation
- `SBAR` — Situation, Background, Assessment, Recommendation (See ISBAR)
- `SC` — Subcutaneous
- `SGLT2i` — Sodium-Glucose Cotransporter-2 Inhibitor (Pre-op hold for euglycemic DKA risk)
- `SMA` — Superior Mesenteric Artery
- `SMV` — Superior Mesenteric Vein
- `SOAP` — Subjective, Objective, Assessment, Plan (Ward round note format)
- `SOP` — Standard Operating Procedure (Always verify local hospital SOP)
- `SPS` — Sodium Polystyrene Sulfonate (Legacy potassium binder)
- `SSKI` — Saturated Solution of Potassium Iodide (Thyroid storm after PTU/methimazole)
- `TAE` — Transcatheter Arterial Embolization
- `TAPP` — Transabdominal Preperitoneal (Laparoscopic inguinal hernia repair)
- `TDF` — Tenofovir Disoproxil Fumarate (HIV PEP backbone)
- `TDS` — Three Times Daily (ter die sumendus)
- `TEP` — Totally Extraperitoneal (Laparoscopic inguinal hernia repair)
- `TIG` — Tetanus Immune Globulin (Passive immunization for dirty wounds)
- `TLD` — Tenofovir + Lamivudine + Dolutegravir (HIV PEP regimen — India/WHO)
- `TOF` — Train-of-Four (Neuromuscular blockade monitoring)
- `TOFC` — Train-of-Four Count
- `TPN` — Total Parenteral Nutrition
- `TXA` — Tranexamic Acid (Antifibrinolytic — trauma, epistaxis)
- `UFH` — Unfractionated Heparin (Immediate anticoagulation in ALI)
- `USP` — United States Pharmacopeia (Suture sizing: 2-0, 3-0)
- `UWS` — Underwater Seal (One-way chest tube drainage system)

**Guidelines**
- `AABB` — Association for the Advancement of Blood & Biotherapies
- `AAO-HNS` — American Academy of Otolaryngology–Head & Neck Surgery (Epistaxis)
- `ABA` — American Burn Association
- `ABLS` — Advanced Burn Life Support (ABA)
- `ACC` — American College of Cardiology
- `ACG` — American College of Gastroenterology
- `ACOG` — American College of Obstetricians & Gynecologists
- `ACR` — American College of Radiology
- `ACR-NKF` — American College of Radiology / National Kidney Foundation (Contrast safety)
- `AHRQ` — Agency for Healthcare Research and Quality (SBAR tool)
- `AIR` — Appendicitis Inflammatory Response Score
- `AJRCCM` — American Journal of Respiratory and Critical Care Medicine
- `ARR` — Absolute Risk Reduction (NNT = 1 / ARR)
- `ASA` — American Society of Anesthesiologists (Physical status class I–VI)
- `ASHP` — American Society of Health-System Pharmacists (Surgical antibiotic prophylaxis)
- `ASPEN` — American Society for Parenteral and Enteral Nutrition (Refeeding syndrome)
- `ATLS` — Advanced Trauma Life Support (11th Ed., 2025)
- `ATS` — American Thoracic Society
- `AUS` — Atypia of Undetermined Significance (Bethesda 2023 Category III)
- `BISAP` — Bedside Index for Severity in Acute Pancreatitis
- `BTF` — Brain Trauma Foundation (4th Ed. severe TBI)
- `BTS` — British Thoracic Society (2023 pleural disease / ICD)
- `BWPS` — Burch-Wartofsky Point Scale (Thyroid storm)
- `C46-A2` — CLSI C46-A2 Blood Gas Pre-analytical Standard
- `CDC` — Centers for Disease Control & Prevention
- `CER` — Control Event Rate (EBM / NNT)
- `CIWA` — Clinical Institute Withdrawal Assessment (for Alcohol)
- `CLSI` — Clinical & Laboratory Standards Institute (C46-A2 rules)
- `EAU` — European Association of Urology
- `EBM` — Evidence-Based Medicine
- `EER` — Experimental Event Rate (EBM / ARR & NNT)
- `EHS` — European Hernia Society (Groin hernia classification)
- `EPOS` — European Position Paper on Rhinosinusitis and Nasal Polyps
- `ESGE` — European Society of Gastrointestinal Endoscopy
- `ESVS` — European Society for Vascular Surgery (2020 ALI guideline)
- `EUGOGO` — European Group on Graves' Orbitopathy
- `FDA` — U.S. Food and Drug Administration
- `FLUS` — Follicular Lesion of Undetermined Significance (legacy; merged into AUS in Bethesda 2023)
- `GBS` — Glasgow-Blatchford Score (or Guillain-Barré Syndrome; context-dependent)
- `IDSA` — Infectious Diseases Society of America
- `ILCOR` — International Liaison Committee on Resuscitation
- `ISBT` — International Society of Blood Transfusion
- `ISO` — International Organization for Standardization (IV cannula sizing/color)
- `KDIGO` — Kidney Disease: Improving Global Outcomes (AKI staging)
- `LEMON` — Look, Evaluate 3-3-2, Mallampati, Obstruction, Neck mobility
- `MANTRELS` — Migration, Anorexia, Nausea, Tenderness, Rebound, Elevation of temp, Leukocytosis, Shift left (Alvarado)
- `MELD` — Model for End-Stage Liver Disease
- `MHRA` — Medicines and Healthcare products Regulatory Agency (UK)
- `NASPGHAN` — North American Society for Pediatric Gastroenterology, Hepatology & Nutrition (Button battery/FB)
- `NHS` — National Health Service (UK)
- `NICE` — National Institute for Health & Care Excellence (NG12 cancer referral)
- `NKF` — National Kidney Foundation
- `NNT` — Number Needed to Treat (1 / ARR)
- `NPSA` — National Patient Safety Agency (UK; NG confirmation alerts)
- `NPV` — Negative Predictive Value (TN / (TN + FN))
- `OSCE` — Objective Structured Clinical Examination
- `PERC` — Pulmonary Embolism Rule-Out Criteria
- `PPV` — Positive Predictive Value (TP / (TP + FP))
- `RCRI` — Revised Cardiac Risk Index (Peri-op cardiac risk)
- `ROM` — Risk of Malignancy (Bethesda thyroid)
- `RRR` — Relative Risk Reduction
- `SCCM` — Society of Critical Care Medicine
- `SCORTEN` — SCORe of Toxic Epidermal Necrosis (SJS/TEN mortality)
- `SIPA` — Shock Index, Pediatric Age-Adjusted
- `SOFA` — Sequential Organ Failure Assessment (Sepsis-3)
- `SPIKES` — Setting, Perception, Invitation, Knowledge, Emotions, Strategy/Summary
- `SRB` — SRB's Manual of Surgery (Standard Indian surgery textbook)
- `SSC` — Surviving Sepsis Campaign
- `TBSRTC` — The Bethesda System for Reporting Thyroid Cytopathology (3rd Ed., 2023)
- `TG18` — Tokyo Guidelines 2018 (Cholecystitis & cholangitis)
- `TNM` — Tumor, Node, Metastasis (Cancer staging)
- `TWIST` — Testicular Workup for Ischemia & Suspected Torsion (Score 0–7)
- `UKKA` — UK Kidney Association (Hyperkalemia guideline)
- `ULBT` — Upper Lip Bite Test (Airway prediction)
- `WHO` — World Health Organization
- `WJES` — World Journal of Emergency Surgery
- `WSES` — World Society of Emergency Surgery

**Law/Regional**
- `AIIMS` — All India Institute of Medical Sciences
- `AS` — Assam (State filter tag)
- `BMW` — Biomedical Waste (Color-coded segregation rules)
- `BNS` — Bharatiya Nyaya Sanhita (2023; replaces IPC — e.g. BNS Sec 30 = IPC Sec 92)
- `BNSS` — Bharatiya Nagarik Suraksha Sanhita (2023; replaces CrPC)
- `BR` — Bihar (State filter tag)
- `BSA` — Bharatiya Sakshya Adhiniyam (2023; replaces IEA — e.g. BSA Sec 26(a) = IEA Sec 32(1))
- `CBMWTF` — Common Bio-Medical Waste Treatment Facility (India BMW disposal)
- `CG` — Chhattisgarh (State filter tag)
- `CPCB` — Central Pollution Control Board (India BMW rules oversight)
- `CrPC` — Code of Criminal Procedure (legacy; replaced by BNSS 2023)
- `DOB` — Date of Birth (Patient identifier)
- `FIR` — First Information Report (Never delay resuscitation for FIR)
- `FMT` — Forensic Medicine & Toxicology
- `IASST` — Institute of Advanced Study in Science and Technology (Guwahati, Assam)
- `IEA` — Indian Evidence Act (legacy; replaced by BSA 2023)
- `ILBS` — Institute of Liver and Biliary Sciences (New Delhi)
- `IPC` — Indian Penal Code (legacy; replaced by BNS 2023; also Infection Prev & Control in PSM)
- `JH` — Jharkhand (State filter tag)
- `LAMA` — Leave Against Medical Advice (Document informed refusal carefully)
- `LMIC` — Low- and Middle-Income Countries
- `MCCD` — Medical Certificate of Cause of Death (Form 4 hospital / Form 4A home)
- `MLC` — Medico-Legal Case
- `MoHFW` — Ministry of Health & Family Welfare (India)
- `NACO` — National AIDS Control Organisation (India HIV PEP)
- `NAP-SE` — National Action Plan for Prevention and Control of Snakebite Envenoming (India; Helpline 15400)
- `NCVBDC` — National Center for Vector Borne Diseases Control (India malaria/JE/Kala-azar)
- `NE` — Northeast India (Regional pit viper / Assam belt)
- `NSCAEM` — National Sickle Cell Anaemia Elimination Mission (Screening card check)
- `ORGI` — Office of the Registrar General of India (Oversees MCCD / CRS)
- `POCSO` — Protection of Children from Sexual Offences Act (2012; mandatory reporting)
- `PSM` — Preventive & Social Medicine (Community Medicine)
- `RBD` — Registration of Births and Deaths Act (1969; Sec 10 mandates MCCD)
- `RMP` — Registered Medical Practitioner
- `RTA` — Road Traffic Accident (or Renal Tubular Acidosis; context-dependent)
- `SPCB` — State Pollution Control Board (India)
- `STG` — Standard Treatment Guidelines
- `UP` — Uttar Pradesh (State filter tag)
- `WB` — West Bengal (State filter tag)
"""

# Extra Surgery Quest terms added for our new modules, spotters, instruments & videos
EXTRA_NEW_GAME: list[tuple[str, str, str, str]] = [
    ("AAA", "Abdominal Aortic Aneurysm", "Clinical", "Repair threshold ≥5.5 cm men / ≥5.0 cm women"),
    ("AVF", "Arteriovenous Fistula", "Surgery", "Never take BP or insert IV on a dialysis fistula limb"),
    ("BCS", "Breast-Conserving Surgery", "Surgery", "Negative margin = 'no ink on tumor'; requires adjuvant RT"),
    ("BI-RADS", "Breast Imaging Reporting and Data System", "Labs/Rad", "Categories 0–6 guiding biopsy vs surveillance"),
    ("CAT", "Combat Application Tourniquet", "Surgery", "Apply 5–8 cm proximal to arterial bleed; record time"),
    ("CEAP", "Clinical, Etiological, Anatomical, Pathophysiological", "Guidelines", "Chronic venous disease grading (C0–C6)"),
    ("CRC", "Colorectal Cancer", "Clinical", "Harvest ≥12 lymph nodes for accurate N staging"),
    ("CRM", "Circumferential Resection Margin", "Labs/Rad", "Rectal cancer TME prognostic margin (≤1 mm = positive)"),
    ("CVI", "Chronic Venous Insufficiency", "Clinical", "Check ABPI ≥0.8 before full 40 mmHg compression"),
    ("D2", "D2 Lymphadenectomy", "Surgery", "Standard nodal dissection for curable gastric cancer"),
    ("DRE", "Digital Rectal Examination", "Clinical", "Always precede anoscope/proctoscope insertion"),
    ("EUS", "Endoscopic Ultrasound", "Labs/Rad", "Best T/N staging for esophageal and rectal tumors"),
    ("EVAR", "Endovascular Aneurysm Repair", "Surgery", "Minimally invasive stent-graft repair for AAA"),
    ("EVL", "Endoscopic Variceal Ligation", "Surgery", "First-line banding for bleeding esophageal varices"),
    ("FOOSH", "Fall On Outstretched Hand", "Clinical", "Classic mechanism for Colles' & scaphoid fractures"),
    ("GERD", "Gastroesophageal Reflux Disease", "Clinical", ""),
    ("GOO", "Gastric Outlet Obstruction", "Clinical", "HypoCl, hypoK metabolic alkalosis + paradoxical aciduria"),
    ("HPB", "Hepatopancreatobiliary", "Surgery", ""),
    ("HRM", "High-Resolution Esophageal Manometry", "Labs/Rad", "Gold standard diagnostic test for achalasia"),
    ("IBD", "Inflammatory Bowel Disease", "Clinical", "Ulcerative colitis vs Crohn's disease"),
    ("IPAA", "Ileal Pouch–Anal Anastomosis", "Surgery", "Curative reconstructive surgery for ulcerative colitis"),
    ("JP", "Jackson-Pratt Closed-Suction Drain", "Surgery", "Compress bulb to keep active negative pressure"),
    ("LMA", "Laryngeal Mask Airway", "Surgery", "Supraglottic rescue device; incomplete aspiration seal"),
    ("MRM", "Modified Radical Mastectomy", "Surgery", "Removes breast + NAC + level I–II nodes; spares pec major"),
    ("NCCT", "Non-Contrast Computed Tomography", "Labs/Rad", "First-line imaging in acute head trauma / renal stone"),
    ("NEC", "Necrotizing Enterocolitis", "Clinical", "Pediatric emergency; pneumoperitoneum = absolute OR indication"),
    ("NMSC", "Non-Melanoma Skin Cancer", "Clinical", "Basal cell carcinoma & squamous cell carcinoma"),
    ("NPA", "Nasopharyngeal Airway", "Surgery", "Avoid in suspected base-of-skull fracture"),
    ("OPA", "Oropharyngeal (Guedel) Airway", "Surgery", "Unconscious patients lacking a gag reflex only"),
    ("PUD", "Peptic Ulcer Disease", "Clinical", "Anterior duodenal ulcer perforates; posterior bleeds (GDA)"),
    ("RAI", "Radioactive Iodine (I-131)", "Surgery", "Can worsen Graves' orbitopathy; used post-op in DTC"),
    ("SAAG", "Serum-Ascites Albumin Gradient", "Labs/Rad", "≥1.1 g/dL indicates portal hypertension"),
    ("SLNB", "Sentinel Lymph Node Biopsy", "Surgery", "Axillary staging in clinically node-negative breast cancer"),
    ("SVT", "Supraventricular Tachycardia", "Clinical", "Stable: Modified Valsalva → rapid-push Adenosine"),
    ("TME", "Total Mesorectal Excision", "Surgery", "Sharp dissection in Heald's 'holy plane' for rectal cancer"),
    ("UC", "Ulcerative Colitis", "Clinical", "Continuous rectal-origin mucosal disease; cured by surgery"),
    ("WPW", "Wolff-Parkinson-White Syndrome", "Clinical", "Pre-excited AFib (FBI) → NO AV nodal blockers! Cardiovert!"),
    # --- Additional abbreviations scanned directly from new Surgery Quest modules, spotters, instruments & videos ---
    ("ACLS", "Advanced Cardiovascular Life Support", "Guidelines", "AHA cardiac arrest & arrhythmia algorithms"),
    ("BiPAP", "Bilevel Positive Airway Pressure", "Surgery", "Non-invasive ventilation delivering IPAP/EPAP"),
    ("CD15", "Cluster of Differentiation 15", "Labs/Rad", "IHC marker positive on Hodgkin Reed-Sternberg cells"),
    ("CD30", "Cluster of Differentiation 30", "Labs/Rad", "IHC marker positive on Hodgkin Reed-Sternberg cells"),
    ("cmH2O", "Centimeters of Water", "Labs/Rad", "Ventilator plateau pressure unit (ARDS target <30 cmH2O)"),
    ("COAG", "Coagulation Mode (Electrosurgery)", "Surgery", "Blue Bovie button: interrupted high-voltage hemostasis"),
    ("CPSA", "Clinical and Professional Skills Assessment", "Guidelines", "UKMLA clinical OSCE exam component"),
    ("CUT", "Cutting Mode (Electrosurgery)", "Surgery", "Yellow Bovie button: continuous low-voltage cutting"),
    ("CVP", "Central Venous Pressure", "Labs/Rad", "Right atrial pressure estimate via central venous catheter"),
    ("DEC", "Diethylcarbamazine", "Surgery", "Antifilarial therapy for endemic lymphatic filariasis"),
    ("dL", "Deciliter", "Labs/Rad", "100 mL; e.g., g/dL, mg/dL, SAAG ≥1.1 g/dL"),
    ("DTC", "Differentiated Thyroid Cancer", "Clinical", "Papillary & follicular thyroid carcinomas"),
    ("EtCO2", "End-Tidal Carbon Dioxide", "Labs/Rad", "Waveform capnography confirms endotracheal tube placement"),
    ("FBI", "Fast, Broad, Irregular", "Clinical", "WPW + atrial fibrillation ECG pattern — avoid AV nodal blockers!"),
    ("FISH", "Fluorescence In Situ Hybridization", "Labs/Rad", "Confirms HER2 amplification when IHC is equivocal (2+)"),
    ("FTC", "Follicular Thyroid Carcinoma", "Clinical", "Hematogenous spread; cannot exclude from adenoma on FNAC alone"),
    ("GB", "Gallbladder", "Clinical", "Critical view of safety dissects lower 1/3 GB off cystic plate"),
    ("GDA", "Gastroduodenal Artery", "Clinical", "Posterior duodenal ulcer erosion → massive upper GI bleed"),
    ("GEJ", "Gastroesophageal Junction", "Clinical", "Endoscopy rules out pseudoachalasia / GEJ malignancy"),
    ("HbA1c", "Glycated Hemoglobin", "Labs/Rad", "3-month average glycemic control marker; pre-op optimization"),
    ("HCl", "Hydrochloric Acid", "Labs/Rad", "Lost in GOO vomiting → hypochloremic metabolic alkalosis"),
    ("HF", "Heart Failure", "Clinical", "Red flag in unstable bradycardia / fluid overload"),
    ("HSV-1", "Herpes Simplex Virus Type 1", "Clinical", "Common cause of painful mucocutaneous ulcers"),
    ("HTN", "Hypertension", "Clinical", "Chronic elevated blood pressure"),
    ("IC", "Ileocecal", "Clinical", "Meckel's diverticulum sits ~2 ft proximal to the IC valve"),
    ("IGF-1R", "Insulin-Like Growth Factor 1 Receptor", "Labs/Rad", "Co-activated orbital receptor in Graves' orbitopathy"),
    ("IHC", "Immunohistochemistry", "Labs/Rad", "ER/PR/HER2 & lymphoma marker staining on biopsy"),
    ("IJV", "Internal Jugular Vein", "Clinical", "Preferred USG-guided central venous catheterization site"),
    ("INSEMA", "Intergroup-Sentinel-Mamma Trial", "Guidelines", "Evaluated omitting SLNB in selected small cN0 breast cancers"),
    ("IO", "Intraosseous", "Surgery", "Rapid rescue vascular access in shock when PIV access fails"),
    ("IRP", "Integrated Relaxation Pressure", "Labs/Rad", "HRM metric; elevated in achalasia"),
    ("LH", "Luteinizing Hormone", "Labs/Rad", "Pituitary gonadotropin; gynecomastia/endocrine workup"),
    ("LLQ", "Left Lower Quadrant", "Clinical", "Classic sigmoid diverticulitis tenderness site"),
    ("MEN2", "Multiple Endocrine Neoplasia Type 2", "Clinical", "RET mutation; exclude pheochromocytoma before MTC surgery"),
    ("MgSO4", "Magnesium Sulfate", "Surgery", "First-line for torsades de pointes (2 g IV) & eclampsia"),
    ("MTC", "Medullary Thyroid Carcinoma", "Clinical", "Parafollicular C-cells; calcitonin & RET mutation screening"),
    ("NAC", "Nipple-Areola Complex", "Surgery", "Breast surgical landmark removed in MRM"),
    ("NCCN", "National Comprehensive Cancer Network", "Guidelines", "Widely used oncology staging & treatment guidelines"),
    ("NEJM", "New England Journal of Medicine", "Guidelines", "Peer-reviewed medical journal & procedural video series"),
    ("NIV", "Non-Invasive Ventilation", "Surgery", "CPAP / BiPAP respiratory support without intubation"),
    ("PET-CT", "Positron Emission Tomography–CT", "Labs/Rad", "Oncology staging, metabolic activity & occult metastasis check"),
    ("PLAB", "Professional and Linguistic Assessments Board", "Guidelines", "UK GMC licensing clinical exam (OSCE = PLAB 2)"),
    ("PTC", "Papillary Thyroid Carcinoma", "Clinical", "Most common thyroid cancer; lymphatic spread; psammoma bodies"),
    ("PTHrP", "Parathyroid Hormone-Related Peptide", "Labs/Rad", "Drives humoral hypercalcemia of malignancy"),
    ("PVC", "Polyvinyl Chloride", "Surgery", "Standard flexible tubing material (e.g., ETT)"),
    ("RET", "Rearranged During Transfection Proto-Oncogene", "Labs/Rad", "Germline mutation driving MEN2 & medullary thyroid cancer"),
    ("RT", "Radiotherapy", "Surgery", "Adjuvant radiation after BCS; verify oncology MDT plan"),
    ("SAGES", "Society of American Gastrointestinal and Endoscopic Surgeons", "Guidelines", "Minimally invasive surgery guidelines & video library"),
    ("SAH", "Subarachnoid Hemorrhage", "Clinical", "Non-contrast CT ± LP; exclude ruptured aneurysm"),
    ("SCM", "Sternocleidomastoid", "Clinical", "Neck triangle & branchial cyst/sinus landmark"),
    ("SCOOP", "Skin, Cut, Open, Open, Pack", "Surgery", "Bedside post-thyroidectomy expanding hematoma evacuation steps"),
    ("ScvO2", "Central Venous Oxygen Saturation", "Labs/Rad", "Oxygen delivery/extraction surrogate in shock via CVC"),
    ("SGA", "Supraglottic Airway", "Surgery", "e.g., LMA / i-gel; rescue airway above the vocal cords"),
    ("SVC", "Superior Vena Cava", "Clinical", "Distal SVC / cavoatrial junction is target CVC tip position"),
    ("taTME", "Transanal Total Mesorectal Excision", "Surgery", "Minimally invasive approach for low rectal cancer"),
    ("TI-RADS", "Thyroid Imaging Reporting and Data System", "Guidelines", "ACR ultrasound risk stratification for thyroid nodules"),
    ("TNBC", "Triple-Negative Breast Cancer", "Clinical", "ER− / PR− / HER2−; neoadjuvant chemo preferred for cT2+"),
    ("TSH-R", "Thyroid-Stimulating Hormone Receptor", "Labs/Rad", "Autoantibody target in Graves' disease & orbitopathy"),
    ("UKMLA", "UK Medical Licensing Assessment", "Guidelines", "UK national medical exam (includes CPSA OSCEs)"),
    ("VAN", "Vein, Artery, Nerve", "Surgery", "Subcostal groove order — hug superior border of lower rib"),
    ("VL", "Video Laryngoscopy", "Surgery", "Camera-assisted endotracheal intubation"),
    ("VT", "Ventricular Tachycardia", "Clinical", "Shockable if pulseless; torsades = polymorphic VT + long QT"),
    # --- Additional abbreviations added from deep Indian JR1 clinical proofreads (fbb5bea + 0cad253) ---
    ("4F-PCC", "4-Factor Prothrombin Complex Concentrate", "Surgery", "Preferred rapid warfarin reversal alongside IV vitamin K"),
    ("AAL", "Anterior Axillary Line", "Clinical", "ECG precordial lead V5 landmark (5th ICS, level with V4)"),
    ("ABI", "Ankle-Brachial Index", "Labs/Rad", "Same as ABPI; >1.3–1.4 suggests calcified vessels in DM/CKD"),
    ("ACIP", "Advisory Committee on Immunization Practices", "Guidelines", "CDC immunization schedule committee"),
    ("ASIS", "Anterior Superior Iliac Spine", "Clinical", "Ventrogluteal IM injection & inguinal ligament landmark"),
    ("BT", "Blood Transfusion", "Surgery", "Dedicated filtered Y-set primed only with 0.9% NS"),
    ("CCCR", "Calcium-to-Creatinine Clearance Ratio", "Labs/Rad", "<0.01 suggests FHH rather than primary hyperparathyroidism"),
    ("CLTI", "Chronic Limb-Threatening Ischemia", "Clinical", "ABPI <0.4–0.5 / rest pain / gangrene — urgent vascular consult"),
    ("CO", "Carbon Monoxide", "Clinical", "Standard SpO2 is falsely normal — check COHb & give 100% O2"),
    ("COHb", "Carboxyhemoglobin", "Labs/Rad", "Co-oximetry marker for CO poisoning in smoke inhalation"),
    ("EtO", "Ethylene Oxide", "Surgery", "Low-temperature gas sterilization for heat-sensitive scopes"),
    ("FHH", "Familial Hypocalciuric Hypercalcemia", "Clinical", "Benign calcium-sensing defect; exclude before parathyroidectomy"),
    ("FTS", "Filariasis Test Strip", "Labs/Rad", "Rapid antigen test used with night blood smear (NCVBDC)"),
    ("H2RA", "Histamine-2 Receptor Antagonist", "Surgery", "Acid-suppressing drug; can raise gastric aspirate pH >5.5"),
    ("HELLP", "Hemolysis, Elevated Liver enzymes, Low Platelets", "Clinical", "Severe pregnancy/OBG complication requiring urgent delivery"),
    ("ICH", "Intracerebral Hemorrhage", "Clinical", "Acute parenchymal bleed; urgent BP & reversal management"),
    ("IHD", "Ischemic Heart Disease", "Clinical", "Individualize transfusion threshold in active bleed/ACS"),
    ("ISH", "In Situ Hybridization", "Labs/Rad", "Reflex test (e.g., FISH) when breast HER2 IHC is equivocal (2+)"),
    ("Ki-67", "Proliferation Index Marker Ki-67", "Labs/Rad", "Higher index helps distinguish Luminal B from Luminal A breast cancer"),
    ("LES", "Lower Esophageal Sphincter", "Clinical", "Fails to relax in achalasia (elevated IRP on HRM)"),
    ("MAL", "Mid-Axillary Line", "Clinical", "ECG V6 & ICD triangle-of-safety landmark"),
    ("MCL", "Mid-Clavicular Line", "Clinical", "ECG lead V4 landmark (5th ICS)"),
    ("MDA", "Mass Drug Administration", "Guidelines", "NCVBDC annual filariasis elimination program (DEC + albendazole)"),
    ("MEN", "Multiple Endocrine Neoplasia", "Clinical", "Hereditary endocrine tumor syndromes (MEN 1 / MEN 2A / 2B)"),
    ("PAIR", "Puncture, Aspiration, Injection, Re-aspiration", "Surgery", "Minimally invasive liver hydatid cyst treatment (avoid if cystobiliary fistula)"),
    ("PBD", "Preoperative Biliary Drainage", "Surgery", "Routine PBD for bilirubin <14.6 mg/dL raises complications (van der Gaag 2010)"),
    ("PCC", "Prothrombin Complex Concentrate", "Surgery", "Rapid clotting factor replacement for warfarin reversal (see 4F-PCC)"),
    ("POEM", "Peroral Endoscopic Myotomy", "Surgery", "Endoscopic treatment option for achalasia"),
    ("RIG", "Rabies Immunoglobulin", "Surgery", "Passive immunization for Category III animal bites alongside vaccine"),
    ("TED", "Thyroid Eye Disease", "Clinical", "Graves' ophthalmopathy — avoid RAI in moderate-to-severe active disease"),
    ("TEF", "Tracheoesophageal Fistula", "Clinical", "Avoid hyperosmolar Gastrografin swallow if high aspiration/TEF risk"),
    ("TIF", "Tracheoinnominate Fistula", "Clinical", "Sentinel bleed post-tracheostomy; hyperinflate cuff & emergent OR"),
    ("WLE", "Wide Local Excision", "Surgery", "Definitive melanoma/sarcoma resection with Breslow-guided margins"),
    # --- Additional abbreviations added for General Principles of Surgery (A–Z Master Pack) ---
    ("ATG", "Antithymocyte Globulin", "Surgery", "Induction / steroid-resistant acute transplant rejection therapy"),
    ("BMR", "Basal Metabolic Rate", "Labs/Rad", "Drops in Cuthbertson Ebb phase; spikes in Catabolic Flow phase"),
    ("CNI", "Calcineurin Inhibitor", "Surgery", "Tacrolimus / cyclosporine — nephrotoxicity, tremor, HTN, ↑K+"),
    ("FRIEND", "Foreign Body, Radiation, Infection, Epithelialization, Neoplasia, Distal Obstruction", "Guidelines", "Classic mnemonic for why a surgical fistula fails to heal"),
    ("FTSG", "Full-Thickness Skin Graft (Wolfe)", "Surgery", "Entire dermis; more primary & less secondary contraction; best cosmesis"),
    ("FUSE", "Fundamental Use of Surgical Energy", "Guidelines", "SAGES electrosurgery & energy-device safety program"),
    ("HLA", "Human Leukocyte Antigen", "Labs/Rad", "MHC tissue-typing match key to preventing transplant rejection"),
    ("MMF", "Mycophenolate Mofetil", "Surgery", "Transplant antimetabolite; GI upset, leukopenia, strongly teratogenic"),
    ("PCM", "Paracetamol (Acetaminophen)", "Surgery", "WHO Step 1 non-opioid analgesic"),
    ("QoL", "Quality of Life", "Clinical", "Core endpoint of palliative surgical & medical care"),
    ("R0/R1/R2", "Resection Margin Classification", "Labs/Rad", "R0 = clear · R1 = microscopic residual · R2 = gross residual tumor"),
    ("SNAP", "Sepsis, Nutrition, Anatomy, Procedure", "Guidelines", "Structured enterocutaneous fistula management sequence"),
    ("STSG", "Split-Thickness Skin Graft (Thiersch)", "Surgery", "Partial dermis; donor re-epithelializes; MORE secondary contraction"),
    ("TNF-α", "Tumor Necrosis Factor Alpha", "Labs/Rad", "Pro-inflammatory cytokine driving injury/sepsis response"),
    ("DIEP", "Deep Inferior Epigastric Perforator Flap", "Surgery", "Autologous breast reconstruction free flap sparing rectus muscle"),
    ("LD", "Latissimus Dorsi Flap", "Surgery", "Pedicled workhorse flap for chest-wall / breast reconstruction"),
    ("PMMC", "Pectoralis Major Myocutaneous Flap", "Surgery", "Workhorse pedicled flap for head & neck reconstruction in India"),
    ("THOA", "Transplantation of Human Organs and Tissues Act (1994)", "Law/Regional", "India legal framework governing brain-stem death certification & organ donation"),
]

# Parse RAW_TEXT
parsed: dict[str, list[str]] = {}
cur_cat = "Clinical"
for line in RAW_TEXT.splitlines():
    s = line.strip()
    if s.startswith("**") and s.endswith("**"):
        cur_cat = s.strip("*").strip()
        continue
    m = re.match(r"^- `([^`]+)`\s+—\s+(.+)$", s)
    if not m:
        continue
    code = m.group(1).strip()
    rest = m.group(2).strip()
    # Extract trailing parenthetical note if present
    note = ""
    full = rest
    pm = re.match(r"^(.*?)\s*\(([^()]*)\)\s*$", rest)
    if pm and pm.group(1).strip():
        full = pm.group(1).strip()
        note = pm.group(2).strip()
    key = code.lower()
    if key not in parsed:
        parsed[key] = [code, full, cur_cat, note]

# Merge extra new-game terms (zero duplicates!)
added_new = 0
for code, full, cat, note in EXTRA_NEW_GAME:
    key = code.lower()
    if key not in parsed:
        parsed[key] = [code, full, cat, note]
        added_new += 1

# Merge any remaining unique entries from previous abbreviations.json
for e in existing_entries:
    if len(e) < 2:
        continue
    code, full = str(e[0]).strip(), str(e[1]).strip()
    cat = str(e[2]).strip() if len(e) > 2 else "Clinical"
    note = str(e[3]).strip() if len(e) > 3 else ""
    if cat not in ("Clinical", "Labs/Rad", "Surgery", "Guidelines", "Law/Regional"):
        cat = "Surgery" if any(k in cat for k in ("Procedure", "Anatomy", "OT", "Breast", "Endocrine", "GI")) else "Guidelines" if "Guideline" in cat else "Law/Regional" if "Law" in cat else "Labs/Rad" if "Imaging" in cat else "Clinical"
    key = code.lower()
    if key not in parsed:
        parsed[key] = [code, full, cat, note]

# Sort alphabetically by code (case-insensitive)
final_list = sorted(parsed.values(), key=lambda x: x[0].lower())

# Sanity check: zero duplicate keys!
keys = [x[0].lower() for x in final_list]
assert len(keys) == len(set(keys)), "Duplicate abbreviation keys detected!"

EXISTING_PATH.write_text(json.dumps(final_list, indent=2, ensure_ascii=False), encoding="utf-8")
from collections import Counter
cats = Counter(x[2] for x in final_list)
print(f"[OK] Wrote {len(final_list)} unique 4-tuple abbreviations -> {EXISTING_PATH}")
print(f"     Added {added_new} new-game surgery terms | Breakdown: {dict(cats)}")
