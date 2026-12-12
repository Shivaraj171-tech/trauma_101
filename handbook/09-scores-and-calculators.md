# 9. Scores and calculators

*Handbook chapter 9. Every score you are likely to meet in trauma hemorrhage papers, how to compute it, and what it is for. Machine-readable versions are in [`data/`](../data/README.md).*

> Point assignments marked ⚠ verify should be checked against the original publication before use in a study.

---

## 9.1 Overview

| Score | Purpose | Inputs available at | Output |
|---|---|---|---|
| GCS | Level of consciousness | Arrival | 3–15 |
| Shock index | Early shock | Arrival | Ratio |
| ABC | Need for massive transfusion | Arrival (needs FAST) | 0–4 |
| TASH | Probability of massive transfusion | After first labs + FAST + X-ray | 0–28 |
| McKenney hemoperitoneum score | Need for laparotomy | After FAST | Continuous |
| AIS / ISS / NISS | Anatomical injury severity | After full diagnosis (retrospective) | ISS 0–75 |
| RTS | Physiological severity | Arrival | 0–7.84 |
| TRISS | Probability of survival | After diagnosis | 0–1 |

## 9.2 Glasgow Coma Scale (GCS)

| Component | Response | Points |
|---|---|---|
| **Eye (E)** | Spontaneous | 4 |
| | To sound/speech | 3 |
| | To pressure/pain | 2 |
| | None | 1 |
| **Verbal (V)** | Orientated | 5 |
| | Confused | 4 |
| | Words | 3 |
| | Sounds | 2 |
| | None | 1 |
| **Motor (M)** | Obeys commands | 6 |
| | Localising | 5 |
| | Normal flexion (withdrawal) | 4 |
| | Abnormal flexion | 3 |
| | Extension | 2 |
| | None | 1 |

Total 3–15. Head injury severity: **mild 13–15, moderate 9–12, severe ≤ 8**. Report components (e.g. E2V3M5 = 10), and record "T" when intubated (verbal not testable).

## 9.3 Shock index

**SI = heart rate / systolic BP.**

| SI | Interpretation (approximate) |
|---|---|
| 0.5–0.7 | Normal |
| ≥ 0.9–1.0 | Associated with transfusion need (European guideline text) |
| ≥ 1.4 | Severe shock in some classifications (Mutschler et al.: groups < 0.6, 0.6–1.0, 1.0–1.4, ≥ 1.4) |

Variants: **modified shock index** (HR / MAP); **age shock index** (age × SI) for older adults; **paediatric age-adjusted SI** ⚠ verify cut-offs.

## 9.4 ABC score (Assessment of Blood Consumption)

| Criterion | Points |
|---|---|
| Penetrating mechanism | 1 |
| SBP ≤ 90 mmHg (ED arrival) | 1 |
| HR ≥ 120/min (ED arrival) | 1 |
| Positive FAST | 1 |

**≥ 2 → consider activating massive transfusion.** Simple, no labs. In the original 2009 single-centre study (596 patients), ABC ≥ 2 was 75% sensitive and 86% specific; a 2010 multicentre revalidation (1,604 patients) found sensitivity 75–90% and specificity 67–88% by centre. Other cohorts report lower sensitivity (e.g. 48% with 99% specificity). **Note FAST is one of the four inputs — this is a direct route by which the project's output enters a clinical decision.**

## 9.5 TASH score (Trauma Associated Severe Hemorrhage)

Developed from the German TraumaRegister (Yücel et al., J Trauma 2006). Range **0–28**; a logistic function converts points to probability of massive transfusion. **≥ 16 points ≈ > 50% probability**; ≥ 27 ≈ near-certain. In a large registry comparison TASH had the highest AUC (0.889) among six scores.

Point assignments from the original abstract (Yücel et al. 2006, PubMed 16766965):

| Variable | Category | Points |
|---|---|---|
| Systolic BP (mmHg) | < 100 | 4 |
| | 100–119 | 1 |
| Haemoglobin (g/dL) | < 7 | 8 |
| | 7 to < 9 | 6 |
| | 9 to < 10 | 4 |
| | 10 to < 11 | 3 |
| | 11 to < 12 | 2 |
| Intra-abdominal fluid (positive FAST) | present | 3 |
| Complex long-bone and/or pelvic fracture | AIS 3–4 | 3 |
| | AIS 5 | 6 |
| Heart rate | > 120 | 2 |
| Base excess (mmol/L) | < −10 | 4 |
| | < −6 | 3 |
| | < −2 | 1 |
| Sex | male | 1 |

Maximum = 4 + 8 + 3 + 6 + 2 + 4 + 1 = **28**. Bedside calculators (e.g. MDCalc) phrase the fracture item as "clinically unstable pelvic fracture" (6) and "open or dislocated femur fracture" (3) — a practical translation of the AIS-based variable; check which version a paper used.

## 9.6 Other massive transfusion prediction tools

| Score | Inputs (summary) | Note |
|---|---|---|
| PWH (Prince of Wales Hospital / Rainer) score | HR ≥ 120 (1), SBP ≤ 90 (3), GCS ≤ 8 (1), displaced pelvic fracture (1), CT or FAST fluid (2), base deficit > 5 (1), Hb ≤ 7 g/dL (10) or 7.1–10 (1) | Score > 6: sensitivity 31.5%, specificity 99.7% in one summary |
| TICCS / mTICCS | Trauma team activation, SBP < 90 at any time, extent of injuries | mTICCS > 5: sensitivity 77.5%, specificity 74.0% (one validation) |
| Shock index ≥ 1 | — | Simple screen |
| Critical administration threshold (≥ 3 units RBC in 1 h) | — | Dynamic definition of massive transfusion |
| ROTEM EXTEM A5 < 35 mm | Viscoelastic | High NPV for massive transfusion in one large study |

