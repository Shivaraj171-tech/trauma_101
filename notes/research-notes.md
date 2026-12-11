# Research notes

Working notes for the project *Robotics and AI-assisted system for early hemorrhage assessment in trauma care*. Figures were taken from abstracts and summaries; confirm against full texts before citing in a protocol or paper.

## 1. Clinical problem

- Hemorrhage accounts for roughly 30–40% of trauma mortality, and 33–56% of those deaths occur before hospital (Kauvar, Lefering & Wade, 2006).
- Exsanguination remains the predominant early cause of death in prospective adjudication (Western Trauma Association multicentre study, 2019).
- India: of 2,057 eligible in-hospital trauma deaths at five urban university hospitals, 58% were judged preventable; opportunities for improvement included missing resuscitation and hemorrhage-control protocols, prehospital delay and delayed imaging. India's 30-day trauma mortality was reported as about twice that of comparable high-income settings (Roy et al., 2017).

## 2. Why early detection is hard

- Compensation (baroreflex tachycardia, vasoconstriction, venoconstriction) holds systolic BP near normal until about class III (30–40% blood loss).
- SBP is therefore a late sign. Compensatory reserve measured from arterial waveform features outperformed SBP for predicting hemorrhage needing a life-saving intervention: AUROC 0.83 vs 0.62 (Johnson et al., Shock 2018; n = 89). Validated dashboard zones: green ≥ 60%, yellow 30–59%, red < 30% (Convertino et al., 2020; n = 285).

## 3. eFAST in current practice

- ATLS 11th edition (ACS, 2025) uses xABCDE; eFAST is an adjunct during C (circulation).
- Disposition: unstable + positive abdominal FAST → laparotomy; stable + positive → CT; unstable + negative → search pelvis, chest and retroperitoneum.
- Specificity is high (generally ≥ 94–98%); sensitivity varies widely (e.g. 42% for peritoneal free fluid in one summary, 28–100% in penetrating trauma, approaching 100% in hypotensive patients).
- Detection is volume-dependent: reliable only beyond about 1,000 mL in a 2026 in-vivo instillation study; the hepatorenal recess (Morison's pouch) was the most sensitive view.
- Limitations: operator dependence, retroperitoneal bleeding not seen, cannot distinguish fluid types, poor for hollow-organ injury.
- Pregnancy: FAST is less reliable; reported sensitivity 61% (Radiology 2004) and described as poor (~11%) in an AAST summary; small studies. Pelvic free fluid is rare in pregnant women without trauma (J Trauma 2011).
- Children: positive scans are most often seen in the pelvic view.
- Mimics: physiological pelvic fluid in women (peri-ovulatory), seminal vesicles in men, ascites, empty bladder, fluid-filled bowel, epicardial fat pad.

## 4. Time-critical treatment

- CRASH-2: tranexamic acid within 3 h reduced death due to bleeding (RR 0.72, 95% CI 0.63–0.83); after 3 h it appeared harmful (RR 1.44, 1.21–1.84).
- ABC score (penetrating mechanism, SBP ≤ 90, HR ≥ 120, positive FAST): ≥ 2 commonly used to consider massive transfusion protocol activation. FAST is one of the four inputs.

## 5. Technology evidence so far

- **AI free-fluid detection:** ResNet50-V2 on Morison's pouch, 94.1% validation / 91.4% test accuracy (Cheng et al., Front Med 2021; single centre, RUQ only). A 2026 scoping review found 21 studies, mostly retrospective and single-view. A 2026 meta-analysis exists (PubMed 42143253); pooled figures not yet extracted.
- **Robotic FAST:** semi-autonomous system computing FAST positions on patient-specific phantoms and avoiding wounds, ~0.94 ± 0.18 cm accuracy (IEEE BIBE 2019, Krieger group). Learning-from-demonstration control for autonomous eFAST has been reported. Evidence is preclinical.
- **Gap:** no integrated robotic eFAST + physiological reserve system validated in trauma patients was found. Confirm with a formal systematic search (PubMed, Embase, IEEE Xplore).

## 6. Proposed system

| Clinical gap | Module |
|---|---|
| SBP is a late sign | C: physiological reserve (PPG / arterial waveform) |
| Operator-dependent eFAST | A + B: robotic acquisition + AI interpretation |
| Small or early bleeds missed on one scan | Serial A + B |
| Retroperitoneal bleeding invisible to FAST | C (falling reserve with negative FAST → pelvic assessment, CT) |
| Time-critical TXA and MTP | Fused output, auto-filled ABC score |

Design inputs: sex, pregnancy and body habitus should change the scan plan (pelvic target, sagittal sweep, contact force). AI training data should be balanced across male, female and pregnant patients, include mimics as labelled negatives, and report accuracy per group. Outputs should say "free fluid", never "blood".

## 7. Validation pathway

Bench/phantom → healthy volunteers → retrospective data → prospective observational (silent mode) → interventional. Fix the reference standard (CT, operative findings, angioembolization or transfusion within a window) before data collection. Endpoints: sensitivity, specificity, NPV, AUROC, lead time over SBP-based recognition. Approvals to confirm locally: Institutional Ethics Committee (ICMR guidelines), CTRI registration, DPDP Act 2023, CDSCO device classification. Reporting: STARD, TRIPOD+AI.

## 8. Open questions for the clinical team

- What does eFAST practice actually look like in our trauma centre (who scans, when, how often skipped for CT)?
- Which reference standard and time window do we adopt?
- Do we include pregnant patients and children in the first prospective study?
- Which physiological signal is available at scale: finger PPG, arterial line, or both?
