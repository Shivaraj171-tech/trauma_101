# 2. Physiology of hemorrhage, in depth

*Handbook chapter 2. The quantitative picture: how much blood, how it carries oxygen, how the body compensates, why it fails, and what that means for sensing.*

---

## 2.1 How much blood is there?

| Group | Circulating blood volume (approx.) | 70 kg / typical example |
|---|---|---|
| Adult man | ~70 mL/kg (often taught as 7% of body weight) | ~5 L |
| Adult woman | ~65 mL/kg ⚠ verify | ~4.5 L at 70 kg |
| Child | ~80 mL/kg | 20 kg child: ~1.6 L |
| Infant | ~80–90 mL/kg ⚠ verify | 5 kg infant: ~450 mL |
| Pregnancy (late) | Increases by about 30–50% (sources vary) | |

Use **ideal body weight**, not actual weight, in obese patients; fat is poorly perfused.

**Why this matters:** the same absolute loss is a very different fraction of volume. 500 mL is about 10% of an adult's blood but about 30% of a 20 kg child's.

## 2.2 Blood composition (what is being lost)

- **Red cells** carry oxygen bound to haemoglobin. Haematocrit is the red-cell fraction of blood (about 40–50% in men, 36–46% in women, ⚠ verify ranges with your lab).
- **Plasma** carries clotting factors (including fibrinogen), albumin, electrolytes.
- **Platelets** form the first plug at an injury.
- **Bleeding loses whole blood.** This is why modern resuscitation replaces whole blood or its components in balanced ratios rather than saline (Chapter 6).

**Haemoglobin falls late.** Immediately after a bleed the concentration of Hb in the remaining blood is unchanged; it only drops as fluid moves in from the tissues (hours) or as clear fluids are given. A normal first Hb **does not** exclude major bleeding. The European guideline recommends **repeated** Hb measurements for this reason (Rossaint 2023, Rec. 9).

## 2.3 Oxygen delivery: the quantity that actually matters

Shock is a failure of **oxygen delivery (DO₂)** relative to tissue demand (VO₂).

```
CaO₂ = (1.34 × Hb × SaO₂) + (0.003 × PaO₂)        [mL O₂ per dL blood]
DO₂  = CO × CaO₂ × 10                              [mL O₂ per min]
CO   = HR × SV
```

- 1.34 mL O₂ binds per gram of Hb (values of 1.34–1.39 appear in texts).
- 0.003 mL/dL/mmHg is dissolved oxygen, small at normal PaO₂.
- Typical resting adult: CO 5 L/min, Hb 15 g/dL, SaO₂ 98% → CaO₂ ≈ 20 mL/dL → DO₂ ≈ 1,000 mL/min. VO₂ at rest is about 250 mL/min, so **normal oxygen extraction is about 25%**.

**What bleeding does:** stroke volume falls (less filling) → CO falls → DO₂ falls. Tissues initially extract more oxygen (extraction can rise to roughly 60–70% ⚠ verify) so consumption is maintained. Below a **critical DO₂**, consumption becomes supply-dependent and cells switch to anaerobic metabolism → lactate rises. This is the point where "compensation" has run out at the tissue level, even if the blood pressure is still normal.

**Engineering note:** none of DO₂, VO₂ or extraction is measured routinely in the trauma bay. Lactate, base deficit, ScvO₂ (if a central line exists) and clinical perfusion signs are proxies.

## 2.4 The cardiovascular response in detail

### 2.4.1 Frank–Starling

Stroke volume depends on how much the ventricle fills (preload). Less venous return → less stretch → weaker contraction. The heart is not failing; it is empty.

### 2.4.2 Baroreceptor reflex (fast, seconds)

