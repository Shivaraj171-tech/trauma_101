# 7. Imaging beyond FAST, and injury grading

*Handbook chapter 7. CT and other imaging, how solid organ injuries are graded, and what the grades mean for management. Useful for defining reference standards and labels.*

---

## 7.1 Imaging options in the trauma pathway

| Modality | Strengths | Weaknesses | Typical role |
|---|---|---|---|
| **eFAST** | Bedside, seconds–minutes, repeatable, no radiation | Operator-dependent; free fluid only; poor for retroperitoneum and organ injury | Primary survey adjunct; triage of unstable patients |
| **Chest X-ray (supine)** | Fast, bedside | Misses ~half of pneumothoraces; small hemothorax | Primary survey adjunct |
| **Pelvic X-ray** | Fast, shows unstable pelvic fractures | Limited detail | Primary survey adjunct in blunt trauma (sometimes omitted if CT is immediate) |
| **CT with IV contrast (often whole-body "pan-scan")** | Reference standard for most injuries; shows active bleeding | Needs the patient to be stable enough to travel; radiation; contrast | Stable or responding patients; European guideline recommends early contrast-enhanced whole-body CT (Rec. 8, Grade 1B) |
| **Angiography** | Diagnostic and therapeutic (embolisation) | Invasive, needs IR team | Active arterial bleeding |
| **CEUS** | Shows organ injury and active bleeding without radiation | Not standard everywhere; operator-dependent | Stable patients, children, follow-up in some centres |
| **DPL (diagnostic peritoneal lavage)** | Very sensitive for intraperitoneal blood | Invasive; largely replaced by FAST and CT | Rarely, where FAST/CT unavailable |

European guideline 2023 CT triggers listed in its Table 3 include SBP < 100 mmHg, estimated external blood loss ≥ 500 mL and GCS ≤ 13 (among others).

## 7.2 CT findings you will hear

| Term | Meaning |
|---|---|
| **Hemoperitoneum** | Blood in the peritoneal cavity; CT density helps (fresh blood ~30–45 HU, clotted ~45–70 HU ⚠ verify) |
| **Sentinel clot** | Highest-density clot is next to the bleeding organ — points to the source |
| **Active extravasation / "contrast blush"** | Contrast leaking out of a vessel in the arterial phase and enlarging in later phases → active bleeding |
| **Pseudoaneurysm** | Contained arterial injury; appears as a contrast pool that does not grow between phases; can rupture later |
| **AV fistula** | Abnormal artery–vein communication |
| **Laceration / hematoma / devascularisation** | Grading elements (below) |
| Multiphase CT | Arterial + portal venous (± delayed) phases; the AAST recommends dual arterial/portal venous imaging to evaluate vascular injury |

## 7.3 AAST Organ Injury Scale (2018 revision): spleen, liver, kidney

The **American Association for the Surgery of Trauma (AAST) Organ Injury Scale** is the most widely used system. The 2018 update (Kozar et al., J Trauma Acute Care Surg 2018) added **vascular injury** (pseudoaneurysm, AV fistula) and **active bleeding** to the imaging criteria and defined three criteria sets — **imaging, operative and pathologic** — with the **highest grade** applying. **Advance one grade for multiple injuries, up to grade III.**

> The tables below are summaries of the imaging criteria. ⚠ verify every cell against the original 2018 paper before using them as study labels.

### Spleen

| Grade | Imaging criteria (summary) |
|---|---|
| I | Subcapsular hematoma < 10% surface area; laceration < 1 cm depth; capsular tear |
| II | Subcapsular hematoma 10–50% surface area; intraparenchymal hematoma < 5 cm; laceration 1–3 cm depth |
| III | Subcapsular hematoma > 50% surface area; ruptured subcapsular or intraparenchymal hematoma ≥ 5 cm; laceration > 3 cm depth |
| IV | Any injury with **splenic vascular injury or active bleeding confined within the splenic capsule**; laceration involving segmental or hilar vessels producing > 25% devascularisation |
| V | **Shattered spleen**; any injury with splenic vascular injury with **active bleeding extending beyond the spleen into the peritoneum** |

### Liver

| Grade | Imaging criteria (summary) |
|---|---|
| I | Subcapsular hematoma < 10% surface area; capsular tear / laceration < 1 cm depth |
| II | Subcapsular hematoma 10–50% surface area; intraparenchymal hematoma < 10 cm; laceration 1–3 cm depth, ≤ 10 cm length |
| III | Subcapsular hematoma > 50%; ruptured hematoma; intraparenchymal hematoma > 10 cm; laceration > 3 cm depth; **any injury with liver vascular injury or active bleeding contained within the liver parenchyma** |
| IV | Parenchymal disruption involving 25–75% of a hepatic lobe; **active bleeding extending beyond the liver into the peritoneum** |
| V | Parenchymal disruption > 75% of a hepatic lobe; juxtahepatic venous injury (retrohepatic IVC, central major hepatic veins) |

