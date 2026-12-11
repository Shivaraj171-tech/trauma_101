# 14. FAQ, misconceptions and worked reasoning

*Handbook chapter 14. Short answers to questions engineers commonly ask about trauma hemorrhage, with pointers to the chapter that explains each in full.*

---

## 14.1 Misconceptions

| Misconception | Reality | Chapter |
|---|---|---|
| "Normal blood pressure means the patient is not bleeding much." | Systolic pressure is maintained until roughly 30% blood loss. Heart rate, pulse pressure, perfusion and lactate change earlier. | 2 |
| "A normal haemoglobin rules out major bleeding." | Hb falls only after hemodilution; early values can be normal. | 2, 10 |
| "A negative FAST means no bleeding." | FAST misses small volumes (mean ~619 mL in one study to detect in Morison's pouch), retroperitoneal and pelvic bleeding, and many solid organ injuries. | 4, 7 |
| "A positive FAST means the patient needs surgery." | In stable patients, CT and non-operative management are common. Hemodynamics decide. | 4, 6 |
| "Blood is always black on ultrasound." | Clotted blood is hypoechoic or isoechoic. | 3 |
| "FAST finds organ injuries." | FAST looks for free fluid, not organ injury. | 4 |
| "More fluid (saline) is better in shock." | Large crystalloid volumes worsen coagulopathy and dilution; blood products and early hemorrhage control are preferred. | 6 |
| "Fast heart rate always means bleeding." | Pain, fear, hypoxia and drugs all raise heart rate; beta-blockers can hide it. | 2, 8 |
| "Pelvic fluid in a young woman is always blood." | Small physiological fluid is common. Context decides. | 1, 8 |
| "Higher AI accuracy is enough." | Calibration, the inadequate-view rate, subgroup performance and workflow effect matter as much. | 11, 12 |
| "REBOA saves lives in exsanguinating trauma." | The UK-REBOA trial found higher mortality with ED REBOA (54% vs 42%). | 6 |
| "Tranexamic acid helps whenever given." | It helped within 3 h in CRASH-2 and was associated with harm when first given after 3 h. | 2, 6 |

## 14.2 Frequently asked questions

**Why do doctors do eFAST if CT is better?**
CT needs a stable patient who can travel to the scanner. eFAST is done in minutes at the bedside during resuscitation, and in an unstable patient a positive result sends them straight to theatre. It answers a different, more urgent question.

**What is the single most important number for a bleeding patient?**
There isn't one. Teams combine mechanism, vital-sign trends, shock index, lactate/base deficit, eFAST and the response to blood. That is why scores such as ABC and TASH exist, and why fusion is part of the project.

**Why do they give blood and not saline?**
Bleeding patients lose whole blood. Saline dilutes clotting factors and red cells and does not carry oxygen. Damage control resuscitation uses plasma, platelets and red cells (about 1:1:1) or whole blood.

**What does "activate the MTP" mean?**
The massive transfusion protocol tells the blood bank to send pre-defined packs of products continuously until it is stopped.

**What is "the lethal triad"?**
Hypothermia, acidosis and coagulopathy, each worsening the others. Hypocalcaemia is now often added ("diamond").

**Why do they want the patient's blood pressure low (permissive hypotension)?**
Until bleeding is controlled, a lower target (SBP 80–90 mmHg in the European guideline, without severe head injury) limits bleeding and dilution. In severe head injury, MAP ≥ 80 mmHg is preferred.

**Why is the left upper quadrant so hard to scan?**
The spleen is small, posterior and high, behind ribs and next to the stomach and colon. The probe must be very posterior ("knuckles to the bed").

**Can ultrasound see a pneumothorax?**
Yes. Absence of lung sliding suggests it, and a lung point confirms it. In the Cochrane review, ultrasound sensitivity was 0.91 vs 0.47 for supine chest X-ray.

**What happens after a positive FAST in a stable patient?**
Usually a contrast CT to identify and grade the injury, then observation, angioembolisation or surgery depending on the grade, active bleeding and physiology.

**How quickly does bleeding kill?**
Exsanguination can kill within minutes to a few hours. Most hemorrhage deaths in hospital occur early, which is why minutes matter.

**Are the numbers in ATLS classes exact?**
No. They are teaching approximations; real patients overlap classes.

**Why can't the AI just be trained on internet images?**
Teaching images are curated, biased towards obvious positives, lack consistent labels and usually lack licence for training. A device needs data representative of the intended use.

**Is the robot allowed to press on an injured abdomen?**
Clinicians do press during scanning, but force must be limited and controlled. Patient pain and injury (fractures, organ injury, pregnancy) require lower limits and a stop on request. Agree limits with clinicians and the ethics committee.

**What counts as "early" detection for this project?**
Earlier than the moment the clinical team would otherwise recognise hemorrhage (e.g. before hypotension, before a positive human FAST, or before transfusion is started). Define it as a measurable lead time in the study protocol.

## 14.3 Worked reasoning: three short scenarios

**Scenario A — compensated shock.**
A 25-year-old motorcyclist: HR 122, BP 112/88, RR 26, anxious, cool hands. eFAST: small fluid at the liver tip only.

- Pulse pressure 24 mmHg (narrow); shock index 1.09 → likely class II–III compensated hemorrhage.
- ABC score: HR ≥ 120 (1) + positive FAST (1) = 2 → consider MTP.
- Next: blood, TXA (within 3 h), consult surgeon; if responding → CT; if transient → theatre. Repeat eFAST.
- **System opportunity:** quantify the fluid (McKenney-type score), track it over time, and show falling reserve before BP falls.

**Scenario B — unstable, FAST negative.**
A 55-year-old pedestrian hit by a truck: HR 130, BP 80/50, pelvis unstable on examination. eFAST negative in all windows.

- Hemorrhage is likely **pelvic/retroperitoneal** — invisible to FAST.
- Binder, blood, TXA; pelvic angioembolisation or preperitoneal packing; check chest X-ray and long bones.
- **System lesson:** imaging alone would wrongly reassure; physiology module and the clinician's context are essential. The UI must never present "FAST negative" as "no bleeding".

**Scenario C — the mimic.**
A 22-year-old woman after a low-speed collision, normal vitals, mild lower abdominal pain. eFAST: small anechoic area behind the uterus, upper windows clear.

- Could be physiological fluid. β-hCG test (ectopic pregnancy?), menstrual history, serial examination, repeat FAST; CT if pain or findings progress.
- **System lesson:** a pelvic-only small positive in women of reproductive age needs a calibrated, contextual output, not an alarm.

## 14.4 Glossary

The full glossary (69 terms) is in [`knowledge/glossary.md`](../knowledge/glossary.md) and [`data/glossary.csv`](../data/glossary.csv).

[← India context](./13-india-context.md) · [Handbook index](./README.md)