- **Sensors:** stretch receptors in the carotid sinus and aortic arch sense arterial pressure and pulse amplitude. Low-pressure receptors in the atria and great veins sense filling.
- **Integration:** brainstem (nucleus tractus solitarius → vasomotor centre).
- **Effectors:** sympathetic nerves and adrenal medulla (adrenaline, noradrenaline).
  - Heart rate ↑ and contractility ↑
  - Arteriolar constriction (skin, gut, kidney, muscle) → systemic vascular resistance ↑
  - Venoconstriction → blood mobilised from venous reservoirs (splanchnic veins hold a large fraction of blood volume) → preload partly restored

### 2.4.3 Hormonal responses (minutes to hours)

| System | Effect |
|---|---|
| Renin–angiotensin–aldosterone | Angiotensin II constricts vessels; aldosterone retains sodium and water |
| Vasopressin (ADH) | Constricts vessels at high levels; kidney retains water |
| Cortisol | Raises glucose, supports vascular tone |
| Transcapillary refill | Lower capillary pressure draws interstitial fluid into vessels; partly restores volume but **dilutes Hb** |

### 2.4.4 What the bedside sees

| Mechanism | Visible sign |
|---|---|
| Sympathetic drive to heart | Tachycardia |
| Arteriolar constriction | **Diastolic pressure rises → pulse pressure narrows**; cold, pale, mottled skin; slow capillary refill |
| Kidney vasoconstriction | Low urine output |
| Brain perfusion falling | Anxiety → confusion → reduced consciousness |
| Anaerobic metabolism | Raised lactate; base deficit; rapid breathing (compensating for acidosis) |

<p align="center"><img src="../figures/fig9_shock_monitor.svg" alt="The bedside monitor and trend curves across ATLS classes: heart rate rises, pulse pressure narrows and reserve falls before systolic pressure drops. Illustrative values." width="100%"></p>

*Animated figure. The bedside monitor and trend curves across ATLS classes: heart rate rises, pulse pressure narrows and reserve falls before systolic pressure drops. Illustrative values. PNG still: [`figures/fig9_shock_monitor.png`](../figures/fig9_shock_monitor.png).*

**Why systolic pressure falls late:** MAP ≈ CO × SVR. As CO falls, SVR rises in proportion and holds MAP. Systolic pressure falls only when vasoconstriction can no longer keep pace, typically around 30% blood loss (ATLS class III). The **shape** of the arterial waveform and the **pulse pressure** change much earlier, which is the physiological basis for waveform-based reserve monitoring (Section 2.7).

### 2.4.5 The paradoxical bradycardia

Some patients, especially with rapid severe loss, develop a **slow heart rate** (a vagal, "sympathoinhibitory" phase, thought to come from cardiac mechanoreceptors when the ventricle is nearly empty). Heart rate alone is therefore not a monotonic measure of blood loss. ⚠ verify frequency; it is well described in experimental hemorrhage and reported in trauma series.

## 2.5 ATLS shock classes (reference)

Tabulated in [`data/shock_classes_atls.csv`](../data/shock_classes_atls.csv). Key points:

- Classes are **teaching approximations**. Real patients rarely match one column.
- Class II (15–30% loss) is the trap: blood pressure normal, heart rate up, pulse pressure narrow, patient anxious.
- **Base deficit** groupings (0 to −2, −2 to −6, −6 to −10, < −10 mEq/L) were added to the classification in ATLS 10 and are widely used ⚠ verify against the 11th edition.

**Shock index (SI = HR / SBP)** combines two numbers into one that rises earlier than either. Normal is about 0.5–0.7. The 2023 European guideline cites SI ≥ 0.9–1.0 and a narrow pulse pressure (< 40 or < 30 mmHg) as associated with transfusion needs (Rossaint 2023, Rec. 5).

## 2.6 Why bleeding becomes harder to stop: coagulopathy and the "lethal triad/diamond"

### 2.6.1 Trauma-induced coagulopathy (TIC)

Older thinking: coagulopathy came from dilution (saline) and cold. Current understanding: a large proportion of severely injured patients arrive already coagulopathic **before** any fluid, called **acute traumatic coagulopathy** (ATC; reported in up to about a quarter to a third on arrival). Mechanisms, in simplified form:

