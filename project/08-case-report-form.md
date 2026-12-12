# 8. Case report form (CRF) template (draft v0.1)

*A paper/electronic form for the prospective observational study. Field names match [`data/data_dictionary_local_collection.csv`](../data/data_dictionary_local_collection.csv). Adapt with the clinical team and the ethics committee; remove anything not needed (data minimisation).*

> Record **no names, phone numbers, addresses or hospital numbers** on this form. Link the study ID to identity only in the separate, locked enrolment log held by the site.

---

### Section A · Enrolment

| Field | Entry |
|---|---|
| Study ID | ______ |
| Site code | ______ |
| Consent pathway | ☐ prospective ☐ deferred (per ethics approval) ☐ waiver (per ethics approval) |
| Consent obtained from | ☐ patient ☐ legally authorised representative |
| Inclusion criteria met | ☐ yes (list in protocol) |
| Exclusion criteria checked | ☐ yes |

### Section B · Patient and injury

| Field | Entry |
|---|---|
| Age (years) | ______ |
| Sex | ☐ male ☐ female ☐ other / not recorded |
| Pregnant | ☐ yes ☐ no ☐ not applicable ☐ unknown |
| Weight (kg, measured / estimated) | ______ ☐ measured ☐ estimated |
| Mechanism | ☐ road traffic: two-wheeler ☐ car ☐ pedestrian ☐ other vehicle ☐ fall (height m ____) ☐ assault blunt ☐ stab ☐ gunshot ☐ other ______ |
| Blunt / penetrating | ☐ blunt ☐ penetrating ☐ both |
| Time of injury (shifted clock) | ______ ☐ estimated |
| Time of arrival | ______ |
| Transfer from another hospital | ☐ yes ☐ no |
| Prehospital interventions | ☐ none ☐ IV fluid (mL ____) ☐ blood ☐ TXA (time ____) ☐ tourniquet ☐ pelvic binder ☐ airway |
| Relevant medicines | ☐ beta-blocker ☐ calcium-channel blocker ☐ anticoagulant (type ____) ☐ antiplatelet ☐ none ☐ unknown |

### Section C · Arrival physiology (first set in ED)

| HR | SBP | DBP | RR | SpO₂ | Temp (°C) | GCS (E V M) |
|---|---|---|---|---|---|---|
| | | | | | | |

### Section D · Waveforms and monitoring

| Field | Entry |
|---|---|
| Arterial line placed | ☐ yes (time ____) ☐ no |
| Monitor export running | ☐ yes ☐ no — start/stop times ______ |
| PPG recorded | ☐ yes ☐ no |
| Clock check (monitor vs scanner vs robot) | offsets: ______ s |

### Section E · eFAST exams (one block per exam)

| Field | Exam 1 | Exam 2 | Exam 3 |
|---|---|---|---|
| Time | | | |
| Performed by | ☐ robot ☐ human ☐ both | | |
| Operator grade / experience | | | |
| Device / probe / preset | | | |
| Pericardial | ☐ neg ☐ pos ☐ inadequate | | |
| RUQ | ☐ neg ☐ pos ☐ inadequate | | |
| LUQ | ☐ neg ☐ pos ☐ inadequate | | |
| Pelvis | ☐ neg ☐ pos ☐ inadequate | | |
| Right chest (sliding) | ☐ present ☐ absent ☐ inadequate | | |
| Left chest (sliding) | ☐ present ☐ absent ☐ inadequate | | |
| Bedside overall result | ☐ positive ☐ negative ☐ indeterminate | | |
| Clips saved (IDs) | | | |
| Robot: any stop / abort | ☐ none ☐ e-stop ☐ clinician stop ☐ fault — details ______ | | |
| Robot: time per full exam (min) | | | |
| Pain / discomfort reported | ☐ none ☐ mild ☐ moderate ☐ severe | | |

### Section F · Laboratory (first and subsequent)

| Time | Hb (g/dL) | Lactate (mmol/L) | Base excess | pH | INR / PT ratio | Fibrinogen (g/L) | Platelets | Ionised Ca | ROTEM/TEG (attach) |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |

### Section G · Interventions in the first 24 h

| Intervention | Yes/No | Time(s) | Details |
|---|---|---|---|
| Red cells | | | units by 4 h ____ by 24 h ____ |
| Plasma | | | units ____ |
| Platelets | | | units ____ |
| Cryoprecipitate / fibrinogen | | | ____ |
| Whole blood | | | units ____ |
| MTP activated | | | |
| TXA | | | dose ____ |
| Calcium | | | |
| Laparotomy | | | findings ____ |
| Thoracotomy / sternotomy / pericardial window | | | |
| Chest drain | | | initial output mL ____ |
| Angioembolisation | | | vessel ____ |
| Pelvic binder / packing / external fixation | | | |
| REBOA | | | zone ____ |

### Section H · Imaging and reference standard

| Field | Entry |
|---|---|
| CT performed | ☐ yes (time ____) ☐ no |
| CT hemoperitoneum | ☐ yes ☐ no — location ____ |
| CT active extravasation | ☐ yes ☐ no — organ ____ |
| AAST grades (spleen / liver / kidney) | ____ / ____ / ____ |
| Pelvic fracture | ☐ yes ☐ no — pattern ____ |
| Hemothorax / pneumothorax on CT | ____ |
| Operative findings (free blood volume estimate, source) | ____ |
| **Reference standard assignment** (per protocol) | ☐ hemoperitoneum present ☐ absent ☐ cannot determine |
| **Clinically significant hemorrhage** (per protocol definition) | ☐ yes ☐ no |

### Section I · Outcomes

| Field | Entry |
|---|---|
| ISS / NISS (coder) | ____ / ____ |
| ICU admission | ☐ yes ☐ no |
| Died in hospital | ☐ yes (date/time, cause ____) ☐ no |
| Death attributed to hemorrhage | ☐ yes ☐ no ☐ unclear |
| 24-h, 30-day status | ____ |
| Adverse events related to study procedures | ☐ none ☐ yes — describe, severity, action |

### Section J · Data quality

| Field | Entry |
|---|---|
| CRF completed by (code) | ____ |
| Checked by (code) / date | ____ |
| Missing items explained | ____ |

---

*Related: [06-annotation-protocol.md](./06-annotation-protocol.md) · [03-data-plan.md](./03-data-plan.md) · [04-safety-and-regulatory.md](./04-safety-and-regulatory.md)*
