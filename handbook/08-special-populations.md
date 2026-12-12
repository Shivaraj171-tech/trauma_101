# 8. Special populations

*Handbook chapter 8. Women and pregnancy, children, older adults, patients on anticoagulants, obesity, head injury, and penetrating trauma: how the physiology, the scan and the decisions change.*

---

## 8.1 Women (non-pregnant)

| Issue | Detail |
|---|---|
| Physiological pelvic fluid | Small amounts in the pouch of Douglas are common, especially mid-cycle. Isolated small pelvic fluid with no upper-quadrant fluid and normal vitals may be physiological; a larger amount or fluid elsewhere is treated as blood |
| Gynaecological mimics | Ruptured ovarian cyst, ruptured ectopic pregnancy — **β-hCG test in every woman of reproductive age** |
| Pelvic anatomy | Uterus between bladder and rectum; fluid may collect in the vesicouterine pouch too |
| Blood volume | Slightly lower per kg than men |
| Data implication | Report AI performance separately by sex; pelvic-view false positives may cluster in young women |

Detailed table: [`data/efast_mimics.csv`](../data/efast_mimics.csv).

## 8.2 Pregnancy

### Physiological changes

| System | Change | Consequence |
|---|---|---|
| Blood volume | Increases by about 30–50% (sources vary; red-cell mass rises less, hence dilutional anaemia) | Large losses before signs; mother can compensate while the fetus is already under-perfused (uterine blood flow is sacrificed) |
| Heart rate | Rises by ~10–15 beats/min ⚠ verify | Tachycardia less specific |
| Blood pressure | Falls in the 2nd trimester | "Low normal" may be normal |
| Haemoglobin | Lower (dilutional anaemia) | Hb thresholds differ |
| Aortocaval compression | Supine uterus (> ~20 weeks) compresses the IVC | **Supine hypotension**; tilt the patient left or manually displace the uterus |
| Coagulation | Hypercoagulable; fibrinogen higher | A "normal" fibrinogen may be relatively low |
| Diaphragm | Raised | Chest drain placed one or two spaces higher ⚠ verify |

### FAST in pregnancy

| Evidence | Finding |
|---|---|
| Radiology 2004 (pregnant trauma patients) | FAST sensitivity **61%**, specificity 94% |
| AAST summary on trauma in pregnancy | Sensitivity for free fluid reported as low as about 11% |

Reasons: the enlarged uterus displaces bowel and changes fluid pathways; the pelvic view is dominated by the uterus; operators focus on the fetus. **A negative FAST in pregnancy has little value**; CT is not withheld from a pregnant patient who needs it.

### Other pregnancy-specific points

- **Placental abruption** can occur after minor trauma and is often not visible on ultrasound; continuous fetal monitoring (cardiotocography) is used from viability for a period after injury ⚠ verify durations.
- **Rh-negative** mothers receive anti-D immunoglobulin after trauma; the Kleihauer–Betke test estimates fetomaternal haemorrhage.
- Perimortem caesarean delivery is considered in maternal cardiac arrest beyond about 20 weeks, ideally within minutes ⚠ verify guideline timing.
- Use O-negative emergency blood.

**Design implication:** the robotic system must handle a gravid abdomen (different surface shape, different force limits, avoid pressing on the uterus), or explicitly exclude pregnancy in the first versions.

## 8.3 Children

### Physiology

| Feature | Detail |
|---|---|
| Blood volume | ~80 mL/kg |
| Compensation | Strong vasoconstriction; BP maintained until late, then sudden collapse. **Tachycardia and poor perfusion are the early signs** |
| Hypotension threshold (approx., 1–10 years) | SBP < 70 + (2 × age in years) mmHg (PALS/ATLS definition; neonates < 60, infants < 70, > 10 years < 90) |
| Heat loss | Large surface area relative to mass → rapid cooling |
| Fluids and blood | Weight-based boluses (often 10–20 mL/kg crystalloid, 10 mL/kg blood) ⚠ verify local paediatric protocols |
| Weight estimate | Length-based tapes (e.g. Broselow) |

### Anatomy and injury pattern

- Larger solid organs relative to the abdomen, less protection by ribs and muscle.
- Flexible ribs → organ injury without rib fractures.
- Non-operative management of spleen and liver injuries is the norm in stable children.

### FAST in children

**Holmes et al., JAMA 2017** randomised 925 haemodynamically stable children with blunt torso trauma (UC Davis) to standard evaluation with or without FAST: **no difference** in CT use, ED length of stay, missed intra-abdominal injuries or hospital charges. The authors concluded the findings **do not support routine FAST** in stable children. FAST remains useful in **unstable** children and as part of combined assessment; pelvic-view positives are relatively more common in children.

