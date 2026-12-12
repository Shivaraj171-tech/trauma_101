# 10. Laboratory tests and bedside monitoring

*Handbook chapter 10. What each test and monitor measures, normal ranges, how it behaves in hemorrhage, and its pitfalls. Includes the signals that Module C would use.*

> Reference ranges differ between laboratories and analysers. The values below are typical adult values for orientation ⚠ verify against your hospital laboratory.

---

## 10.1 Blood gas (arterial or venous)

| Measure | Typical normal | In hemorrhagic shock | Notes |
|---|---|---|---|
| pH | 7.35–7.45 | Falls (metabolic acidosis) | Venous pH is slightly lower than arterial |
| PaCO₂ | 35–45 mmHg (4.7–6.0 kPa) | Falls (compensatory hyperventilation) unless ventilation fails | |
| PaO₂ | 80–100 mmHg on air | Variable | Venous PO₂ not useful for oxygenation |
| HCO₃⁻ | 22–26 mmol/L | Falls | |
| **Base excess / deficit** | −2 to +2 mmol/L | Base deficit grows (e.g. −6, −10) | Used in ATLS classes and TASH |
| **Lactate** | < 2 mmol/L | Rises with anaerobic metabolism | Also raised by seizures, adrenaline, alcohol (variable), liver failure; clearance over hours predicts survival |
| Ionised calcium | ~1.1–1.3 mmol/L | Falls with citrate from transfusion | Part of the "lethal diamond" |
| Haemoglobin (on gas) | Similar to lab Hb | Falls late | Quick bedside trend |
| Glucose | | Often high (stress) | Check in altered consciousness |
| Potassium | 3.5–5.0 mmol/L | Can rise with acidosis, tissue injury, old blood | Hyperkalaemia risk with massive transfusion |

**Why lactate and base deficit matter:** they reflect the **tissue-level** oxygen debt that blood pressure hides. The European guideline recommends lactate (or base deficit) to estimate and monitor bleeding and shock (Rec. 10).

## 10.2 Full blood count

| Measure | Normal (approx.) | In bleeding |
|---|---|---|
| Hb | Men 13–17, women 12–15 g/dL | Initially normal; falls with hemodilution and fluids |
| Haematocrit | Men ~40–50%, women ~36–46% | As Hb |
| Platelets | 150–400 × 10⁹/L | Fall with consumption and dilution; target > 50 (> 100 in TBI) during bleeding |
| White cells | 4–11 × 10⁹/L | Often raised from stress (demargination) |

## 10.3 Coagulation tests

| Test | Measures | Normal | Trauma relevance |
|---|---|---|---|
| **PT / INR** | Extrinsic + common pathway | PT ~11–13.5 s; INR ~0.9–1.2 | PT ratio > 1.2 → traumatic coagulopathy; > 1.5 severe (European guideline text) |
| **APTT** | Intrinsic + common pathway | ~25–35 s | > 1.5× normal guides FFP (Rec. 27) |
| **Fibrinogen (Clauss)** | Fibrinogen level | ~2–4 g/L | ≤ 1.5 g/L → replace (Rec. 29); first factor to fall |
| D-dimer | Fibrin breakdown | Low | Very high in trauma; not used for decisions here |
| Thrombin time | Fibrinogen function; dabigatran | | Diluted TT measures dabigatran |
| Anti-Xa | Heparin, apixaban, rivaroxaban effect | | Drug-specific calibration |

**Limitations:** plasma-based, done at 37 °C (so they miss hypothermia effects), do not measure platelet function or fibrinolysis well, and take 30–60 minutes or more from sampling.

## 10.4 Viscoelastic haemostatic assays (VHA): ROTEM and TEG

They measure the **mechanical strength of a forming clot in whole blood over time**.

