# Data

Structured, machine-readable versions of the clinical and project facts used in this repository. Each table that holds numbers records its source. Values were taken from abstracts, guidelines and summaries; **check them against the full text before citing them in a paper or proposal.**

| File | Contents |
|---|---|
| `shock_classes_atls.csv` | ATLS hemorrhagic shock classes I–IV: blood loss, vitals, urine, mental state, base deficit, blood products |
| `efast_windows.csv` | The six eFAST windows: probe placement, normal and positive appearance, pitfalls, action, position on the project illustration |
| `efast_performance.csv` | Published sensitivity and specificity of FAST/eFAST by setting, incl. pregnancy and penetrating trauma |
| `efast_mimics.csv` | Findings that mimic or hide free fluid, incl. male/female differences |
| `efast_disposition_rules.csv` | Next step by hemodynamic status and eFAST result |
| `scores_and_thresholds.json` | ABC score, shock index, compensatory reserve zones, CRASH-2 TXA results, reference values |
| `epidemiology.csv` | Burden of hemorrhage; preventable deaths in Indian hospitals (Roy 2017) |
| `technology_evidence.csv` | Key studies: physiological reserve, AI ultrasound, robotic ultrasound |
| `datasets.csv` | Candidate datasets and their access status |
| `standards_and_regulation.csv` | IEC/ISO standards, CDSCO rules and guidance, ethics and reporting guidelines |
| `trauma_call_timeline.csv` | Minute-by-minute trauma team actions and the leader's reasoning |
| `glossary.csv` | 69 clinical and technical terms |
| `quiz_bank.csv` | 31 self-check questions with answers and explanations |
| `references.bib` | The 49 references from `notes/references.md` as BibTeX (`@misc`; complete the fields before use) |
| `course_data.json` | All structured data embedded in the web course (`docs/index.html`) |

Regenerate:

```bash
node tools/extract_data.js docs/index.html data/course_data.json
python3 tools/build_data.py
python3 tools/build_knowledge.py
```
