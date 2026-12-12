# 11. Engineering primer: robotic ultrasound, AI and physiological sensing

*Handbook chapter 11. The technical side of the project, mapped to the clinical facts in chapters 1–10. Library and API names are deliberately avoided; check current documentation for any tool you choose.*

---

## 11.1 The engineering problem in one table

| Clinical need | Engineering task | Chapter refs |
|---|---|---|
| Get a diagnostic image at six windows, fast, without a skilled sonographer | Robot localisation + force-controlled probe placement + image-quality feedback | 1, 3, 4 |
| Decide if there is fluid, and how much | Video classification / segmentation; quantification | 3, 4, 7 |
| Detect pneumothorax and pericardial fluid | Temporal analysis of pleural motion; cardiac segmentation | 5 |
| Detect bleeding not visible on FAST, earlier than BP | Waveform-based reserve estimation | 2, 10 |
| Fit into the resuscitation without slowing it | Human factors, workflow integration, safety | 6 |

## 11.2 Robotic ultrasound

### 11.2.1 Levels of autonomy

| Level | Description | Example |
|---|---|---|
| Teleoperated | Remote sonographer moves the robot | Tele-echography systems |
| Assisted / shared control | Human chooses target; robot holds force, compensates breathing, keeps contact | "Cooperative" control |
| Supervised autonomy | Robot plans and executes the scan; human approves each step and can stop | Likely target for this project |
| Full autonomy | No human in the loop | Not appropriate in this setting |

### 11.2.2 Pipeline

1. **Perception of the patient:** RGB-D camera over the trolley → point cloud of the torso → body landmarks (sternum, umbilicus, costal margin, axillary lines) → registration to a body model or atlas.
2. **Target planning:** map six eFAST windows to probe poses (position + orientation). The project's illustration gives approximate window positions ([`data/efast_windows.csv`](../data/efast_windows.csv)); real targets come from landmark rules (e.g. RUQ: mid-axillary line, 8th–11th intercostal spaces).
3. **Approach and contact:** move to a pre-contact pose, then approach along the surface normal under **force control** until a target contact force is reached.
4. **Image-based refinement (visual servoing):** adjust tilt, rotation and slide to optimise an image-quality score or to bring a target structure (kidney, liver tip, bladder) into a reference position.
5. **Sweep:** controlled fan or slide through the space; record a clip with probe poses.
6. **Repeat** for each window; return to a safe pose.

<p align="center"><img src="../figures/fig8_robotic_efast_sequence.svg" alt="Concept: depth camera plans the windows; the arm places the probe under force control; the clinician approves each window. Synthetic images." width="100%"></p>

*Animated figure. Concept: depth camera plans the windows; the arm places the probe under force control; the clinician approves each window. Synthetic images. PNG still: [`figures/fig8_robotic_efast_sequence.png`](../figures/fig8_robotic_efast_sequence.png).*

### 11.2.3 Control

| Topic | Notes |
|---|---|
| **Impedance / admittance control** | Make the robot behave like a spring-damper at the probe; stable contact on soft, moving tissue |
| **Force targets** | Sonographers apply forces on the order of a few to ~20 N in abdominal scanning in published measurements ⚠ verify against literature and measure your own clinicians' forces; trauma patients may have painful injuries (fractures, organ injury) → lower limits |
| **Respiratory motion** | Liver and spleen move several cm with breathing; options: gate acquisition to breathing phase, track motion, or sweep through the whole cycle |
| **Rib avoidance** | Detect rib shadows in the image; rotate the probe to align with the intercostal space |
| **Gel and contact loss** | Detect loss of contact from the image (sudden dark image) and force drop |
| **Workspace** | Trauma bay is crowded; collision checking against staff and equipment; robot must be moved out quickly |

### 11.2.4 Safety requirements (draft engineering list)

