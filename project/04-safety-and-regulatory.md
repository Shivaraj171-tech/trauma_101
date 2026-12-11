# 4. Safety and regulatory landscape (orientation)

*Orientation for engineers, not regulatory advice. Editions and classifications must be confirmed with a regulatory specialist and CDSCO before relying on them. Facts checked in December 2026; the list with links is in [`data/standards_and_regulation.csv`](../data/standards_and_regulation.csv).*

## 4.1 India (CDSCO)

- Medical devices are regulated under the **Medical Devices Rules, 2017**, with four risk classes: **A** (low), **B** (low–moderate), **C** (moderate–high) and **D** (high). Class C and D devices are licensed by the central licensing authority.
- CDSCO issued its final **Guidance on Medical Device Software** (CDSCO/MD/GD/MDSW/01/2026) in July 2026. Two points matter here:
  - Software that drives or influences a hardware device takes the class of that hardware.
  - Standalone software (SaMD), including AI/ML, is classified on its own risk.
- **For this project:** the AI analysis may be treated as software driving the ultrasound/robot system, or as SaMD, depending on how it is packaged. The class of a patient-contacting robotic ultrasound system with diagnostic AI is **not settled here**; it should be confirmed with CDSCO early, because it decides the evidence needed.
- Clinical investigations of investigational devices fall under the Medical Devices Rules and need ethics committee approval; academic studies may follow a different route. Confirm the route with the ethics committee and CDSCO.

## 4.2 International standards likely to apply

| Standard | Why it matters | Note |
|---|---|---|
| IEC 60601-1 | Basic electrical and mechanical safety of medical electrical equipment | Parent standard |
| IEC 60601-1-2 | Electromagnetic compatibility | Robot motors near the scanner and monitors |
| IEC 60601-2-37:2024 | Ultrasound diagnostic and monitoring equipment (acoustic output, probe surface temperature) | Edition 3.0, July 2024; replaces 2007 + A1:2015 |
| IEC 80601-2-77:2019 + A1:2023 | Robotically assisted surgical equipment | Scope is surgical; useful as guidance for a patient-contacting robot. Revision in progress |
| ISO 14971 | Risk management | Run from day one; hazards below |
| ISO 13485 | Quality management system | Needed for a regulated product, not for early research |
| IEC 62304 | Software life cycle | Software safety class drives documentation |
| IEC 62366-1 | Usability engineering | Use under time pressure by a resuscitation team |

Editions other than 60601-2-37 and 80601-2-77 were not re-checked in this pass.

## 4.3 Starting hazard list (ISO 14971 style)

| Hazard | Possible harm | Example controls |
|---|---|---|
| Excess probe force | Pain, bruising, worsening of injury (e.g. fractures, splenic injury) | Hardware force limit, compliant control, clinician approval per window |
| Robot collides with staff or equipment | Injury, delay to resuscitation | Speed and workspace limits, presence sensing, immediate e-stop |
| Robot delays care | Time to theatre increases | Hard time budget; robot withdraws on request; never blocks airway or chest access |
| False-negative AI | Missed bleeding, false reassurance | "Inadequate view" output; explicit statement that a negative scan does not exclude bleeding; serial scanning |
| False-positive AI | Unnecessary surgery or CT | Show images to clinician; decision stays clinical |
| Reserve estimate wrong (artefact, arrhythmia, vasopressors) | Under- or over-triage | Signal quality index; suppress output when quality is low |
| Data breach | Privacy harm | De-identification, access control, DPDP Act compliance |
| Probe heating / acoustic output | Tissue heating | Stay within scanner's IEC 60601-2-37 limits; robot does not prolong dwell time unnecessarily |

## 4.4 Reporting guidelines for the papers

- **STARD 2015** for diagnostic accuracy of AI eFAST reads.
- **TRIPOD+AI** for the reserve / risk prediction models.
- **CONSORT-AI / SPIRIT-AI** if an interventional trial is run later.
