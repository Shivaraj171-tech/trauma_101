# 4. eFAST technique, step by step

*Handbook chapter 4. How the examination is actually performed, window by window, what each image should contain, how fluid is quantified, and how results are recorded. Written so that it can serve as the specification for robotic acquisition.*

---

## 4.1 What eFAST is (and is not)

**FAST** (Focused Assessment with Sonography for Trauma) looks for **free fluid** — presumed blood — in four places: pericardium, right upper quadrant, left upper quadrant, pelvis. **eFAST** ("extended") adds both **anterior chest** windows for pneumothorax, and uses the upper-quadrant views to look above the diaphragm for hemothorax.

It is a **binary, focused question**: "Is there free fluid / is there pneumothorax?" It is **not** a test for organ injury. Solid organ injuries, bowel and mesenteric injuries, diaphragm tears and retroperitoneal bleeding can all be present with a negative scan (an RSNA study found a third of patients with abdominal visceral injury on CT had no hemoperitoneum).

In ATLS, FAST is an **adjunct to the primary survey** — performed during the circulation assessment, not after.

## 4.2 Preparation

| Item | Detail |
|---|---|
| Position | Supine. Trendelenburg (head down) increases fluid in the upper quadrants; reverse Trendelenburg increases fluid in the pelvis — rarely possible in trauma |
| Probe | Curvilinear or phased array (see Chapter 3) |
| Preset | Abdominal/FAST; cardiac preset if the machine has one for the subxiphoid view |
| Gel | Plenty; cold gel and a moving patient make contact difficult |
| Time budget | Commonly quoted under 2–5 minutes for the whole exam in experienced hands ⚠ verify; a prehospital protocol targets 2 minutes |
| Order | Blunt trauma: many start with RUQ (most sensitive). Penetrating chest/precordial wound: start with the heart. Some teach "heart first" always to set gain using blood in the heart |
| Avoid | Delaying life-saving interventions to scan. The scan runs **in parallel** with resuscitation |

## 4.3 The six windows

The full descriptions are also in [`data/efast_windows.csv`](../data/efast_windows.csv).

### Window 1: Pericardial (subxiphoid / subcostal)

