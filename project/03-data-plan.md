# 3. Data plan (draft)

*What data each module needs, where it can come from, and the gaps. Dataset details are in [`data/datasets.csv`](../data/datasets.csv).*

## 3.1 Summary

| Module | Needs | Available now | Gap |
|---|---|---|---|
| A: robotic acquisition | Body surface scans with marked eFAST windows; probe pose + image pairs | Phantoms; healthy volunteers (with ethics approval) | No public dataset of probe pose vs image quality |
| B: image analysis | Labelled eFAST clips, positive and negative, all six windows | Small published sets, availability unclear; animal data; teaching clips (not licensed for training) | **No open human eFAST dataset found** (search December 2026). Local collection is required. |
| C: physiology | Arterial / PPG waveforms with outcomes | VitalDB (6,388 surgical cases, CC BY 4.0), other PhysioNet sets | Not trauma; need local trauma waveforms with transfusion and intervention outcomes |

## 3.2 Local prospective collection (proposal)

- **Who:** adult trauma patients receiving eFAST as part of routine care, plus healthy volunteers for the robotic acquisition work.
- **What:** eFAST clips (all windows, raw cine where the scanner allows), scanner settings, monitor waveforms, vital signs, labs (lactate, base deficit, Hb), interventions and timings (blood, TXA, surgery, embolisation), CT and operative findings.
- **Reference standard (to be agreed):** CT and/or operative findings for intra-abdominal fluid; transfusion within 24 h and life-saving interventions for the physiology module.
- **Labelling:** two independent readers blinded to outcome, with a third reader for disagreements; record inter-rater agreement (kappa).
- **Sample size:** set from the target sensitivity and its confidence interval width and the expected prevalence of positive scans; a statistician should do this once the clinical team agrees on prevalence. Do not reuse numbers from this draft.

## 3.3 Governance

- Institutional ethics committee approval under the ICMR National Ethical Guidelines; consent process for emergency research (often deferred consent) needs the committee's explicit decision.
- Register prospective studies on CTRI before enrolment.
- De-identify at source (DICOM tags, burned-in text on ultrasound frames, timestamps shifted).
- Handle personal data in line with the Digital Personal Data Protection Act, 2023 and institutional policy.
- Data dictionary and storage format fixed before the first patient.

## 3.4 Splits and leakage

- Split by **patient**, never by frame or clip.
- Keep a temporally separate test set (later months) and, if possible, a second site for external validation.
- Report results per window and per subgroup (sex, BMI, mechanism, pregnancy status where applicable), because performance differs by subgroup.
