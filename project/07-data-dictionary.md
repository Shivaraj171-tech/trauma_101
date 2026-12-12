# 7. Data dictionary (draft v0.1)

The machine-readable dictionary is [`data/data_dictionary_local_collection.csv`](../data/data_dictionary_local_collection.csv): 75 fields with section, type, allowed values, whether required, and notes. It matches the [case report form](./08-case-report-form.md) section letters (A–J).

## Conventions

| Topic | Rule |
|---|---|
| Identifiers | Study code only. Identity is linked in a separate locked log at the site |
| Dates and times | ISO 8601. Every timestamp for one patient is shifted by the same random offset so intervals are preserved and real dates are hidden |
| Age | Years at injury, not date of birth |
| Units | SI or the units named in the dictionary; record the unit in the column name (e.g. `hb_gdl`) |
| Missing data | Leave empty and record the reason in the CRF; never use 0 or 999 for missing |
| Categories | Use only the listed values; add `other` with free text only where allowed |
| Repeated measures | Long format: one row per measurement with a time column (labs, vitals, exams) |
| Images and waveforms | Stored as files; the table holds file IDs, not the data |
| Versioning | Dictionary version recorded with every data export |

## Tables in the study database (suggested)

| Table | One row per | Key |
|---|---|---|
| `patients` | patient-episode | `study_id` |
| `vitals` | measurement | `study_id`, time |
| `labs` | sample | `study_id`, `lab_time` |
| `exams` | eFAST exam | `exam_id` |
| `clips` | ultrasound clip | `clip_id` (→ `exam_id`) |
| `labels` | reader × clip | `clip_id`, reader, protocol version |
| `interventions` | intervention | `study_id`, type, time |
| `reference` | patient-episode | `study_id` |
| `waveforms` | file | `study_id`, file ID |
| `robot_logs` | robot session | `exam_id`, log ID |

## Derived variables (computed, not entered)

Shock index, MAP, pulse pressure, ABC score, TASH (when inputs exist), time from injury to each exam, lactate clearance, massive transfusion by each definition, McKenney score from labels. The analysis code in [`tools/trauma_stats.py`](../tools/trauma_stats.py) computes several of these.