- Hardware force limit independent of software; mechanically compliant end effector or breakaway mount.
- Emergency stop reachable by any team member; dead-man/approve-to-move.
- Speed limits near the patient; no motion over the airway, face or neck.
- Probe surface temperature and acoustic output within IEC 60601-2-37 limits (scanner responsibility, but dwell time is the robot's).
- Defined behaviour during CPR, defibrillation, patient movement and log roll (stop and retract).
- Logging of all motion, forces, images and operator commands.

### 11.2.5 State of the art (selected)

| Work | Contribution |
|---|---|
| Jiang, Salcudean, Navab (Med Image Anal 2023; arXiv 2307.05545) | Review of robotic ultrasound: control, autonomy, applications |
| Semi-autonomous remote trauma assessment (IEEE BIBE 2019) | Computed FAST probe positions on a phantom; ~0.94 ± 0.18 cm localisation |
| Autonomous eFAST by learning from demonstrations (ResearchGate 261353145) | Learning scan trajectories from expert demonstrations |
| Learning from videos (your existing direction) | Imitation learning from recorded expert scans; needs pose + image pairs |

Full list: [`data/technology_evidence.csv`](../data/technology_evidence.csv).

## 11.3 AI for eFAST images

### 11.3.1 Tasks, from easiest to hardest

| Task | Output | Notes |
|---|---|---|
| View classification | Which window (RUQ, LUQ, pelvis, cardiac, lung) | Also used for robot feedback |
| Adequacy / quality | Adequate / inadequate (+ reasons) | Essential: inadequate must not become "negative" |
| Free fluid detection (per clip) | Present / absent + probability | Core task |
| Free fluid localisation / segmentation | Mask; which recess | Enables depth measurement and scores |
| Quantification | Depth, area, hemoperitoneum score | Clinically meaningful graded output |
| Lung sliding | Present / absent / lung point | Video (temporal) task |
| Pericardial effusion | Present / absent; size | Fat pad confusion |
| Change detection (serial) | Increasing / stable | Needs pose-matched repeated scans |

### 11.3.2 Model families (general)

- **Frame-level CNNs or vision transformers** with clip-level aggregation (max or attention pooling over frames).
- **Video models** (3D convolutions, temporal transformers) — needed for lung sliding and useful for fluid in sweeps.
- **Segmentation networks** (U-Net–type encoder–decoders) for fluid masks and organ boundaries.
- **Self-supervised pretraining** on unlabelled ultrasound clips to reduce label needs.
- **Foundation models** for ultrasound are emerging; check licences and whether they include trauma views ⚠ verify current options.

### 11.3.3 Specific difficulties

| Difficulty | Mitigation |
|---|---|
| Little public data; no open human eFAST dataset found | Local collection; phantoms; animal data; synthetic data from simulators; self-supervision |
| Class imbalance (few positives) | Stratified sampling; patient-level splits; report PR curves as well as ROC |
| Mimics (fat, seminal vesicles, gallbladder, bowel, physiological fluid) | Include them deliberately in training and test sets; per-mimic error analysis |
| Clotted blood not anechoic | Label clotted hemoperitoneum explicitly |
| Device and preset variation | Record settings; multi-device training; augmentation of gain/contrast/speckle |
| Robot-acquired vs human-acquired images differ | Train on robot-acquired data or adapt domains |
| Label noise | Two readers + adjudication; reference standard from CT/surgery where possible |
| Leakage | Split by patient (and by time/site for external validation) |

### 11.3.4 Metrics

| Metric | Why |
|---|---|
| Sensitivity, specificity (with 95% CI) | Clinical standard; report at a pre-specified operating point |
| AUROC and AUPRC | Threshold-free; PR more informative with few positives |
| Calibration (reliability plot, Brier score) | Probabilities must mean what they say |
| Per-window and per-subgroup results | Sex, BMI, pregnancy, mechanism |
| Inadequate-view rate | A model that refuses too often is not useful |
| Dice / IoU (segmentation) | Plus error in fluid depth (mm) |
| Time to result | Clinical workflow constraint |

## 11.4 Physiological module (Module C)

### 11.4.1 Approach options

| Approach | Description | Pros / cons |
|---|---|---|
| Rule-based indices | Shock index, pulse pressure, their trends | Simple, explainable; weak early sensitivity |
| Feature-based ML | Engineered waveform features → classifier/regressor | Explainable; needs good features |
| End-to-end deep learning on waveforms | 1D CNN / transformer on raw segments | Powerful; needs data; harder to explain |
| Compensatory reserve type models | Trained on lower-body negative pressure (LBNP) experiments to estimate reserve | Physiologically grounded; LBNP data not public in general ⚠ verify |

### 11.4.2 Data sources

- **VitalDB** (6,388 surgical cases, arterial and PPG waveforms, CC BY 4.0) — surgical bleeding and hypotension, not trauma.
- Other PhysioNet waveform databases.
- Local trauma recordings (essential for validation).

### 11.4.3 Labels

Clinically significant hemorrhage: transfusion ≥ N units within T hours, life-saving intervention (surgery, embolisation, REBOA), death from hemorrhage. **Choose and pre-register the definition.**

## 11.5 Fusion

- Start simple and transparent: e.g. risk level rises if any abdominal window is positive **or** reserve < 30% **or** reserve falls by more than X% in Y minutes.
- Learned fusion (e.g. logistic regression on module outputs, then more complex models) only once each module is validated.
- Always display the evidence: the positive clip with overlay, and the reserve trend.

## 11.6 Human factors and workflow

| Question | Why it matters |
|---|---|
| Where does the robot sit, and how fast can it be removed? | The team needs access to airway, chest and limbs |
| Who operates and approves it? | The team leader is overloaded; a dedicated operator may be needed |
| How are results shown? | Large, simple, glanceable; avoid alarm fatigue |
| What happens when the AI says "inadequate"? | Clear fallback: human scan |
| Training needs? | Short; staff rotate frequently |

Usability engineering under IEC 62366-1 should start with observation in the real trauma bay.

## 11.7 Simulation and testing assets

| Asset | Use |
|---|---|
| Commercial FAST phantoms with fluid inserts ⚠ verify vendors and specifications | Bench testing of robot and AI |
| Home-made phantoms (gelatin/agar with fluid pockets) | Cheap iteration; acoustic properties approximate |
| Ultrasound simulators (ray-tracing / convolution-based) | Synthetic training data; domain gap |
| Animal models (porcine hemorrhage models are common in trauma research) | Realistic bleeding dynamics; ethics approval needed |
| Healthy volunteers | Robot safety and image quality; negative scans only (unless peritoneal dialysis patients are studied — used in some FAST research as a model of known fluid volumes ⚠ verify) |

## 11.8 Engineering checklist

- [ ] Define the six target windows by anatomical rules, not by fixed coordinates.
- [ ] Measure expert force and pose during real eFAST scans (instrumented probe).
- [ ] Specify sweep patterns per window (covering all sub-areas in Chapter 4).
- [ ] Log probe pose, force, scanner settings and timestamps with every clip.
- [ ] Build a view-quality model first; use it for both robot feedback and AI gating.
- [ ] Collect mimic-rich negatives.
- [ ] Treat "inadequate" as a first-class output.
- [ ] Synchronise all clocks.
- [ ] Pre-register labels, metrics and subgroup analyses.

---

**Sources and further reading**

- Jiang Z, Salcudean SE, Navab N. Robotic ultrasound imaging: state-of-the-art and future perspectives. Med Image Anal 2023. https://arxiv.org/abs/2307.05545v2
- Semi-autonomous remote trauma assessment (IEEE BIBE 2019). https://ieeexplore.ieee.org/document/8941790/
- Cheng CY et al. Deep learning for free fluid in Morison's pouch. Front Med 2021;8:707437. https://pubmed.ncbi.nlm.nih.gov/34631730/
- BMC Medical Imaging 2026 scoping review of AI in trauma ultrasound. https://link.springer.com/article/10.1186/s12880-026-02603-w
- VitalDB. https://physionet.org/content/vitaldb/
- Convertino VA and colleagues, compensatory reserve (see Chapter 2 sources).

[← Labs and monitoring](./10-labs-and-monitoring.md) · [Handbook index](./README.md) · [Next: Evidence and statistics →](./12-evidence-and-statistics.md)
