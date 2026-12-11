# 12. Evidence and statistics for diagnostic systems

*Handbook chapter 12. How to read and produce evidence for a diagnostic device: accuracy measures, Bayes, worked eFAST examples, study designs, biases, and sample size.*

---

## 12.1 The 2 × 2 table

|  | Disease present | Disease absent |
|---|---|---|
| **Test positive** | True positive (TP) | False positive (FP) |
| **Test negative** | False negative (FN) | True negative (TN) |

| Measure | Formula | Meaning | Depends on prevalence? |
|---|---|---|---|
| Sensitivity | TP / (TP + FN) | Of those with disease, fraction detected | No (in principle) |
| Specificity | TN / (TN + FP) | Of those without, fraction correctly negative | No (in principle) |
| PPV | TP / (TP + FP) | If positive, probability of disease | **Yes** |
| NPV | TN / (TN + FN) | If negative, probability of no disease | **Yes** |
| LR+ | Sens / (1 − Spec) | How much a positive raises the odds | No |
| LR− | (1 − Sens) / Spec | How much a negative lowers the odds | No |
| Accuracy | (TP + TN) / all | Overall agreement | Yes — misleading with imbalance |

Rules of thumb: LR+ > 10 or LR− < 0.1 change probability a lot; LR between 0.5 and 2 barely changes it.

"SpPIn / SnNOut": a highly **Sp**ecific test, when **P**ositive, rules **In**; a highly **S**e**n**sitive test, when **N**egative, rules **Out**. FAST is the first kind.

## 12.2 Worked example: what a FAST result means

Assume FAST sensitivity 0.75 and specificity 0.98 for hemoperitoneum (in the range of published values; see [`data/efast_performance.csv`](../data/efast_performance.csv)).

- LR+ = 0.75 / 0.02 = **37.5**
- LR− = 0.25 / 0.98 = **0.255**

**Pre-test probability 20%** (pre-test odds = 0.20/0.80 = 0.25):

| Result | Post-test odds | Post-test probability |
|---|---|---|
| Positive | 0.25 × 37.5 = 9.375 | 9.375 / 10.375 = **90%** |
| Negative | 0.25 × 0.255 = 0.064 | 0.064 / 1.064 = **6%** |

**Pre-test probability 60%** (unstable patient, high-energy mechanism; odds = 1.5):

| Result | Post-test probability |
|---|---|
| Positive | 1.5 × 37.5 = 56.25 → **98%** |
| Negative | 1.5 × 0.255 = 0.38 → **28%** |

**Lesson:** in a high-risk patient, a **negative FAST still leaves a substantial probability** (here 28%) of hemoperitoneum. This is why clinicians repeat the scan, look elsewhere, or go to CT. An AI system that raises sensitivity from 0.75 to 0.90 at the same specificity would bring LR− to 0.10 and the post-test probability in that patient to about 13%.

## 12.3 ROC, PR and operating points

- **ROC curve:** sensitivity vs (1 − specificity) across thresholds. AUROC = probability a random positive scores above a random negative.
- **PR curve:** precision (PPV) vs recall (sensitivity). More informative when positives are rare.
- **Operating point:** the threshold actually used. Choose it **before** the test set is seen, based on clinical consequences (for a triage tool, favour sensitivity; for a "go to theatre" tool, favour specificity).
- **Confidence intervals:** Wilson or Clopper–Pearson for proportions; DeLong or bootstrap for AUROC.

## 12.4 Calibration

A model that outputs "0.8" should be right about 80% of the time for such cases.

- Reliability (calibration) plot: predicted vs observed probability in bins.
- Calibration slope and intercept; Brier score.
- Recalibrate on local data before deployment (populations differ).

## 12.5 Agreement between readers

| Statistic | Use |
|---|---|
| Cohen's kappa | Two readers, categorical |
| Fleiss' kappa | More than two readers |
| Intraclass correlation (ICC) | Continuous measures (e.g. fluid depth) |
| Bland–Altman plot | Agreement between two continuous methods (e.g. AI depth vs expert depth) |

Kappa interpretation is conventional (e.g. 0.61–0.80 "substantial") but arbitrary. Report the human inter-reader agreement — it sets a ceiling on what AI accuracy against a human reference can mean.

## 12.6 Study designs

