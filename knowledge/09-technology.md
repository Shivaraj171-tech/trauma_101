*Chapter 9 · 30 min*

## Where robotic eFAST and AI fit into this workflow

With the clinical picture in place, the design problem becomes clear: detect bleeding earlier than blood pressure does, make eFAST independent of operator skill, and repeat it without tying up a doctor.

**By the end you can**

- Map each clinical gap from Lessons 1–8 to a system module
- Explain why serial scanning plus physiological reserve beats a single snapshot
- Outline how such a system would be validated clinically

### Three modules and a fused output

### A. Robotic eFAST

Force-controlled probe placement at the standard windows, registered to the body surface from RGB-D imaging, avoiding wounds. Repeatable every few minutes.

### B. AI interpretation

View-quality check, landmark localisation (liver, kidney, spleen, bladder, pericardium, pleura), free-fluid detection and segmentation.

### C. Physiological reserve

Waveform-based compensatory reserve, trended with HR, SBP, shock index and lactate.

### Fused triage output

Bleeding probability and likely compartment, prompts for CT, theatre, MTP and TXA. Supports the team leader; does not decide.

| Clinical gap | Lesson | Module | Expected effect |
| --- | --- | --- | --- |
| SBP is a late sign | 2, 3 | C | Warning during compensated shock |
| Operator-dependent eFAST | 5, 6 | A + B | Standardised acquisition and reading |
| Small or early bleeds missed on a single scan | 6 | Serial A + B | Fluid trend over time |
| Retroperitoneal bleeding invisible to FAST | 1, 6 | C | Falling reserve with negative FAST prompts pelvic assessment and CT |
| Time-critical therapy (TXA, MTP) | 7 | Fusion | Earlier activation; ABC score auto-filled |
| Delayed imaging, protocol variance in Indian hospitals | 1 | All | Faster, more consistent disposition |

### Usual care vs augmented care: minutes after arrival

*Timeline chart: see the web course.*

0102030 min

Conceptual timeline showing where each module acts; not measured times.

### Simulation: a robotic eFAST cycle while the patient bleeds

Left: the robot moves the probe through the six windows with a controlled contact force. Right: the simulated image, AI read-out, results table, reserve trend and alert. **All volumes, rates and probabilities are illustrative.** Try "Poor probe contact", and watch how the slow splenic bleed is negative on the first pass and positive on a later one.

### Recorded walkthrough

About 30 simulated minutes of a slow splenic bleed in 20 seconds. Generated from this page's model, not a real patient or device.

### What the evidence says so far

**AI free-fluid detection**

Validation accuracy**94.1%**

Test accuracy**91.4%**

Morison's pouch, ResNet50-V2; Cheng et al., Front Med 2021; single centre, RUQ only. A 2026 scoping review found 21 studies, mostly retrospective.

**Robotic FAST**

A semi-autonomous system computed FAST probe positions on patient-specific phantoms and localised wounds to avoid, at about 0.94 ± 0.18 cm (IEEE BIBE 2019, Krieger group). Learning-from-demonstration control has achieved autonomous eFAST scanning. Evidence is still preclinical.

No integrated robotic eFAST plus physiological reserve system validated in trauma patients was found in this review. Confirm with a formal systematic search before claiming novelty.

### How it would be validated

**Bench and phantom**Force limits; positioning repeatability.

**Healthy volunteers**View adequacy, tolerance, contact force.

**Retrospective data**Archived clips and waveforms vs CT or surgery.

**Prospective silent mode**Runs beside usual care; output hidden from the team.

**Interventional**Clinician-facing; time to hemorrhage control.

**Reference standard:** CT-confirmed hemorrhage, operative findings, angioembolization, or transfusion within a fixed window, defined before data collection. **Endpoints:** sensitivity, specificity, NPV, AUROC, and lead time over SBP-based recognition. **Approvals to verify locally:** Institutional Ethics Committee under ICMR guidelines, CTRI registration, DPDP Act 2023, and CDSCO device classification.

<p align="center"><img src="../figures/fig8_robotic_efast_sequence.svg" alt="Animated concept: a robot arm carries the probe through the six eFAST windows under force control while the clinician supervises. Synthetic images." width="100%"></p>

*Animated concept: a robot arm carries the probe through the six eFAST windows under force control while the clinician supervises. Synthetic images.*

### In depth: the language of evaluating a diagnostic system

Sensitivity is the proportion of patients with the condition whom the test detects; specificity is the proportion without it whom the test correctly calls negative. Positive predictive value (PPV) and negative predictive value (NPV) are the probabilities that a positive or negative result is correct; they depend on how common the condition is in the population tested (prevalence). The ROC curve plots sensitivity against 1 − specificity across all thresholds, and the area under it (AUROC) summarises discrimination. Calibration checks whether predicted probabilities match observed rates.

The reference standard (sometimes "gold standard") is the best available truth: CT, surgical findings or the need for an intervention. Spectrum bias occurs when a test is evaluated on patients who are too clearly sick or too clearly well, inflating apparent accuracy. Internal validation tests a model on held-out data from the same source; external validation tests it at a different hospital or population, the real test of generalisation. Retrospective studies use stored data; prospective studies collect it going forward. In silent mode (shadow deployment) the system runs on real patients but its output is not shown to clinicians, so accuracy can be measured without affecting care.

Reporting guidelines exist for these studies: STARD for diagnostic accuracy studies and TRIPOD+AI for prediction models using machine learning. Following them from the protocol stage makes publication and regulatory review easier.

**Terms in this lesson:** Sensitivity · specificity · PPV · NPV · prevalence · ROC · AUROC · calibration · reference standard · spectrum bias · internal / external validation · retrospective / prospective · silent mode · STARD · TRIPOD+AI. Each is defined in the text above; key terms are also in the searchable glossary in Lesson 10.

**Key points**

- Each module targets a specific, documented clinical gap.
- The strongest argument is serial, standardised scanning plus earlier physiological warning, not replacing the doctor.
- Validation runs from phantom to silent-mode prospective study, with a reference standard fixed in advance.

## Self-check

**1. Which module addresses retroperitoneal bleeding that FAST cannot see?**

- a) A: robotic eFAST
- b) C: physiological reserve
- c) None

<details><summary>Answer</summary>

**b) C: physiological reserve.** A falling reserve with negative eFAST should prompt pelvic assessment and CT.

</details>

**2. What is "silent mode" in a prospective study?**

- a) The device makes no noise
- b) The system runs beside usual care but its output is hidden from the treating team
- c) Patients are not told

<details><summary>Answer</summary>

**b) The system runs beside usual care but its output is hidden from the treating team.** It allows measuring accuracy without influencing care.

</details>

**3. Strongest clinical argument for robotic serial eFAST?**

- a) Replacing the doctor
- b) Standardised, repeatable scans that catch bleeds missed on a single early snapshot
- c) Lower cost than CT

<details><summary>Answer</summary>

**b) Standardised, repeatable scans that catch bleeds missed on a single early snapshot.** Sensitivity improves with repeat scanning and depends on operator skill.

</details>


---

[← Previous](./08-cases.md) · [Index](./README.md) · [Next →](./10-resources.md)
