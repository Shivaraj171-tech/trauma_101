# Handbook: trauma hemorrhage and eFAST, for engineers and scientists

A self-contained reference: anatomy, physiology, ultrasound physics, eFAST technique, chest and cardiac ultrasound, resuscitation, imaging and injury grading, special populations, scores, laboratory tests and monitoring, an engineering primer, statistics for diagnostic studies, the Indian context, and an FAQ. Each chapter lists its sources.

**How this relates to the rest of the repository**

- [`knowledge/`](../knowledge/README.md) — the 10-lesson course, written as an introduction. **Start there if you are new.**
- `handbook/` (this folder) — the deeper reference. **Use it to look things up.**
- [`data/`](../data/README.md) — the same facts as tables for code.
- [`project/`](../project/README.md) — how the facts become the system design.

| # | Chapter | Covers |
|---|---|---|
| 1 | [Anatomy for eFAST](./01-anatomy-for-efast.md) | Orientation, landmarks, cavities, recesses and fluid flow, organs, bleeding sources, pleura and pericardium, sex differences |
| 2 | [Physiology of hemorrhage](./02-physiology-of-hemorrhage.md) | Blood volume, oxygen delivery, baroreflex, shock classes, coagulopathy, lethal diamond, compensatory reserve, confounders |
| 3 | [Ultrasound physics and knobology](./03-ultrasound-physics-and-knobology.md) | Sound in tissue, resolution, probes, controls, modes, artefacts, safety indices |
| 4 | [eFAST technique](./04-efast-technique.md) | Window-by-window method, detection volumes, hemoperitoneum scores, serial scans, documentation, common errors |
| 5 | [Chest and heart](./05-thoracic-and-cardiac-ultrasound.md) | Lung sliding, lung point, hemothorax signs, tamponade, accuracy vs X-ray |
| 6 | [Resuscitation and hemorrhage control](./06-resuscitation-and-hemorrhage-control.md) | Damage control, xABCDE, permissive hypotension, blood products, PROPPR, TXA, fibrinogen, calcium, reversal, surgery, IR, REBOA |
| 7 | [Imaging and injury grading](./07-imaging-and-injury-grading.md) | CT findings, AAST 2018 grades for spleen/liver/kidney, pelvic fractures, injuries FAST misses, choosing labels |
| 8 | [Special populations](./08-special-populations.md) | Women, pregnancy, children, older adults, anticoagulants, obesity, head injury, penetrating trauma |
| 9 | [Scores and calculators](./09-scores-and-calculators.md) | GCS, shock index, ABC, TASH, PWH, McKenney, AIS/ISS/NISS, RTS, TRISS |
| 10 | [Labs and monitoring](./10-labs-and-monitoring.md) | Blood gas, lactate, coagulation, ROTEM/TEG, monitors, dynamic indices, signals for Module C |
| 11 | [Engineering primer](./11-engineering-primer.md) | Robotic ultrasound, AI tasks and pitfalls, metrics, physiological module, fusion, human factors, testing assets |
| 12 | [Evidence and statistics](./12-evidence-and-statistics.md) | 2×2 tables, likelihood ratios with FAST examples, ROC/PR, calibration, biases, sample size, reporting guidelines |
| 13 | [India context](./13-india-context.md) | MoRTH 2023 data, preventable deaths, trauma system, where the system fits |
| 14 | [FAQ and misconceptions](./14-faq-and-misconceptions.md) | Common mistakes, quick answers, three worked scenarios |

## Conventions

- **⚠ verify** marks a number or detail that varies between sources or that was not checked against a primary source. Check these before quoting them in a paper, proposal or protocol.
- Doses and targets are quoted from the cited guideline (mostly the 2023 European guideline) for understanding, **not** as a treatment protocol.
- ATLS 11th edition was released in 2025 (xABCDE, damage control resuscitation, permissive hypotension, less crystalloid); the ATLS manual itself is not freely available and was not checked line by line.
- Figures and data were compiled in December 2026. Guidelines change; look for newer editions (ATLS, European guideline, AAST OIS, MoRTH annual report).

## What this cannot replace

This handbook is written to remove most of the need to search for background facts while working on the project. It does not replace:

- the **ATLS manual** and your hospital's trauma, transfusion and imaging protocols;
- **hands-on ultrasound training** with supervised scans;
- **original papers** when you cite a number;
- **clinical colleagues** — the clinical judgment summarised here comes from them.