| Design | Question answered | Example in this project |
|---|---|---|
| Phantom / bench study | Does it work technically? | Robot localisation error, detection on phantom |
| Retrospective diagnostic accuracy | How accurate on existing data? | AI on archived eFAST clips |
| Prospective diagnostic accuracy (cross-sectional) | How accurate in consecutive real patients? | AI vs reference standard, STARD |
| Prospective observational "silent" deployment | Accuracy + workflow without affecting care | Outputs hidden from team |
| Randomised controlled trial | Does using it improve outcomes? | Time to hemorrhage control, mortality |
| Stepped-wedge cluster trial | Same, when rollout is staged across sites | Multi-hospital rollout |
| Prediction model development + validation | Risk model performance | Reserve model, TRIPOD+AI |

## 12.7 Biases that matter most here

| Bias | What happens | Example | Mitigation |
|---|---|---|---|
| **Spectrum bias** | Test performs differently in different patient mixes | Only severe cases → inflated sensitivity | Consecutive enrolment of the intended population |
| **Verification (work-up) bias** | Not all patients get the reference test, and who gets it depends on the index test | Only FAST-positive patients get CT | Reference standard for all, or composite including follow-up |
| **Incorporation bias** | Index test is part of the reference standard | FAST used in the definition of "hemorrhage" | Keep them independent |
| **Review bias** | Reader of one test knows the other's result | Radiologist sees FAST result | Blinding |
| **Data leakage** | Same patient in train and test | Frames split randomly | Patient-level split |
| **Selection of "good" clips** | Only high-quality images used | Curated dataset | Include all clips, report inadequate rate |
| **Temporal drift** | Practice, devices change | Old data | Temporal validation |
| **Overfitting the test set** | Many tries on the same test set | Repeated tuning | Lock test set; pre-register |

## 12.8 Sample size for a diagnostic accuracy study

**Buderer's approach (sensitivity):**

```
n_diseased = Z² × Se × (1 − Se) / d²
n_total    = n_diseased / prevalence
```

Example: expected sensitivity 0.90, desired 95% CI half-width d = 0.05, Z = 1.96:

- n_diseased = 3.8416 × 0.09 / 0.0025 = **138.3 → 139 positives**
- If prevalence of hemoperitoneum among scanned patients is 20%: n_total = 139 / 0.20 = **695 patients**

Same formula with specificity and (1 − prevalence) for the negatives. Take the larger total. If testing a hypothesis (e.g. AI sensitivity > human sensitivity), use a power calculation for paired proportions (McNemar) instead. **A statistician should finalise this**; prevalence in your hospital is the key unknown.

For prediction models, the **Riley et al.** criteria set minimum sample sizes from the number of predictors, outcome prevalence and expected performance ⚠ verify the current recommended method and software.

## 12.9 Reporting guidelines

| Guideline | For |
|---|---|
| **STARD 2015** | Diagnostic accuracy studies |
| **STARD-AI** | AI diagnostic accuracy (published extension ⚠ verify status) |
| **TRIPOD+AI** | Prediction models including machine learning |
| **CLAIM** | Checklist for AI in medical imaging |
| **CONSORT-AI / SPIRIT-AI** | Trials and protocols involving AI |
| **DECIDE-AI** | Early-stage clinical evaluation of AI decision support |
| **PROBAST(+AI)** | Risk of bias in prediction model studies |
| **QUADAS-2** | Risk of bias in diagnostic accuracy studies (for systematic reviews) |

All are available through the EQUATOR Network.

## 12.10 Reading a paper quickly: checklist

1. Who were the patients (consecutive? stable/unstable? blunt/penetrating? children?).
2. What was the reference standard, and did everyone get it?
3. Were readers blinded?
4. How were inadequate scans handled?
5. Patient-level split? External validation?
6. Sensitivity and specificity **with confidence intervals**, at a pre-specified threshold?
7. Calibration reported?
8. Subgroups?
9. Does the outcome matter clinically (fluid presence vs need for intervention)?

---

**Sources and further reading**

- EQUATOR Network (all reporting guidelines). https://www.equator-network.org/
- Buderer NM. Statistical methodology: incorporating the prevalence of disease into the sample size calculation for sensitivity and specificity. Acad Emerg Med 1996;3:895–900.
- Riley RD et al. Calculating the sample size required for developing a clinical prediction model. BMJ 2020;368:m441.
- Collins GS et al. TRIPOD+AI statement. BMJ 2024.
- Whiting PF et al. QUADAS-2. Ann Intern Med 2011.

[← Engineering primer](./11-engineering-primer.md) · [Handbook index](./README.md) · [Next: India context →](./13-india-context.md)
