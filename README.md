# Trauma 101: early hemorrhage assessment in trauma

Original medical illustrations for a project on **robotic and AI-assisted early hemorrhage assessment in trauma care**. Every figure is available as an editable **SVG** and a high-resolution **PNG**, ready for papers, posters, slides and teaching.

---

## Figure 1. Thoraco-abdominal anatomy and the eFAST windows

![Anterior thoraco-abdominal anatomy with labelled organs and the six eFAST windows](figures/fig1_efast_windows_labelled.png)

**What it shows.** An anterior (front) view of the chest and abdomen with the organs in their normal positions, and the six standard windows of the **extended Focused Assessment with Sonography in Trauma (eFAST)**:

| # | Window | Looks for |
|---|---|---|
| 1 | Pericardial (subxiphoid) | Blood around the heart (hemopericardium, tamponade) |
| 2 | Right upper quadrant: hepatorenal recess (Morison's pouch) | Free blood in the abdomen; blood above the diaphragm (hemothorax) |
| 3 | Left upper quadrant: splenorenal recess | Free blood around the spleen; left hemothorax |
| 4 | Pelvic (suprapubic) | Free blood behind the bladder |
| 5 | Right anterior chest | Pneumothorax (absent lung sliding) |
| 6 | Left anterior chest | Pneumothorax |

**Key points it teaches.**
- Each window sits over a space where free blood collects when the patient lies flat: between liver and right kidney, around the spleen, behind the bladder, inside the pericardial sac, and above the diaphragm.
- The **kidneys and pancreas are retroperitoneal**: bleeding from them, and from pelvic fractures, stays behind the abdominal lining and is largely **invisible to FAST**.
- Orientation follows the clinical convention: the patient's right is on the viewer's left.

Files: [`SVG`](figures/fig1_efast_windows_labelled.svg) · [`PNG`](figures/fig1_efast_windows_labelled.png)

---

## Figure 2. Full-body anterior view, organs in situ

<p align="center"><img src="figures/fig2_body_anterior.png" alt="Full-body anterior view with organs, faint skeleton and major vessels" width="360"></p>

**What it shows.** An adult male figure (8-head proportions) with see-through skin revealing the lungs, heart and great vessels, liver and gallbladder, stomach, spleen, pancreas, kidneys, large and small intestine, bladder, faint skeleton (clavicles, ribs, sternum, pelvis, long bones) and the main arteries and veins of the limbs.

**How to use it.** Unlabelled on purpose: add your own labels, markers or overlays, for example injury sites, the five places blood can hide (chest, abdomen, pelvis/retroperitoneum, long bones, external), or probe positions for a robotic scan plan.

Files: [`SVG`](figures/fig2_body_anterior.svg) · [`PNG`](figures/fig2_body_anterior.png)

---

## Figure 3. The circulation as a control loop during hemorrhage

![Circulation drawn as a control loop: heart pump, arteries with pressure sensor, arteriole valves, venous reservoir, brainstem controller and a bleeding leak](figures/fig3_circulation_control_loop.png)

**What it shows.** Why blood pressure stays normal while a patient bleeds, drawn as an engineering control system:

| Control-system role | Body part |
|---|---|
| Plant | Heart (pump), vessels (pipes), blood (fluid) |
| Sensor | Baroreceptors in the carotid sinus and aortic arch |
| Controller | Cardiovascular centres in the brainstem |
| Actuators | Heart rate and force; arteriolar tone (systemic vascular resistance); venous tone |
| Set point | Arterial pressure |
| Disturbance | Bleeding: the leak |

**Key point it teaches.** The controller holds pressure near its set point by spending physiological reserve: cardiac output = heart rate × stroke volume, and mean arterial pressure ≈ cardiac output × systemic vascular resistance. Systolic pressure therefore falls late (around 30–40% blood loss), which is why the project adds direct monitoring of **compensatory reserve**.

Files: [`SVG`](figures/fig3_circulation_control_loop.svg) · [`PNG`](figures/fig3_circulation_control_loop.png)

---

## Figure 4. How an ultrasound image of Morison's pouch is formed

![Cross-section: probe on the skin sending a beam through fat, muscle and liver to blood in Morison's pouch and the kidney](figures/fig4_probe_cross_section.png)

**What it shows.** A cross-section under the probe at the right upper quadrant window: gel, skin, fat, muscle, liver, a layer of blood in Morison's pouch, and the kidney beneath. The probe sends pulses and listens for echoes from each boundary.

**Key points it teaches.**
- Depth = speed of sound (1540 m/s in soft tissue) × echo time ÷ 2.
- Fluid, including fresh blood, returns no echoes, so it appears **black (anechoic)** on the screen: the dark stripe between liver and kidney is what a positive scan looks like.
- Gel removes air, which would otherwise reflect almost all the sound.

Files: [`SVG`](figures/fig4_probe_cross_section.svg) · [`PNG`](figures/fig4_probe_cross_section.png)

---

## Using the figures

- **In a paper or thesis:** use the PNG (3× resolution) or convert the SVG to PDF/EPS for vector output. Suggested legend credit: *"Original illustration, trauma_101 project."*
- **Editing:** open the SVG in Inkscape, Illustrator or Figma to change labels, colours or language.
- **Accuracy:** the figures are schematic and not to scale; organ sizes and positions are approximate. Have the clinical team review any figure before publication.

### Regenerating

```bash
pip install playwright && python3 -m playwright install chromium   # needed only for PNG export
python3 tools/gen_body5.py      # rebuilds the body and organ illustration
python3 tools/make_figures.py   # writes figures/*.svg and figures/*.png
```

Organ shapes and positions are defined as landmark point lists in `tools/gen_body5.py`; edit them to refine the anatomy.

## Also in this repository

- [`docs/`](docs/): the interactive course *Trauma hemorrhage for engineers* (10 lessons, quizzes, cases, eFAST explorer, robotic-eFAST simulation). Open `docs/index.html`, or publish with GitHub Pages from the `/docs` folder.
- [`notes/`](notes/): research notes and the reference list.

> **Not clinical guidance.** For research planning and teaching only.

## Licence

No licence has been chosen yet. Until one is added, all rights are reserved by the repository owner.
