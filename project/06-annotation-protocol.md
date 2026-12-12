# 6. Annotation protocol for eFAST clips (draft v0.1)

*How readers label ultrasound clips for training and testing Modules A and B. Written to be handed to annotators. Review with the clinical team before first use; record the version used with every label.*

---

## 6.1 Unit of annotation

| Level | What is labelled | Used for |
|---|---|---|
| **Clip** | One continuous recording from one window (a sweep), typically a few seconds | Main unit for fluid / no fluid, adequacy, lung sliding |
| **Frame** | Selected frames within a clip (e.g. the frame with the largest fluid depth) | Segmentation masks, depth measurement |
| **Exam** | All clips from one eFAST at one time point | Exam-level result (positive / negative / indeterminate) |
| **Patient-episode** | All exams for one patient in one admission | Serial change; linkage to outcomes |

Every clip carries: `patient_id` (study code only), `exam_id`, `window`, `timestamp` (shifted), `device`, `probe`, `preset`, `depth_cm`, `gain`, `acquired_by` (robot / human), and, for robot clips, `pose_log_id`.

## 6.2 Label schema

### 6.2.1 Window identity (all clips)

`pericardial` · `ruq` · `luq` · `pelvis_transverse` · `pelvis_sagittal` · `chest_right` · `chest_left` · `other`

### 6.2.2 Adequacy (all clips)

| Label | Definition |
|---|---|
| `adequate` | The whole potential space for that window is seen (list below), gain allows fluid to appear black and tissue grey, and the sweep covers the space |
| `partially_adequate` | At least one required area is seen; record which areas are missing |
| `inadequate` | The question cannot be answered (wrong window, rib/gas shadow over the target, no contact, gain far off) |

Required areas per window:

| Window | Required areas |
|---|---|
| RUQ | Right pleural space above diaphragm · subphrenic space · whole hepatorenal interface · caudal liver tip / upper paracolic gutter |
| LUQ | Left pleural space · space between spleen and diaphragm · splenorenal interface · inferior spleen tip |
| Pelvis | Bladder in two planes; space behind the bladder (and behind the uterus in women); space above/around the bladder |
| Pericardial | Pericardium seen around the heart, especially the dependent (posterior) part |
| Chest | Two ribs and the pleural line between them, for several breaths |

`inadequate` is never converted to `negative`.

### 6.2.3 Findings

| Window | Label | Definition / notes |
|---|---|---|
| Abdominal / pelvic | `fluid_present` | Anechoic (or clearly hypoechoic, clot-like) collection in a potential space, persisting across frames, not explained by a normal structure |
| | `fluid_absent` | Adequate view with no collection |
| | `equivocal` | Reader cannot decide; give reason (`possible_fat`, `possible_bowel`, `possible_seminal_vesicle`, `possible_physiological_pelvic_fluid`, `possible_clot`, `other`) |
| | `fluid_location` | One or more: `hepatorenal`, `liver_tip_paracolic`, `subphrenic_right`, `subphrenic_left`, `splenorenal`, `spleen_tip_paracolic`, `retrovesical`, `rectouterine`, `perivesical`, `between_bowel` |
| | `max_depth_mm` | Largest anterior–posterior depth of the largest pocket, measured on the frame where it is greatest |
| | `clot_suspected` | Yes / no (heterogeneous echogenic material in a collection) |
| Pleural (RUQ/LUQ) | `pleural_fluid` | Present / absent / equivocal; `spine_sign` yes/no; `mirror_image_lost` yes/no |
| Pericardial | `pericardial_fluid` | Present / absent / equivocal; `max_depth_mm`; `rv_diastolic_collapse` yes / no / cannot assess; `fat_pad_suspected` yes/no |
| Chest | `sliding` | Present / absent / cannot assess |
| | `b_lines` | Present / absent |
| | `lung_pulse` | Present / absent |
| | `lung_point` | Present (record frame) / not seen |

### 6.2.4 Segmentation (frame level, subset)

- Polygon or brush mask of each fluid pocket; separate masks for organs if the project needs them (liver, kidney, spleen, bladder, heart chambers).
- Mask only what is visible; do not "complete" a pocket behind a shadow.
- Use the frame with the largest depth plus two other frames (start and end of visibility) per positive clip.

### 6.2.5 Exam-level result

`positive_abdomen` · `positive_pelvis_only` · `positive_pericardial` · `positive_pleural` · `pneumothorax` · `negative_all_adequate` · `indeterminate` (any required window inadequate and no positive finding).

## 6.3 Mimics: decision rules for readers

| Appearance | Likely | Rule |
|---|---|---|
| Hypoechoic rim around kidney, symmetric, with fat texture | Perinephric fat | Not fluid unless it changes shape between frames or extends between liver and kidney |
| Paired oval hypoechoic structures behind bladder base (men) | Seminal vesicles | Not fluid; check in both planes |
| Small pelvic fluid confined behind uterus, upper windows clear (women of reproductive age) | Physiological fluid possible | Label `equivocal: possible_physiological_pelvic_fluid` unless clearly larger; record β-hCG result in the clinical data, not in the image label |
| Fluid-filled tubular structure with peristalsis | Bowel | Not free fluid |
| Anechoic oval in liver near gallbladder fossa | Gallbladder | Not free fluid |
| Anterior hypoechoic pericardial band, no posterior fluid, with internal echoes | Epicardial fat pad | `fat_pad_suspected` |
| Fluid in all windows with no trauma explanation, known liver disease | Ascites | Label as fluid; flag `history_ascites` in clinical data |

## 6.4 Reading process

1. **Two independent readers**, blinded to each other, to clinical data, outcomes and CT.
2. **Adjudication** by a third senior reader for any disagreement in adequacy, exam-level result or presence of fluid.
3. **Calibration round:** before production labelling, all readers label the same 50 clips (mixed positive/negative/mimics) and discuss differences; repeat if agreement is low.
4. **Agreement reporting:** Cohen's kappa for categorical labels; ICC and Bland–Altman for `max_depth_mm`; Dice between readers for masks.
5. **Re-reads:** a random 5–10% of clips re-labelled by the same reader after at least 2 weeks to estimate intra-reader agreement.
6. **Time stamps and versions:** each label stores reader ID (coded), protocol version and time.

## 6.5 Reference standard (separate from image labels)

The image labels describe the image. Whether the patient **had** hemoperitoneum or clinically significant hemorrhage is a **separate** reference standard drawn from CT, surgery and outcomes (see [03-data-plan.md](./03-data-plan.md)). Keep the two in separate tables; never use the reference standard to "correct" an image label.

## 6.6 Files and formats

- Store clips as received (DICOM multi-frame if the scanner allows; otherwise lossless video) plus a de-identified copy for reading.
- Labels in one tidy table per level (`clips.csv`, `frames.csv`, `exams.csv`) keyed by IDs; masks as PNG (one per object) or a standard format such as COCO JSON.
- Burned-in text on the image (names, dates, hospital) must be blacked out before reading.

## 6.7 Quality checks before release of a dataset version

- No patient appears in more than one split.
- Every positive clip has a location and a depth.
- Inadequate rate by window and by acquisition source (robot vs human) reported.
- Label distributions compared between readers and over time.

---

*Related: [`data/data_dictionary_local_collection.csv`](../data/data_dictionary_local_collection.csv) · [08-case-report-form.md](./08-case-report-form.md) · Handbook [ch. 4](../handbook/04-efast-technique.md) and [ch. 5](../handbook/05-thoracic-and-cardiac-ultrasound.md) for the clinical definitions.*