| Mechanism | What happens |
|---|---|
| Tissue injury + shock | Endothelium releases tissue plasminogen activator; activated protein C rises → anticoagulation and fibrinolysis |
| Fibrinogen depletion | Fibrinogen is the first factor to reach critically low levels in major bleeding |
| Hyperfibrinolysis | Clots break down too fast — the rationale for **tranexamic acid** (blocks plasminogen activation) |
| Platelet dysfunction | Platelets present but work poorly |
| Endotheliopathy | Glycocalyx shedding, leaky vessels |

Iatrogenic contributors: dilution by crystalloids, hypothermia, acidosis, hypocalcaemia from citrate in transfused blood.

### 2.6.2 The lethal triad, now often a "lethal diamond"

| Element | Threshold usually quoted | Why it matters |
|---|---|---|
| **Hypothermia** | Core < 35 °C (trauma literature sometimes uses < 36 °C) ⚠ verify | Clotting enzymes slow; platelets malfunction |
| **Acidosis** | pH < 7.2 ⚠ verify | Enzyme activity falls sharply |
| **Coagulopathy** | PT ratio > 1.2 (> 1.5 severe) per European guideline text | More bleeding → more shock → worse acidosis and cooling |
| **Hypocalcaemia** (the "diamond") | Ionised Ca below the normal range, ~1.1 mmol/L ⚠ verify lab range | Calcium is a cofactor for clotting and for heart and vessel contraction; citrate in blood products binds it |

<p align="center"><img src="../figures/fig10_lethal_diamond.svg" alt="The lethal diamond and the guideline actions that break it." width="100%"></p>

*Animated figure. The lethal diamond and the guideline actions that break it. PNG still: [`figures/fig10_lethal_diamond.png`](../figures/fig10_lethal_diamond.png).*

The four reinforce each other. This is why the guideline recommends early rewarming to 36–37 °C (Rec. 18) and keeping ionised calcium normal, especially during massive transfusion (Rec. 31).

## 2.7 Compensatory reserve: the concept behind Module C

**Idea (Convertino and colleagues):** rather than ask "is the pressure low?", ask "how much of the body's ability to compensate is left?" The baroreflex changes the arterial waveform (shape, amplitude, timing) progressively as central blood volume falls. A machine-learning model trained on lower-body negative pressure experiments (which pull blood into the legs and simulate hemorrhage) estimates a **0–100% reserve** from those shape changes.

| Study | Result |
|---|---|
| Johnson et al. 2018, Shock, n = 89 trauma patients | Predicting hemorrhage requiring a life-saving intervention: AUROC 0.83 for the compensatory reserve index vs 0.62 for SBP |
| Convertino et al. 2020, J Trauma Acute Care Surg, n = 285 | Dashboard zones: ≥ 60% (green), 30–59% (yellow), < 30% (red) |

**Confounders a reserve model must handle:** arrhythmias (AF), pacemakers, vasopressors, sedation and ventilation (change venous return), pain and fear (sympathetic drive without blood loss), cold peripheries (poor PPG), motion artefact in the trauma bay. A signal-quality index and an explicit "cannot estimate" output are essential.

## 2.8 Things that mask or mimic hemorrhagic shock