Most were developed **before** modern balanced resuscitation; their calibration in current practice is uncertain.

## 9.7 McKenney hemoperitoneum score (ultrasound)

**Score = depth (cm) of the largest fluid pocket (anterior–posterior) + 1 for each additional positive area.**

- Example: 2.2 cm in Morison's pouch + fluid in the pelvis → 3.2.
- **≥ 3:** 40 of 46 (87%) required therapeutic laparotomy in the prospective validation; < 3: 46 of 54 (85%) did not.

This is the most directly automatable score for an AI eFAST system.

## 9.8 Anatomical severity: AIS, ISS, NISS

**AIS (Abbreviated Injury Scale):** each injury coded 1 (minor) to 6 (maximal, currently untreatable) by body region, using a licensed dictionary (AIS 2005 / update 2008 and later; maintained by the AAAM ⚠ verify current version).

**ISS (Injury Severity Score):**

```
ISS = A² + B² + C²
```
where A, B, C are the highest AIS scores in the **three most severely injured of six ISS body regions** (head/neck, face, chest, abdomen/pelvic contents, extremities/pelvic girdle, external). Range 0–75. **Any AIS 6 → ISS = 75 automatically.**

- Example: AIS 4 (chest), AIS 3 (abdomen), AIS 2 (limb) → 16 + 9 + 4 = **29**.
- **ISS > 15 is the common definition of "major trauma".**
- Roy et al. 2017 (India) found preventable death rates of 71% (mild ISS), 56% (moderate), 60% (severe), 44% (profound).

**NISS (New ISS):** sum of squares of the three highest AIS scores **regardless of region** — better captures multiple injuries in one region.

## 9.9 Physiological severity: RTS

**Revised Trauma Score** uses coded values (0–4) of GCS, SBP and respiratory rate:

| Coded value | GCS | SBP (mmHg) | RR (/min) |
|---|---|---|---|
| 4 | 13–15 | > 89 | 10–29 |
| 3 | 9–12 | 76–89 | > 29 |
| 2 | 6–8 | 50–75 | 6–9 |
| 1 | 4–5 | 1–49 | 1–5 |
| 0 | 3 | 0 | 0 |

```
RTS = 0.9368 × GCS_c + 0.7326 × SBP_c + 0.2908 × RR_c        (range 0 to 7.8408)
```

The unweighted sum of coded values (0–12) is used for triage ("T-RTS").

## 9.10 Probability of survival: TRISS

```
b  = b0 + b1·RTS + b2·ISS + b3·AgeIndex        (AgeIndex = 0 if age ≤ 54, 1 if ≥ 55)
Ps = 1 / (1 + e^(−b))
```

Coefficients differ for **blunt** and **penetrating** injury and have been revised over time (MTOS coefficients, later NTDB re-derivations) ⚠ verify the coefficient set you use. TRISS is used for audit: deaths with high Ps are reviewed as potentially preventable — the method behind studies like Roy et al. 2017.

## 9.11 Other numbers you will meet

| Measure | Formula / definition |
|---|---|
| MAP | ≈ DBP + (SBP − DBP)/3 |
| Pulse pressure | SBP − DBP (narrow if < ~30–40 mmHg) |
| Base deficit | Amount of base needed to bring blood to normal pH at normal PaCO₂; reported as negative base excess |
| Lactate clearance | (Lactate₀ − Lactateₜ)/Lactate₀ × 100% |
| Estimated blood loss (very rough) | % loss × blood volume (blood volume ≈ 70 mL/kg); clinical estimates are notoriously poor |

## 9.12 Using scores in the project

1. **ABC and McKenney** include ultrasound inputs → the system can compute them automatically and show them.
2. **ISS / NISS** are outcome descriptors for your study population (report the distribution).
3. **TRISS Ps** lets you compare your cohort's mortality to expected.
4. **Shock index and its trend** are baselines that any physiological model must beat.

---

**Sources and further reading**

- ABC score: Nunez TC et al. J Trauma 2009; calculator: https://www.mdcalc.com/calc/1228/abc-score-massive-transfusion
- Yücel N et al. Trauma Associated Severe Hemorrhage (TASH)-Score. J Trauma 2006;60(6):1228–1236. https://pubmed.ncbi.nlm.nih.gov/16766965
- Brockamp T et al. Comparison of the predictive performance of massive transfusion scores (TASH AUC 0.889). Crit Care 2012. https://link.springer.com/doi/10.1186/cc11432
- Review of 14 hemorrhage prediction scores. Arch Trauma Res 2016. https://pmc.ncbi.nlm.nih.gov/articles/PMC5251191
- mTICCS validation. J Clin Med 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC7230969
- McKenney KL et al. J Trauma 2001;50:650–655. https://core.ac.uk/download/357346564.pdf
- Baker SP et al. The Injury Severity Score. J Trauma 1974 (original ISS paper).
- Champion HR et al. A revision of the Trauma Score. J Trauma 1989 (RTS).
- Boyd CR et al. Evaluating trauma care: the TRISS method. J Trauma 1987.

[← Special populations](./08-special-populations.md) · [Handbook index](./README.md) · [Next: Labs and monitoring →](./10-labs-and-monitoring.md)
