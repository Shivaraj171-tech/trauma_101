# Trauma 101: robotic and AI-assisted early hemorrhage assessment

Teaching material, figures and research notes for an ICMR-funded project on **robotic and AI-assisted early hemorrhage assessment in trauma care**.

The core idea: bleeding trauma patients compensate, keeping their blood pressure near normal until they suddenly decompensate. A system that combines **robotic eFAST ultrasound**, **AI interpretation of the scans**, and **physiological reserve monitoring** could flag bleeding earlier and more consistently than a single, operator-dependent scan.

> **Not clinical guidance.** This material is for research planning and self-learning. Clinical content should be reviewed by the project's clinical co-investigators before it is shared or published.

## What's in this repository

| Folder | Contents |
|---|---|
| [`docs/`](docs/) | The interactive course **"Trauma hemorrhage for engineers"**: ten lessons with diagrams, quizzes, clinical cases, an eFAST explorer and a robotic-eFAST simulation. A single self-contained `index.html` plus the simulation video. |
| [`figures/`](figures/) | Standalone, publication-ready figures as editable **SVG** and high-resolution **PNG** (3× scale). |
| [`tools/`](tools/) | Python scripts that generate the anatomy illustration and export the figures. |
| [`notes/`](notes/) | Research notes: clinical background, evidence summary, open questions, and the full reference list. |

## The course

Open `docs/index.html` in any modern browser, or publish it with GitHub Pages (**Settings → Pages → Deploy from a branch → `main` / `/docs`**).

| # | Lesson | Covers |
|---|---|---|
| 1 | Why trauma bleeding kills | Epidemiology, trimodal death, five places blood hides, Indian data |
| 2 | Shock physiology | CO = HR × SV, MAP ≈ CO × SVR, baroreflex control loop, shock classes, lethal triad |
| 3 | Recognising bleeding | Bedside signs early to late, shock index, misleading patient groups, compensatory reserve |
| 4 | The trauma team | Pre-alert, ATMIST, xABCDE (ATLS 11), roles, adjuncts, secondary survey |
| 5 | Ultrasound basics | Pulse-echo physics, echogenicity, probes, artifacts, controls and probe movements |
| 6 | The eFAST exam | Six windows, normal vs positive, performance, sex/pregnancy/age differences, mimics |
| 7 | Decisions and treatment | Disposition, ABC score, damage control resuscitation, TXA, definitive hemorrhage control |
| 8 | Clinical cases | Four guided cases |
| 9 | Where robotics and AI fit | Gap-to-module mapping, simulation, evidence, validation pathway |
| 10 | Resources | Courses, guidelines, glossary, references |

## Figures

| File | Description |
|---|---|
| `fig1_efast_windows_labelled` | Anterior thoraco-abdominal anatomy with labelled organs and the six eFAST windows |
| `fig2_body_anterior` | Full-body anterior view, organs in situ (unlabelled, for custom annotation) |
| `fig3_circulation_control_loop` | The circulation as a control loop during hemorrhage (sensor, controller, actuators, leak) |
| `fig4_probe_cross_section` | Probe and beam cross-section through skin, fat, muscle, liver, Morison's pouch and kidney |

All figures are original illustrations made for this project. They are schematic and not to scale. Suggested legend credit: *"Original illustration, trauma_101 project."*

### Regenerating the figures

```bash
pip install playwright && python3 -m playwright install chromium   # only needed for PNG export
python3 tools/gen_body5.py      # rebuilds the body + organ illustration (figures/_body5_defs.html)
python3 tools/make_figures.py   # writes figures/*.svg and figures/*.png
```

`tools/gen_body5.py` builds the figure from anatomical landmark points (adult male, 8-head proportions) using smooth splines, with SVG lighting filters for shading. Edit the point lists there to adjust organ shapes or positions.

## Known limitations

- Illustrations are simplified; organ sizes and positions are approximate.
- Simulation values (fluid volumes, bleed rates, AI probabilities, contact force) are illustrative, not measured.
- Clinical cases are invented teaching scenarios.
- The ATLS shock-class table follows tables derived from earlier ATLS editions; check against the ATLS 11th edition manual.
- Some detailed explanatory text is standard teaching not tied to a specific source in the notes; it needs clinical review.

## Licence

No licence has been chosen yet. Until one is added, all rights are reserved by the repository owner.