- **Probe position:** just below the xiphoid, probe almost flat against the abdomen (shallow angle, 15–30° from the skin), aimed at the left shoulder. Marker to the patient's right (abdominal convention) or per cardiac preset.
- **Acoustic window:** the left lobe of the liver.
- **Depth:** about 16–20 cm ⚠ verify, enough to see the far (posterior) pericardium.
- **Should see:** liver at top, then the right ventricle (nearest), then left ventricle; the pericardium as a bright line wrapping the heart, especially posteriorly.
- **Positive:** anechoic band between the pericardium and the heart. Look for diastolic collapse of the right ventricle (tamponade physiology; Chapter 5).
- **If no view:** obese or distended abdomen, or epigastric wound → use the **parasternal long-axis** view (left of sternum, 3rd–4th intercostal space, marker to the right shoulder).
- **Pitfalls:** epicardial fat pad (anterior, hypoechoic but with speckle, does not move with the heart's motion the same way); pleural effusion mistaken for pericardial (pleural fluid extends posterior to the descending aorta, pericardial fluid stays anterior to it in the parasternal long-axis view).

### Window 2: Right upper quadrant (perihepatic / Morison's pouch)

- **Probe position:** mid- to posterior axillary line, around the 8th–11th intercostal spaces, coronal plane, marker towards the head.
- **Four areas to examine (in order):**
  1. **Right pleural space** above the diaphragm (hemothorax; mirror image sign; spine sign).
  2. **Subphrenic space** between liver and diaphragm.
  3. **Hepatorenal interface (Morison's pouch)** — the whole length.
  4. **Caudal liver tip and upper right paracolic gutter** — the most sensitive sub-area in one study.
- **Sweep:** fan the probe anterior → posterior through the whole kidney; slide down one rib space to reach the liver tip.
- **Positive:** anechoic stripe or triangle at any of the four areas.
- **Pitfalls:** perinephric fat (hypoechoic in some people), gallbladder or duodenum, IVC, rib shadow hiding the space, clotted blood (isoechoic), ascites (non-traumatic fluid).

### Window 3: Left upper quadrant (perisplenic)

- **Probe position:** **posterior** axillary line, higher than the right (around the 6th–9th intercostal spaces ⚠ verify), coronal plane, marker to the head. Operators often have to reach behind the patient with knuckles on the bed: "knuckles to the bed".
- **Areas (in order):**
  1. **Left pleural space** above the diaphragm.
  2. **Subphrenic space between spleen and diaphragm** — on the left this is **where fluid most often appears first**, not the splenorenal recess.
  3. **Splenorenal recess.**
  4. **Inferior tip of the spleen and left paracolic gutter.**
- **Pitfalls:** stomach gas, small spleen, rib shadows; the window is technically the hardest. Fluid-filled stomach or colon can mimic fluid.

### Window 4: Pelvis (suprapubic)

- **Probe position:** just above the pubic symphysis, angled down into the pelvis.
- **Two planes:** **transverse** (marker to the patient's right) and **sagittal/longitudinal** (marker to the head). Fan through the whole bladder in both.
- **Should see:** bladder (anechoic, bright walls); behind it the rectum; in women the uterus between bladder and rectum.
- **Positive:** anechoic fluid **behind** the bladder (rectovesical pouch) or behind the uterus (pouch of Douglas), or **above/beside the bladder** (fluid outlines bowel loops — sometimes described as "floating bowel").
- **Gain:** reduce gain behind the bladder; posterior enhancement can hide fluid.
- **Pitfalls:** empty bladder; Foley catheter balloon; seminal vesicles in men; physiological fluid, ovarian cysts and ectopic pregnancy in women; bowel loops; a pelvic hematoma (extraperitoneal) next to the bladder; the bladder itself lying off-centre (looks like fluid on a single view).

### Windows 5 and 6: Right and left anterior chest (pneumothorax)

- **Probe position:** 2nd–3rd intercostal space, mid-clavicular line (the highest point of the chest in a supine patient, where air collects). Longitudinal plane, marker to the head, probe perpendicular to the ribs so that two ribs and the pleural line between them are visible (the "bat sign").
- **Extend:** slide down and laterally through more spaces to look for a lung point.
- **Findings:** see Chapter 5 (lung sliding, B-lines, lung pulse, lung point, M-mode).
- **Probe:** linear is best for the pleura; curvilinear or phased array work with reduced depth.

<p align="center"><img src="../figures/fig6_hemoperitoneum_spread.svg" alt="How the abdominal windows turn positive as free blood accumulates." width="100%"></p>

*Animated figure. How the abdominal windows turn positive as free blood accumulates. PNG still: [`figures/fig6_hemoperitoneum_spread.png`](../figures/fig6_hemoperitoneum_spread.png).*

## 4.4 Quantifying hemoperitoneum

### How much fluid can be seen?

| Evidence | Finding |
|---|---|
| Branney et al. (J Trauma 1995): DPL fluid infused while 100 participants scanned Morison's pouch | **Mean volume first detected: 619 mL**; only 10% detected under 400 mL; sensitivity at 1 litre: 97% |
| Commonly quoted teaching | Experts can see as little as about 100–250 mL, especially in the pelvis and with the liver tip view; a typical user needs more than about 500 mL |
| In-vivo instillation study (2026, PubMed 42658233) | Detection reliable only beyond ~1,000 mL; hepatorenal recess most sensitive |
| Prehospital protocol rule of thumb | A 0.5 cm rim in Morison's pouch ≈ 500 mL ⚠ verify (rule of thumb, not validated) |

**Implication:** a negative FAST does not mean "no bleeding". It means "probably less than a few hundred mL **in the peritoneal cavity**, at this moment". This is the clearest technical opening for the project: better sensitivity to small volumes, and **serial** scans to detect accumulation.

### Scoring systems

| Score | How it works | Cut-off reported |
|---|---|---|
| **McKenney hemoperitoneum score** (J Trauma 2001;50:650–655) | Depth (cm) of the largest anterior–posterior fluid pocket + 1 point for each additional positive area. Example: 2.2 cm in Morison's pouch + pelvic fluid = 3.2 | Score ≥ 3: 40 of 46 patients (87%) needed therapeutic laparotomy; 46 of 54 with < 3 (85%) did not. Predicted surgery better than SBP or base deficit in that series |
| **Huang score** | Points for fluid in each of several areas (e.g. Morison's pouch, perisplenic, pelvic, paracolic gutters, between bowel loops), with extra weight for larger pelvic depth | A cut-off of 3 correlated with intra-abdominal injury on CT in a validation study (PMC4636749) ⚠ verify the point assignments from the original paper before using |

These scores are not widely used in routine care but are **directly relevant to an AI output**: a model that measures fluid depth and counts positive areas can compute them automatically, giving a graded rather than binary output.

## 4.5 Serial scanning

- Bleeding is dynamic. A first scan can be negative and a second positive 15–30 minutes later.
- Guidelines and teaching recommend **repeat FAST** when the patient's condition changes or when initial scan is negative but suspicion remains.
- A robot can make serial scanning cheap: the same windows, same settings, same probe pressure, at set intervals, with change detection. This is a strong use case, and an argument for logging exact probe poses.

## 4.6 Interpreting the result

| Hemodynamics | eFAST | Usual next step |
|---|---|---|
| Unstable | Positive abdomen | Theatre (laparotomy) |
| Unstable | Negative | Search other sources (chest, pelvis, long bones, external); repeat FAST; consider pelvic angiography |
| Unstable | Pericardial fluid | Theatre / pericardiocentesis or thoracotomy depending on context |
| Unstable | Pneumothorax | Decompression and chest drain |
| Stable | Positive | CT with contrast to define injury; non-operative management often possible |
| Stable | Negative | CT if mechanism or examination warrants; observation; repeat |

Full table with reasoning: [`data/efast_disposition_rules.csv`](../data/efast_disposition_rules.csv).

**Bayesian view:** FAST has high specificity and moderate sensitivity, so **a positive scan is far more informative than a negative one** (Chapter 12 works through the numbers).

## 4.7 Documentation template

A useful structure (and a sensible output schema for the AI module):

```
eFAST — date/time — operator — machine/probe — preset
Indication: blunt / penetrating, mechanism
Window          Adequate?   Finding                         Depth (cm)   Clip IDs
Pericardial     Y/N         none / effusion / tamponade
RUQ             Y/N         none / fluid: area(s)
LUQ             Y/N         none / fluid: area(s)
Pelvis          Y/N         none / fluid: location
R chest         Y/N         sliding present / absent / lung point
L chest         Y/N         sliding present / absent / lung point
R/L pleural     Y/N         none / effusion (hemothorax)
Overall:        Positive / Negative / Indeterminate
Hemoperitoneum score (if used):
Repeat scan due:
```

"Indeterminate" (inadequate windows) must never be reported as "negative".

## 4.8 Common errors (useful as a test list for the system)

1. Single still image instead of a sweep → fluid missed off-plane.
2. Not looking at the liver tip / paracolic gutter.
3. Gain too high → fluid filled in.
4. LUQ probe too anterior and too low → stomach and colon instead of spleen.
5. Empty bladder → pelvic view uninterpretable.
6. Mistaking perinephric fat, seminal vesicles, the gallbladder, the IVC, stomach or bowel for fluid.
7. Calling an epicardial fat pad an effusion.
8. Trusting a negative scan in penetrating trauma or a shocked patient with a pelvic fracture.
9. Not repeating the scan when the patient changes.
10. Scanning delays treatment.

---

**Sources and further reading**

- Branney SW et al. Quantitative sensitivity of ultrasound in detecting free intraperitoneal fluid. J Trauma 1995;39(2).
- McKenney KL et al. Hemoperitoneum score helps determine need for therapeutic laparotomy. J Trauma 2001;50(4):650–655. https://core.ac.uk/download/357346564.pdf
- Huang score validation (cut-off 3). https://pmc.ncbi.nlm.nih.gov/articles/PMC4636749
- Lobo V et al. West J Emerg Med 2017. https://pubmed.ncbi.nlm.nih.gov/28210364/
- RSNA: abdominal visceral injury without hemoperitoneum. https://pubs.rsna.org/doi/abs/10.1148/radiology.212.2.r99au18423
- WikEM FAST exam. https://wikem.org/wiki/FAST_exam
- ACEP Sonoguide FAST. https://www.acep.org/sonoguide/basic/fast
- Queensland Ambulance Service clinical practice procedure: FAST (prehospital rules of thumb). https://ambulance.qld.gov.au/__data/assets/pdf_file/0020/324722/cpp_focussed-assessment-sonography-for-trauma-vscan-extend.pdf

[← Ultrasound physics](./03-ultrasound-physics-and-knobology.md) · [Handbook index](./README.md) · [Next: Chest and heart →](./05-thoracic-and-cardiac-ultrasound.md)
