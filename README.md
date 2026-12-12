<h1 align="center">Trauma 101</h1>
<p align="center"><b>Robotic and AI-assisted system for early hemorrhage assessment in trauma care</b><br>
An ICMR-funded research project · teaching material, figures and research notes</p>

<p align="center"><img src="figures/fig1_efast_windows_labelled.png" alt="Thoraco-abdominal anatomy with the six eFAST windows" width="820"></p>

<p align="center"><img src="figures/fig8_robotic_efast_sequence.svg" alt="Animated concept: robotic eFAST through six windows" width="820"><br><sub>Animated concept: the robot carries the probe through the six eFAST windows while the clinician supervises.</sub></p>

---

## Contents

1. [The problem](#1-the-problem)
2. [Why bleeding is recognised late](#2-why-bleeding-is-recognised-late)
3. [How bleeding is looked for today: eFAST](#3-how-bleeding-is-looked-for-today-efast)
4. [What we are building](#4-what-we-are-building)
5. [How it will be validated](#5-how-it-will-be-validated)
6. [Repository contents](#6-repository-contents)
7. [Figures](#7-figures)

**Start here:** [Knowledge base](knowledge/README.md) (10-chapter course) · [Handbook](handbook/README.md) (14-chapter deep reference) · [Project documents](project/README.md) (architecture, data, regulatory, validation) · [Data tables](data/README.md) (CSV/JSON/BibTeX) · [Open items](project/10-open-items.md) · [Interactive course](docs/index.html)

---

## 1. The problem

**Bleeding is the leading preventable cause of early death after injury, and it is recognised too late.**

| | |
|---|---|
| **30–40%** | of trauma deaths are attributed to hemorrhage (Kauvar, Lefering & Wade, *J Trauma* 2006) |
| **33–56%** | of those deaths happen before the patient reaches hospital (same source) |
| **58%** | of in-hospital trauma deaths in five large Indian urban hospitals were judged preventable (Roy et al., *BMC Health Serv Res* 2017; 2,057 deaths) |
| **< 3 h** | the window in which tranexamic acid reduces death from bleeding; started later it appears harmful (CRASH-2) |

In the Indian study, recurring causes of preventable death included missing or poorly followed hemorrhage-control protocols, prehospital delay and **delayed imaging**: problems of recognition and timing more than of surgical skill. Bleeding inside the chest, abdomen or pelvis (*non-compressible torso hemorrhage*) cannot be seen or pressed on from outside; it has to be **found** quickly and sent to the right procedure.

## 2. Why bleeding is recognised late

<p align="center"><img src="figures/fig3_circulation_control_loop.svg" alt="Animated isometric illustration: the circulation as a control loop during hemorrhage" width="820"></p>
<p align="center"><sub>Animated: the heart beats, arterial (red) and venous (blue) blood flows, nerve signals (teal) travel from the pressure sensor to the brainstem and back out to the heart, arterioles and veins, while blood leaks from the circuit. A static PNG is provided for print.</sub></p>

The circulation behaves like a closed-loop controller. Pressure sensors (**baroreceptors**) detect falling pressure; the **brainstem** raises heart rate and squeezes arterioles and veins to hold blood pressure at its set point. This compensation is lifesaving, but it hides blood loss:

- **Systolic blood pressure stays near normal until roughly 30–40% of blood volume is lost** (ATLS class III), then falls abruptly.
- Earlier signs (rising heart rate, narrowing pulse pressure, cool skin, rising lactate) are easily missed and are distorted by age, beta-blockers, fitness, pregnancy and pain.
- A waveform-based **compensatory reserve** measure outperformed systolic pressure for identifying patients needing a life-saving intervention: AUROC **0.83 vs 0.62** (Johnson et al., *Shock* 2018; n = 89).

**Implication:** a system that only watches blood pressure reacts after the patient has already decompensated.

<p align="center"><img src="figures/fig9_shock_monitor.svg" alt="Animated: the monitor during progressive blood loss" width="820"><br><sub>Fig. 9 (animated). Heart rate rises and pulse pressure narrows while systolic pressure holds until about 30% loss. Illustrative values.</sub></p>

## 3. How bleeding is looked for today: eFAST

<p align="center"><img src="figures/fig4_probe_cross_section.png" alt="Ultrasound probe and beam through liver to blood in Morison's pouch" width="720"></p>

The **extended Focused Assessment with Sonography in Trauma (eFAST)** is a bedside ultrasound scan of six windows (Figure 1, top) performed during the circulation step of the ATLS 11 primary survey (xABCDE). Free blood is anechoic, so it shows as a **black stripe**, for example between liver and kidney in Morison's pouch.

eFAST drives major decisions: an **unstable patient with a positive abdominal scan goes to theatre**, a stable one to CT, and a positive FAST is one of the four inputs to the ABC score for massive transfusion. But it has well-documented weaknesses:

| Limitation | Evidence |
|---|---|
| Highly specific, but sensitivity varies widely | Specificity generally ≥ 94–98%; sensitivity reported from 28% to 100% depending on population and mechanism |
| Misses small and early bleeds | Reliable detection only beyond ~1,000 mL in a 2026 in-vivo instillation study |
| Operator-dependent | Accuracy depends on acquisition and interpretation skill and on body habitus |
| Blind to retroperitoneal bleeding | Pelvic-fracture and kidney bleeding stays behind the peritoneum |
| A single snapshot | Repeat scans increase yield, but clinicians rarely have time to rescan |
| Less reliable in pregnancy | Reported sensitivity 61% (*Radiology* 2004) and lower in other series |

<p align="center"><img src="figures/fig6_hemoperitoneum_spread.svg" alt="Animated: splenic bleed filling the peritoneal recesses" width="820"><br><sub>Fig. 6 (animated). Blood spreads through the recesses; each window turns positive at a different time, which is why all windows and repeat scans matter.</sub></p>

## 4. What we are building

A bedside system that **finds bleeding earlier and more consistently than a single, operator-dependent scan**, and that supports, rather than replaces, the trauma team leader.

| Module | What it does | Clinical gap it closes |
|---|---|---|
| **A. Robotic eFAST acquisition** | Force-controlled probe placement at the six standard windows, registered to the body surface, avoiding wounds; repeatable every few minutes | Operator dependence; single snapshot |
| **B. AI image interpretation** | View-quality check, anatomical landmark localisation, free-fluid detection and segmentation per window | Variable interpretation; small collections |
| **C. Physiological reserve monitoring** | Continuous pulse-waveform (PPG / arterial) estimate of compensatory reserve, trended with HR, BP, shock index and lactate | Blood pressure is a late sign; retroperitoneal bleeding invisible to FAST |
| **Fused triage output** | Bleeding probability and likely compartment; prompts for CT, theatre, massive transfusion and tranexamic acid; auto-filled ABC score | Delayed recognition and protocol variance |

**Design requirements drawn from the clinical review**

- Scan plans adapt to **sex, pregnancy and body habitus** (pelvic target, sagittal sweep, contact force).
- AI training data balanced across male, female and pregnant patients, with known mimics (physiological pelvic fluid, seminal vesicles, ascites) as labelled negatives; accuracy reported per group.
- Outputs say **"free fluid detected"**, never "blood", and flag low-confidence views as indeterminate.
- The robot must share a crowded trauma bay safely and never block access to the chest or abdomen.

**State of the art.** AI free-fluid detection (e.g. 91–94% accuracy on Morison's pouch, single centre) and robotic FAST positioning on phantoms have each been shown separately. We found **no integrated robotic eFAST + physiological-reserve system validated in trauma patients**; this will be confirmed by a formal systematic review.

## 5. How it will be validated

```
Bench & phantom  →  Healthy volunteers  →  Retrospective data  →  Prospective (silent mode)  →  Interventional
 force limits,       view adequacy,        archived clips and     runs beside usual care,      clinician-facing;
 repeatability       tolerance             waveforms vs CT/OR     output hidden from team      time to hemorrhage control
```

- **Reference standard** (fixed before data collection): CT-confirmed hemorrhage, operative findings, angioembolization, or transfusion within a defined window.
- **Endpoints:** sensitivity, specificity, NPV, AUROC for clinically significant hemorrhage; lead time over blood-pressure-based recognition.
- **Approvals:** Institutional Ethics Committee (ICMR National Ethical Guidelines), CTRI registration, DPDP Act 2023, CDSCO device classification (to be confirmed locally).
- **Reporting:** STARD (diagnostic accuracy) and TRIPOD+AI (prediction models).

Full staged plan: [project/05-validation-plan.md](project/05-validation-plan.md). Standards and regulation: [project/04-safety-and-regulatory.md](project/04-safety-and-regulatory.md).

## 6. Repository contents

```
trauma_101/
├── knowledge/   The course as 10 Markdown chapters + glossary, readable on GitHub
├── handbook/    14-chapter reference: anatomy, physiology, US physics, eFAST technique,
│                chest/heart, resuscitation, grading, special populations, scores,
│                labs/monitoring, engineering, statistics, India, FAQ
├── project/     Problem, architecture, data plan, safety/regulatory, validation plan
├── data/        Structured tables: shock classes, eFAST windows, performance, mimics,
│                decision rules, scores, epidemiology, evidence, datasets, standards,
│                timeline, glossary, quiz bank, references.bib
├── docs/        Interactive course "Trauma hemorrhage for engineers" (10 lessons) + simulation video
├── figures/     Publication figures: SVG (editable) + PNG (3× resolution)
├── notes/       Research notes and reference list (49 sources)
├── tools/       Figure, data and chapter generators; trauma_stats.py analysis toolkit
└── tests/       Tests for the analysis toolkit (python3 tests/test_trauma_stats.py)
```

**The course** (`docs/index.html`): why bleeding kills · shock physiology · recognising bleeding · the trauma team · ultrasound basics · the eFAST exam · decisions and treatment · clinical cases · where robotics and AI fit · resources and glossary. It includes an interactive eFAST explorer, a blood-loss monitor simulator, an ABC-score calculator and a simulated robotic eFAST cycle. To host it, enable GitHub Pages from the `/docs` folder.

## 7. Figures

| | Figure | Use |
|---|---|---|
| <img src="figures/fig1_efast_windows_labelled.png" width="200"> | **Fig. 1** Thoraco-abdominal anatomy with labelled organs and the six eFAST windows · [SVG](figures/fig1_efast_windows_labelled.svg) · [PNG](figures/fig1_efast_windows_labelled.png) | Methods / background figure |
| <img src="figures/fig2_body_anterior.png" width="90"> | **Fig. 2** Full-body anterior view, organs in situ, unlabelled · [SVG](figures/fig2_body_anterior.svg) · [PNG](figures/fig2_body_anterior.png) | Base for custom annotation (injury sites, scan plans) |
| <img src="figures/fig3_circulation_control_loop.png" width="200"> | **Fig. 3** The circulation as a control loop during hemorrhage (isometric; animated SVG, static PNG) · [SVG](figures/fig3_circulation_control_loop.svg) · [PNG](figures/fig3_circulation_control_loop.png) | Rationale for reserve monitoring |
| <img src="figures/fig4_probe_cross_section.png" width="200"> | **Fig. 4** Probe and beam through liver to blood in Morison's pouch · [SVG](figures/fig4_probe_cross_section.svg) · [PNG](figures/fig4_probe_cross_section.png) | Ultrasound principle |

### Animated figures

These play directly on GitHub and in the course. Each has a static PNG for papers and slides.

| | Figure | Use |
|---|---|---|
| <img src="figures/fig5_pulse_echo_bmode.svg" width="220"> | **Fig. 5** How an ultrasound image is made: pulse, echoes, A-mode, B-mode build-up (isometric tissue block, realistic RUQ scan) · [SVG](figures/fig5_pulse_echo_bmode.svg) · [PNG](figures/fig5_pulse_echo_bmode.png) | Teaching; methods background |
| <img src="figures/fig6_hemoperitoneum_spread.svg" width="220"> | **Fig. 6** Where blood goes: splenic bleed filling the recesses, with LUQ/pelvic/RUQ windows turning positive · [SVG](figures/fig6_hemoperitoneum_spread.svg) · [PNG](figures/fig6_hemoperitoneum_spread.png) | Why serial scans and all windows matter |
| <img src="figures/fig7_lung_sliding_mmode.svg" width="220"> | **Fig. 7** Lung sliding vs pneumothorax: chest wall, B-mode, M-mode (seashore vs barcode) · [SVG](figures/fig7_lung_sliding_mmode.svg) · [PNG](figures/fig7_lung_sliding_mmode.png) | Thoracic eFAST; AI lung-sliding task |
| <img src="figures/fig8_robotic_efast_sequence.svg" width="220"> | **Fig. 8** Robotic eFAST concept: arm carries the probe through six windows; live image, checklist, force gauge · [SVG](figures/fig8_robotic_efast_sequence.svg) · [PNG](figures/fig8_robotic_efast_sequence.png) | Project concept / proposal figure |
| <img src="figures/fig9_shock_monitor.svg" width="220"> | **Fig. 9** Compensated to decompensated shock on the monitor, with trend curves across ATLS classes · [SVG](figures/fig9_shock_monitor.svg) · [PNG](figures/fig9_shock_monitor.png) | Rationale for physiological reserve (Module C) |
| <img src="figures/fig10_lethal_diamond.svg" width="220"> | **Fig. 10** The lethal diamond (isometric): hypothermia, acidosis, coagulopathy, hypocalcaemia · [SVG](figures/fig10_lethal_diamond.svg) · [PNG](figures/fig10_lethal_diamond.png) | Damage control resuscitation background |
| <img src="figures/fig11_tamponade.svg" width="220"> | **Fig. 11** Cardiac tamponade: pericardial blood and RV diastolic collapse on the subxiphoid view · [SVG](figures/fig11_tamponade.svg) · [PNG](figures/fig11_tamponade.png) | Pericardial window; obstructive shock |

The ultrasound panels are synthetic images drawn from shapes and noise (tools/us_render.py), not patient scans.

All figures are original illustrations made for this project, schematic and not to scale. Suggested legend credit: *"Original illustration, trauma_101 project."* To regenerate:

```bash
pip install playwright && python3 -m playwright install chromium   # PNG export only
python3 tools/gen_body5.py && python3 tools/make_figures.py && python3 tools/gen_circulation.py
for f in tools/gen_fig*.py; do python3 "$f"; done          # animated figures 5-11
python3 tools/gen_explorer_scans.py && python3 tools/embed_anim_figures.py && python3 tools/build_knowledge.py   # course + chapters
```

---

<sub><b>Disclaimer.</b> For research planning and teaching only; not clinical guidance. Figures quoted above come from published abstracts and summaries (full list in <a href="notes/references.md">notes/references.md</a>) and should be checked against the full texts before formal citation. Clinical content is pending review by the project's clinical co-investigators.<br>
<b>Licence.</b> No licence has been chosen yet; until one is added, all rights are reserved by the repository owner (see <a href="project/10-open-items.md">open items</a>).</sub>