| ROTEM parameter | Meaning | TEG equivalent (roughly) |
|---|---|---|
| CT (clotting time) | Time to start of clot | R time |
| CFT (clot formation time) / α angle | Speed of clot build-up | K time / α angle |
| A5, A10 (amplitude at 5, 10 min) | Early clot firmness | — |
| MCF (maximum clot firmness) | Final strength | MA |
| LI30 / ML (lysis index / maximum lysis) | Fibrinolysis | LY30 |

**Assays (ROTEM):**

| Assay | Activator / modifier | What it tells you |
|---|---|---|
| EXTEM | Tissue factor | Overall extrinsic clotting |
| INTEM | Contact activator | Intrinsic pathway; heparin effect |
| **FIBTEM** | Tissue factor + platelet inhibitor | **Fibrinogen contribution** to clot strength |
| APTEM | Tissue factor + antifibrinolytic | Confirms hyperfibrinolysis if it corrects |
| HEPTEM | Intrinsic + heparinase | Heparin effect |

**Thresholds from trauma studies (examples, not universal):**

| Finding | Threshold reported | Source |
|---|---|---|
| Predicting massive transfusion | EXTEM A5 < 35 mm: sensitivity 95%, specificity 83%, NPV 100% | 1,146 trauma patients (PMC6120456) |
| Acute traumatic coagulopathy | EXTEM CA5 ≤ 37 mm; FIBTEM CA5 ≤ 8 mm | 808 patients (PMC4374411) |
| Predicting massive transfusion | EXTEM CA5 ≤ 40 mm; FIBTEM CA5 ≤ 9 mm | Same study |
| Hypofibrinogenaemia | FIBTEM CA5 10 mm (70% sensitivity) | Multicentre data-driven algorithm (Oxford) |

Values depend on device generation (ROTEM delta vs sigma; TEG 5000 vs 6s) ⚠ verify locally.

## 10.5 Other blood tests in trauma

| Test | Why |
|---|---|
| Group and screen / crossmatch | Blood compatibility |
| β-hCG | Pregnancy in women of reproductive age |
| Urea, creatinine | Baseline kidney function; contrast risk |
| Amylase / lipase | Pancreatic injury (insensitive early) |
| Liver enzymes | Liver injury |
| Creatine kinase | Muscle injury (crush, rhabdomyolysis) |
| Ethanol / toxicology | Altered consciousness |
| Kleihauer–Betke | Fetomaternal haemorrhage |

## 10.6 Bedside monitoring

| Monitor | What it gives | Hemorrhage relevance | Pitfalls |
|---|---|---|---|
| **ECG** | Heart rate, rhythm | Tachycardia; arrhythmia | Motion artefact; electrode contact |
| **Non-invasive BP (cuff, oscillometric)** | Intermittent SBP/DBP/MAP | Late signs; intermittent (every 2–5 min) | Inaccurate in shock, arrhythmia, wrong cuff size |
| **Invasive arterial line** | Continuous waveform, beat-to-beat pressure | **Best signal for waveform analysis (Module C)**; also for blood gases | Needs placement (time, skill); damping and resonance artefacts; zeroing |
| **Pulse oximetry (SpO₂ + PPG waveform)** | Oxygen saturation; plethysmograph | PPG amplitude and shape change with vasoconstriction and volume; **non-invasive alternative for Module C** | Poor signal with cold peripheries and vasoconstriction (exactly in shock); motion; nail polish; ambient light |
| **Capnography (EtCO₂)** | Exhaled CO₂ | Falls when cardiac output falls (in ventilated patients) | Depends on ventilation |
| **Temperature** | Core temp | Hypothermia | Measure core (oesophageal, bladder) |
| **Urine output (catheter)** | mL/kg/h | Kidney perfusion; target ~0.5 mL/kg/h adult | Hourly; late |
| **Capillary refill time** | Seconds to refill after pressure | > ~2–3 s suggests poor perfusion | Affected by cold, ambient light, observer |

## 10.7 Dynamic indices of volume status

These come from **heart–lung interaction** in **mechanically ventilated** patients:

| Index | Definition | Typical "fluid responsive" threshold |
|---|---|---|
| Pulse pressure variation (PPV) | (PPmax − PPmin) / mean PP over a breath | > 12–13% predicts response; a "grey zone" of roughly 9–13% (some studies 4–17%) is inconclusive |
| Stroke volume variation (SVV) | Similar, using estimated stroke volume | about 10–12% (device-dependent; same validity conditions) |
| Pleth variability index (PVI) | From PPG amplitude | Device-specific |

**Conditions for validity:** controlled ventilation, tidal volume about 8 mL/kg or more, sinus rhythm, closed chest. Many trauma patients don't meet these conditions — a known limitation. **Compensatory reserve** methods (Chapter 2.7) aim to work in spontaneously breathing patients.

## 10.8 Signals for Module C: what to record and why

| Signal | Sample rate (typical for analysis) | Use |
|---|---|---|
| Arterial blood pressure waveform | 100–500 Hz | Beat-to-beat features, pulse contour, reserve estimate |
| PPG | 100–500 Hz | Non-invasive reserve estimate; perfusion index |
| ECG | 250–500 Hz | Beat detection, HR, HRV, timing for pulse transit time |
| Respiratory (impedance or capnography) | 25–100 Hz | Breathing rate; heart–lung interaction |
| Spot vitals, labs, interventions with timestamps | Event | Labels and covariates |

Sample rates are typical values used in public waveform databases ⚠ verify the rate your monitors can export. **Clock synchronisation** between the ultrasound, robot, monitor and clinical records is a frequent practical problem — fix it before collecting data.

### Common waveform features

- Heart rate, systolic/diastolic/mean pressure, **pulse pressure**.
- **Dicrotic notch** position and depth (reflects vascular tone and wave reflection).
- Upstroke slope (dP/dt max), area under systolic portion.
- Beat-to-beat variability and respiratory variation.
- PPG amplitude (perfusion index) and its variability.
- Pulse transit/arrival time (ECG R-wave to pulse arrival).

Deep learning models can learn features directly from waveform segments; the published compensatory reserve approach uses whole-waveform features learned from lower-body negative pressure data.

## 10.9 Pitfalls summary

1. A **normal Hb** early does not exclude bleeding.
2. A **normal lactate** does not exclude bleeding (early, or in compensated shock); a **high lactate** has other causes.
3. **Standard coagulation tests are slow** and miss fibrinolysis and hypothermia.
4. **Cuff BP** is intermittent and unreliable in shock.
5. **PPG** fails exactly when vasoconstriction is strongest.
6. **Dynamic indices** need conditions that trauma patients often don't meet.

---

**Sources and further reading**

- Rossaint R et al. European guideline 2023 (Recs 9–11, 16, 26–31). https://pmc.ncbi.nlm.nih.gov/articles/PMC9977110/
- Using ROTEM EXTEM A5 to predict massive transfusion: 1,146 patients. https://pmc.ncbi.nlm.nih.gov/articles/PMC6120456
- ROTEM CA5 for ATC and massive transfusion: 808 patients. https://pmc.ncbi.nlm.nih.gov/articles/PMC4374411
- Systematic review of ROTEM values in trauma. https://pmc.ncbi.nlm.nih.gov/articles/PMC5048662
- Data-driven ROTEM and TEG algorithms for trauma hemorrhage. https://www.rdm.ox.ac.uk/publications/854579
- VitalDB open dataset (waveforms). https://physionet.org/content/vitaldb/

- Biais M et al. PPV grey zone in ventilated ICU patients. Crit Care 2014;18:587. https://link.springer.com/10.1186/s13054-014-0587-9
- Yang X, Du B. PPV meta-analysis. Crit Care 2014. https://pmc.ncbi.nlm.nih.gov/articles/PMC4258282
[← Scores](./09-scores-and-calculators.md) · [Handbook index](./README.md) · [Next: Engineering primer →](./11-engineering-primer.md)