**Radiation:** CT carries a higher lifetime cancer risk in children, so clinical decision rules (e.g. PECARN intra-abdominal injury rule ⚠ verify the latest version) are used to avoid unnecessary CT — creating a niche for better bedside ultrasound.

## 8.4 Older adults

| Issue | Detail |
|---|---|
| Masked shock | Beta-blockers, calcium-channel blockers, pacemakers blunt tachycardia; chronic hypertension means a "normal" SBP may be hypotension for that patient. Some trauma triage guidance treats SBP < 110 mmHg as concerning in people over 65 ⚠ verify |
| Low-energy mechanisms | Ground-level falls cause serious injury (osteoporosis, anticoagulants) |
| Anticoagulants and antiplatelets | Common; bleeding larger and longer; reversal needed (Chapter 6) |
| Less reserve | Tolerate both bleeding and over-resuscitation poorly |
| Frailty | Strong predictor of outcome |
| Lactate/base deficit | Still useful; may be abnormal at lower injury severity |

**Data implication:** physiological models trained on young volunteers or surgical patients may misread older patients; stratify validation by age and medication.

## 8.5 Patients on anticoagulants

Reversal agents and doses: Chapter 6, table 6.6 (European guideline Rec. 33–36). Key points:

- Ask early: drug, dose, last dose time.
- Standard tests may not reflect direct oral anticoagulant effect; specific assays exist (anti-Xa, diluted thrombin time).
- Head injury on anticoagulants: low threshold for CT and reversal.

## 8.6 Obesity

| Issue | Detail |
|---|---|
| Ultrasound | Poor penetration; lower frequency, more depth, harmonic imaging; more inadequate views |
| Robot | Greater contact force needed; larger and more variable surface; higher risk of losing contact |
| Dosing | Some drugs use ideal or adjusted body weight |
| Blood volume | Calculated on ideal body weight |
| Physiology | Blood pressure cuffs may read wrongly if too small |

## 8.7 Head injury with bleeding elsewhere

- Brain needs perfusion pressure: **MAP ≥ 80 mmHg** in severe TBI (GCS ≤ 8) rather than permissive hypotension (European guideline Rec. 13).
- Avoid hypotonic fluids (e.g. Ringer's lactate) in severe head injury (Rec. 15).
- Platelets > 100 × 10⁹/L target (Rec. 30).
- TXA within 3 h is also supported in TBI by CRASH-3 for mild–moderate TBI ⚠ verify CRASH-3 subgroup findings.
- **Cushing response** (high BP, slow HR) can mask hemorrhagic shock physiology — a confounder for Module C.

## 8.8 Penetrating trauma

| Feature | Detail |
|---|---|
| Mechanism | Stab vs gunshot; gunshot wounds damage along a less predictable path |
| FAST | Lower and more variable sensitivity (reported 28–100%); about 50% for need for laparotomy in one summary. A **positive** FAST is very useful; a negative one is not reassuring |
| Cardiac window first | For precordial and thoracic wounds |
| Decision | Unstable → theatre; peritonitis or evisceration → theatre; stable stab wounds may be explored or observed |
| ABC score | Penetrating mechanism is one of its four criteria |

## 8.9 Summary table for subgroup analysis

| Subgroup | Why report separately |
|---|---|
| Sex | Pelvic anatomy, physiological fluid, blood volume |
| Pregnancy | FAST sensitivity much lower; different anatomy |
| Age bands (children, adults, ≥ 65) | Physiology, anatomy, FAST utility |
| BMI | Image quality, robot forces |
| Mechanism (blunt / penetrating) | FAST performance differs |
| Medication (beta-blockers, anticoagulants) | Physiology module confounders |
| TBI | Different BP targets; Cushing response |
| Time from injury | Clot formation changes echogenicity; fluid accumulates over time |

---

**Sources and further reading**

- Holmes JF et al. Effect of abdominal ultrasound on clinical care, outcomes, and resource use among children with blunt torso trauma. JAMA 2017;317(22):2290–2296. https://pmc.ncbi.nlm.nih.gov/articles/PMC5815005
- FAST in pregnant trauma patients. Radiology 2004;233(2). https://pubs.rsna.org/doi/full/10.1148/radiol.2332031671
- Rossaint R et al. European guideline 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC9977110/
- ATLS 11th edition chapters on trauma in pregnancy, paediatric trauma and geriatric trauma (book).
- Yale paediatric FAST teaching video. https://medicine.yale.edu/media-player/fast-final-1/

- AAFP, Trauma in pregnancy (2014). https://www.aafp.org/pubs/afp/issues/2014/1115/p717.html
- PALS hypotension definitions (CHEMM, US HHS). https://chemm.hhs.gov/pals.htm
[← Imaging and grading](./07-imaging-and-injury-grading.md) · [Handbook index](./README.md) · [Next: Scores →](./09-scores-and-calculators.md)
