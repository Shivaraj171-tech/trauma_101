# 10. Open items that need the project team

Everything else in this repository can be built from public sources. These items cannot: they need decisions, documents or people that only the project has.

| # | Item | Why it matters | Where it plugs in |
|---|---|---|---|
| 1 | **Licence for the repository** (e.g. CC BY 4.0 for text/figures, MIT or Apache-2.0 for code) | Without one, nobody else may legally reuse the material | README, `LICENSE` file |
| 2 | **Sanctioned timeline, budget heads and deliverables** from the ICMR sanction letter | Work plan milestones are placeholders | [09-workplan-and-risks.md](./09-workplan-and-risks.md) |
| 3 | **Clinical sites, team names and roles** | Data plan, CRF, governance | [09](./09-workplan-and-risks.md), [03](./03-data-plan.md) |
| 4 | **Local trauma, transfusion (MTP) and imaging protocols** | Handbook describes guidelines; practice follows local protocols | Handbook ch. 6–7 |
| 5 | **Clinical review sign-off** of the course, handbook and project documents | Content written by an engineer-facing assistant from public sources | All `knowledge/`, `handbook/`, `project/` |
| 6 | **Reference standard and outcome definitions** (e.g. which transfusion threshold defines significant hemorrhage) | Determines labels and sample size | [03-data-plan.md](./03-data-plan.md), [05](./05-validation-plan.md) |
| 7 | **Expected prevalence of positive eFAST** at your site | Needed for sample size (see `tools/trauma_stats.py`) | [12-evidence-and-statistics](../handbook/12-evidence-and-statistics.md) |
| 8 | **Robot, scanner and probe models** actually available | Force limits, presets, integration | [02-system-architecture.md](./02-system-architecture.md) |
| 9 | **Measured expert probe forces** on your scanners | Robot force limits must come from real data | Handbook ch. 11 |
| 10 | **Ethics committee position on consent** for emergency research | Shapes enrolment | [08-case-report-form.md](./08-case-report-form.md) |
| 11 | **CDSCO classification query** | Sets the regulatory evidence burden | [04-safety-and-regulatory.md](./04-safety-and-regulatory.md) |
| 12 | **ATLS 11 manual check** of the handbook's ATLS-derived tables | The manual is not freely available; tables come from secondary sources | Handbook ch. 2, 6, 8 |
| 13 | **Remaining "⚠ verify" flags** (about 70 across the handbook) | Lower-impact numbers not yet checked against primary sources | `grep -rn "verify" handbook/` |
| 14 | **Real (consented, de-identified) example scans** from your robotic setup | The course and figures use synthetic images | Course explorer "Compare with your own scan" |

When an item is resolved, update this table and the linked document in the same commit.
