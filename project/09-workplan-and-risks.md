# 9. Work plan, milestones and risk register (template)

*A structure to fill with the sanctioned project dates and team. Durations below are placeholders written as relative months (M1, M2 …) and must be replaced with the timeline in the ICMR sanction letter and approved proposal, which this repository does not have.*

## 9.1 Work packages

| WP | Title | Main outputs | Depends on |
|---|---|---|---|
| WP0 | Governance and approvals | Ethics approval, CTRI registration (prospective work), data-sharing agreements, CDSCO classification query | — |
| WP1 | Clinical workflow study | Observation of real trauma calls; time-and-motion; requirements signed by clinicians | WP0 |
| WP2 | Robotic acquisition (Module A) | Phantom rig, landmark detection, force-controlled placement, sweep library, safety tests | WP1 |
| WP3 | Image analysis (Module B) | View/adequacy classifier, fluid detection and depth, lung sliding; versioned datasets | WP0, WP2 |
| WP4 | Physiology (Module C) | Waveform pipeline, signal quality, reserve/hypovolaemia model, VitalDB pretraining, local validation | WP0 |
| WP5 | Integration and interface | Fusion rules, clinician display, logging, e-stop and approvals | WP2–WP4 |
| WP6 | Evaluation | Stages 1–5 of the [validation plan](./05-validation-plan.md) | All |
| WP7 | Dissemination and translation | Papers, open data/code where permitted, regulatory file, training material | WP6 |

## 9.2 Milestones (placeholders)

| ID | Milestone | Evidence it is met | Target |
|---|---|---|---|
| MS1 | Approvals in place | Ethics letter; CTRI number | M? |
| MS2 | Phantom eFAST by robot | All six windows reached within time budget; safety tests passed | M? |
| MS3 | Dataset v1 frozen | ≥ N adequately labelled exams with two readers; agreement reported | M? |
| MS4 | Module B retrospective result | Pre-registered metrics on held-out patients | M? |
| MS5 | Healthy-volunteer study complete | Image quality vs expert; comfort; no serious adverse events | M? |
| MS6 | Silent-mode prospective study complete | Accuracy vs reference; workflow time; safety | M? |
| MS7 | Final report and papers | Submitted | M? |

## 9.3 Risk register (starting list)

| Risk | Likelihood | Impact | Mitigation | Owner |
|---|---|---|---|---|
| Few positive eFAST cases at the site | Medium–high | Underpowered accuracy estimates | Multi-site collection; longer enrolment; enrich test set with retrospective positives; report CIs honestly | PI |
| No public human eFAST dataset | High (confirmed in search) | Slow start for Module B | Phantom + animal + self-supervised pretraining; early local collection | Data lead |
| Ethics/consent delays for emergency research | Medium | Schedule slip | Early engagement with ethics committee on deferred consent; observational design first | PI |
| Robot cannot work around the team | Medium | Unusable in practice | Human-factors study first (WP1); compact, quickly removable setup | Robotics lead |
| Image quality from robot below human | Medium | Poor accuracy | Image-quality feedback loop; hybrid mode (human-guided) as fallback | Robotics lead |
| Arterial line rarely in place early | Medium | Module C limited | PPG-based model; report both | Physiology lead |
| Label disagreement between readers | Medium | Noisy ground truth | Calibration round; adjudication; report kappa | Clinical lead |
| Regulatory class higher than expected | Unknown | More evidence needed | Ask CDSCO early; design QMS-ready documentation | PI |
| Data protection breach | Low | Serious | De-identification at source; access control; DPDP Act compliance | Data lead |
| Staff turnover | Medium | Knowledge loss | This repository; written protocols; code reviews | All |

## 9.4 Team roles (to fill)

| Role | Responsibilities | Name |
|---|---|---|
| Principal investigator | Overall responsibility, approvals, reporting to ICMR | |
| Clinical lead(s) | Protocols, reference standard, reading, safety oversight | |
| Project scientist | Integration, data pipeline, analysis, documentation | |
| Robotics engineer | Module A | |
| ML engineer | Modules B and C | |
| Sonographer / EM physician readers | Labelling, adjudication | |
| Statistician | Sample size, analysis plan | |
| Research nurse / coordinator | Enrolment, CRFs, consent | |