| Factor | Effect |
|---|---|
| **Beta-blockers / calcium-channel blockers** | Blunt tachycardia; patient may lose a lot before HR rises |
| **Pacemaker** | Fixed heart rate |
| **Age** | Less reserve; "normal" SBP may already be shock in someone hypertensive. Some systems treat SBP < 110 mmHg as abnormal in older adults ⚠ verify |
| **Athletes** | Low baseline HR; tachycardia may look "normal" |
| **Pregnancy** | Normal HR higher, BP lower; large volume expansion lets a woman lose a lot before signs; the fetus may be compromised first |
| **Children** | Very strong vasoconstriction keeps BP normal until late, then sudden collapse; tachycardia is the key sign |
| **Pain, fear, alcohol, drugs** | Raise or lower HR independent of volume |
| **Head injury** | Can raise BP (Cushing response: hypertension + bradycardia with raised intracranial pressure) |
| **Spinal cord injury (neurogenic shock)** | Hypotension with **bradycardia** and warm skin (loss of sympathetic tone) — a different kind of shock |
| **Tension pneumothorax, tamponade** | Obstructive shock: low output from blocked filling, not blood loss — both detectable with eFAST |
| **Cardiac contusion** | Cardiogenic component |

**Rule taught to every trauma team:** in an injured patient, **shock is hemorrhagic until proven otherwise**, but always check for the obstructive causes (tension pneumothorax, tamponade), because they have quick specific fixes.

## 2.9 Types of shock (for completeness)

| Type | Problem | Typical in trauma |
|---|---|---|
| Hypovolaemic (hemorrhagic) | Volume loss | Bleeding — by far the commonest |
| Obstructive | Filling or outflow blocked | Tension pneumothorax, cardiac tamponade |
| Cardiogenic | Pump failure | Blunt cardiac injury |
| Distributive | Vessels dilate | Neurogenic (spinal cord), later sepsis |

## 2.10 Timeline of death from hemorrhage (why speed matters)

- Most hemorrhage deaths happen early: in the review by Kauvar et al. (2006), hemorrhage accounted for 30–40% of trauma deaths and a third to over half of those occurred before reaching hospital.
- Tranexamic acid shows the time dependence clearly: in CRASH-2, given within 3 h it reduced death due to bleeding (RR 0.72), and given after 3 h it was associated with harm (RR 1.44).
- The often-quoted "golden hour" is a useful principle (faster is better), not a precise physiological threshold. ⚠ The evidence for a fixed 60-minute cut-off is weak.

## 2.11 Summary for engineers

| Physiological fact | Design implication |
|---|---|
| SBP is held up by vasoconstriction until ~30% loss | Do not use SBP as the ground truth for "early" bleeding; use outcomes (transfusion, intervention) |
| Waveform shape and pulse pressure change early | Physiology module should use continuous waveforms, not spot numbers |
| Hb falls late | Single Hb is a poor label; prefer serial values or transfusion outcomes |
| Coagulopathy starts early and accelerates bleeding | Time-to-detection is a primary outcome, not just accuracy |
| Many confounders change HR and BP | Report performance in subgroups (beta-blockers, elderly, TBI, pregnancy) |
| Obstructive shock mimics hemorrhage | eFAST must include pericardial and lung windows, not only abdominal |

---

**Sources and further reading**

- Rossaint R et al. The European guideline on management of major bleeding and coagulopathy following trauma: sixth edition. Crit Care 2023;27:80. https://pmc.ncbi.nlm.nih.gov/articles/PMC9977110/
- Kauvar DS, Lefering R, Wade CE. Impact of hemorrhage on trauma outcome. J Trauma 2006. https://apps.dtic.mil/sti/pdfs/ADA628017.pdf
- CRASH-2 collaborators, timing analysis. https://pmc.ncbi.nlm.nih.gov/articles/PMC5282847
- Johnson MC et al. Compensatory reserve index. Shock 2018;49(3):295–300.
- Convertino VA et al. Dashboard thresholds. J Trauma Acute Care Surg 2020;89:S169–S174.
- Klabunde RE. Cardiovascular Physiology Concepts (free website). https://cvphysiology.com
- OpenStax Anatomy & Physiology 2e, section 20.4 (homeostatic regulation of the vascular system). https://openstax.org/details/books/anatomy-and-physiology-2e

[← Anatomy](./01-anatomy-for-efast.md) · [Handbook index](./README.md) · [Next: Ultrasound physics →](./03-ultrasound-physics-and-knobology.md)