### Kidney

| Grade | Imaging criteria (summary) |
|---|---|
| I | Subcapsular hematoma and/or contusion without laceration |
| II | Perirenal hematoma confined to Gerota fascia; laceration ≤ 1 cm depth without urinary extravasation |
| III | Laceration > 1 cm without collecting system rupture or urinary extravasation; any injury with renal vascular injury or active bleeding contained within Gerota fascia |
| IV | Laceration into the collecting system with urinary extravasation; renal pelvis laceration or ureteropelvic disruption; segmental renal artery or vein injury; active bleeding beyond Gerota fascia; segmental or complete infarction from vessel thrombosis without active bleeding |
| V | Main renal artery or vein laceration or avulsion of the hilum; devascularised kidney with active bleeding; shattered kidney with loss of identifiable parenchymal anatomy |

Structured versions: [`data/aast_ois_2018.csv`](../data/aast_ois_2018.csv).

### Why grades matter

- Higher grade → higher risk of NOM failure and of needing embolisation or surgery.
- **Grade is not the whole story**: management depends mostly on **hemodynamic status** and **active bleeding**, not grade alone. A stable grade IV spleen may be observed (often with embolisation); an unstable grade II with other injuries may go to theatre.
- For AI work, grade from CT is a possible **secondary label**, but the primary clinical question (needs intervention or not) is better captured by outcome labels.

## 7.4 Pelvic fractures (overview)

| Pattern (Young–Burgess, simplified) | Mechanism | Bleeding risk |
|---|---|---|
| Anteroposterior compression (APC, "open book") | Front impact; pelvis springs open | High in APC II–III (pelvic volume increases, venous plexus torn) |
| Lateral compression (LC) | Side impact | Variable; often lower, LC III higher |
| Vertical shear (VS) | Fall from height onto legs | High |
| Combined | | |

The **WSES** and other classifications combine anatomy with hemodynamics ⚠ verify. Key facts for the project: pelvic bleeding is **retroperitoneal** (FAST cannot see it), is mainly **venous or from bone surfaces** (about 80–90% in reviews; arterial bleeding is more common in patients who stay unstable), and is treated with binder, packing, external fixation and angioembolisation for arterial sources.

## 7.5 Other injuries FAST misses

| Injury | Why missed | How found |
|---|---|---|
| Hollow viscus (bowel) injury | Little blood early; leakage of contents causes peritonitis later | CT signs (free air, bowel wall thickening, mesenteric stranding, free fluid without solid organ injury), serial examination |
| Diaphragm rupture | Subtle | CT, laparoscopy |
| Pancreatic injury | Retroperitoneal; CT can look normal early | Repeat CT, amylase/lipase trend, MRCP |
| Renal injury | Retroperitoneal | CT with delayed phase |
| Aortic injury | Mediastinum | CT angiography |

## 7.6 Labels for AI: what to choose

| Label | Pros | Cons |
|---|---|---|
| Expert-read presence of fluid per window | Directly matches the image; per-window granularity | Expert reads are imperfect (inter-rater variability) |
| CT hemoperitoneum | Better reference for fluid presence | CT not done in unstable patients (verification bias); time gap between scans |
| Operative findings | Definitive | Only for operated patients |
| Clinically significant hemorrhage (transfusion ≥ N units, intervention) | Clinically meaningful | Not visible in the image directly; depends on practice |
| AAST grade | Granular | Needs CT; not what FAST sees |

A composite reference standard, defined before data collection, is the usual answer (see [`project/03-data-plan.md`](../project/03-data-plan.md)).

---

**Sources and further reading**

- Kozar RA et al. Organ injury scaling 2018 update: spleen, liver, and kidney. J Trauma Acute Care Surg 2018;85(6):1119–1122. (AAST PDF: https://www.aast.org/asset/1EDF1B04%2D6B52%2D4E7B%2D9130ACA30413089D)
- AAST OIS table (2018) reproduced in Diagnostics 2021;11:1667. https://pmc.ncbi.nlm.nih.gov/articles/PMC8470453/
- Radiopaedia: AAST spleen injury scale. https://radiopaedia.org/articles/aast-spleen-injury-scale
- Dixe de Oliveira Santo I et al. Grading abdominal trauma: changes in and implications of the revised 2018 AAST-OIS. RadioGraphics 2023;43(9):e230040.
- Keihani S et al. AAST renal grading 2018 revisions (escholarship). https://escholarship.org/content/qt2v87x934/qt2v87x934.pdf
- Rossaint R et al. European guideline 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC9977110/

- Pelvic angioembolisation review (≈85% of pelvic fracture bleeding venous or bony). https://pmc.ncbi.nlm.nih.gov/articles/PMC5794236
[← Management](./06-resuscitation-and-hemorrhage-control.md) · [Handbook index](./README.md) · [Next: Special populations →](./08-special-populations.md)
