# 3. Ultrasound physics, knobology and artefacts

*Handbook chapter 3. Everything needed to understand why an eFAST image looks the way it does, which settings change it, and which artefacts fool humans and AI.*

---

## 3.1 Sound in tissue

| Quantity | Value / formula | Comment |
|---|---|---|
| Speed of sound, soft tissue | **1540 m/s** (assumed by all scanners) | Fat ~1450, bone ~3000–4000, air ~330 m/s ⚠ verify exact values |
| Wavelength | λ = c / f | 3.5 MHz → 0.44 mm; 5 MHz → 0.31 mm; 10 MHz → 0.15 mm |
| Depth from echo time | d = c · t / 2 | 13 µs round-trip per cm of depth |
| Acoustic impedance | Z = ρ · c | Units: rayl (kg m⁻² s⁻¹) |
| Reflected intensity fraction | R = ((Z₂ − Z₁)/(Z₂ + Z₁))² | Soft tissue/air: ~99.9% reflected → nothing beyond air is seen |
| Attenuation | ≈ **0.5 dB per cm per MHz** in soft tissue (rule of thumb) | Round trip doubles it. Higher frequency → less penetration |

**Worked example (why low frequency for the abdomen):** at 3.5 MHz, a target 15 cm deep loses about 0.5 × 3.5 × 30 = 52 dB on the round trip. At 10 MHz it would lose 150 dB — far beyond the scanner's dynamic range. Hence curvilinear 2–5 MHz probes for abdominal FAST, and 5–12 MHz linear probes for the superficial pleural line.

## 3.2 How the image is formed

1. The probe's piezoelectric elements send a short pulse (2–3 cycles).
2. Echoes return from interfaces; the time gives depth, the amplitude gives brightness.
3. Many scan lines side by side build a 2D **B-mode** (brightness mode) image, tens of frames per second.

<p align="center"><img src="../figures/fig5_pulse_echo_bmode.svg" alt="Pulse, echoes, A-mode and line-by-line B-mode build-up through skin, fat, muscle, liver, blood in Morison’s pouch and kidney." width="100%"></p>

*Animated figure. Pulse, echoes, A-mode and line-by-line B-mode build-up through skin, fat, muscle, liver, blood in Morison’s pouch and kidney. PNG still: [`figures/fig5_pulse_echo_bmode.png`](../figures/fig5_pulse_echo_bmode.png).*

### Resolution

| Type | What it is | Set by |
|---|---|---|
| **Axial** | Separating two points along the beam | Half the spatial pulse length; better with higher frequency |
| **Lateral** | Separating two points side by side | Beam width; best at the focal zone |
| **Elevational (slice thickness)** | Thickness of the imaged slice | Probe lens; a thick slice can "partial-volume" a small fluid stripe with adjacent tissue |
| **Temporal** | Frame rate | Depth (deeper = slower), number of lines, number of focal zones |

## 3.3 Echogenicity vocabulary

| Term | Appearance | Examples |
|---|---|---|
| **Anechoic** | Black, no echoes | Fresh blood, urine, bile, pleural/pericardial fluid |
| **Hypoechoic** | Darker than surroundings | Clotted blood (can be!), muscle, renal medulla, seminal vesicles |
| **Isoechoic** | Same as surroundings | Clot next to liver can be nearly invisible |
| **Hyperechoic** | Brighter | Diaphragm, pleura, pericardium, perirenal fat, bone surface |

**Important trap:** fresh free blood is anechoic, but **clotted blood becomes hypo- or even isoechoic** and can look like organ tissue. Delayed scans and active clot formation are causes of false negatives. AI trained only on "black stripe = blood" will miss clotted hemoperitoneum.

## 3.4 Probes

| Probe | Frequency | Footprint | Use in eFAST |
|---|---|---|---|
| **Curvilinear (convex)** | ~2–5 MHz | Wide, curved | Abdominal windows (RUQ, LUQ, pelvis); some use it for the subxiphoid view and lungs |
| **Phased array** | ~1–5 MHz | Small, flat | Cardiac views; fits between ribs; can do whole eFAST |
| **Linear** | ~5–15 MHz | Flat | Pleural line for pneumothorax; vascular access |

Many systems run eFAST entirely with one curvilinear or phased-array probe to save time. A robotic system will probably carry **one probe** — which one is a design decision with trade-offs (rib access vs field of view vs pleural detail).

## 3.5 Knobology: the controls that matter

| Control | What it does | eFAST guidance |
|---|---|---|
| **Preset** | Loads frequency, dynamic range, filters for an application | Use abdominal or FAST preset; cardiac preset flips the orientation marker |
| **Depth** | How far down the image shows | Set so the region of interest fills the screen; RUQ typically 12–16 cm ⚠ verify; include the area behind the kidney and the diaphragm |
| **Overall gain** | Amplifies all echoes | Too high: fills fluid with noise (false negative). Too low: makes tissue look like fluid (false positive). Tune so fluid in the bladder or gallbladder is black and liver is mid-grey |
| **Time-gain compensation (TGC)** | Gain by depth, to correct attenuation | Usually leave sliders in a straight line on modern machines |
| **Focus** | Narrowest beam depth | Place at or just below the interface being examined |
| **Frequency** | Trade-off penetration vs resolution | Lower for obese patients |
| **Dynamic range / compression** | Number of grey levels | Narrower = more contrast; helps see thin fluid stripes |
| **Harmonic imaging** | Uses echoes at twice the transmit frequency | Reduces clutter; often on by default |
| **Freeze / cine loop** | Stores the last seconds | Review sweeps frame by frame |

**For the robot and the AI:** these settings change image statistics substantially. Either control them (fixed presets per window, logged with every clip) or train on wide variation. Record them in the data: they are part of the input.

## 3.6 Modes besides B-mode

| Mode | What it shows | eFAST use |
|---|---|---|
| **M-mode** (motion) | One scan line plotted against time | Lung sliding ("seashore" vs "barcode/stratosphere"); pericardial effusion timing; IVC diameter change |
| **Colour Doppler** | Direction and velocity of flow | Distinguish vessels from fluid collections; not part of standard eFAST |
| **Power Doppler** | Flow presence (sensitive, no direction) | "Lung pulse"/sliding confirmation in some protocols; organ perfusion |
| **Contrast-enhanced ultrasound (CEUS)** | Microbubble contrast shows perfusion and active bleeding | Used in some centres for solid organ injury in stable patients and children; not standard eFAST |

## 3.7 Artefacts: the complete list you need

Artefacts come from the scanner's assumptions failing: that sound travels straight, at 1540 m/s, reflects once, and attenuates evenly.

| Artefact | Cause | Appearance | eFAST relevance |
|---|---|---|---|
| **Acoustic shadowing** | Strong reflector or absorber (bone, gas, stones) blocks the beam | Black band behind | **Rib shadows** hide parts of Morison's pouch and the spleen; move between ribs or rotate the probe obliquely. Bowel gas shadows the pelvis |
| **Posterior acoustic enhancement** | Fluid attenuates less than tissue | Bright band behind a fluid structure | Behind the bladder: can make the area behind it look brighter (and hide fluid) unless gain is adjusted |
| **Reverberation** | Sound bounces between two parallel reflectors | Repeated, equally spaced lines | **A-lines** in the lung (normal or pneumothorax) |
| **Comet tail / ring-down** | Reverberation in tiny structures | Short bright vertical tail | From the pleura or gas bubbles |
| **B-lines** | Vertical laser-like lines from pleura to the bottom of the screen, move with sliding | | Their presence at a point **rules out pneumothorax at that point** |
| **Mirror image** | Strong curved reflector (diaphragm) creates a mirrored copy of the liver/spleen above it | Liver tissue appears above the diaphragm | Normal mirror image means **no** fluid in the pleural space at that point; its loss suggests pleural fluid (hemothorax) |
| **Edge (refraction) shadow** | Beam bends at the curved edge of a fluid-filled structure | Thin shadow from the edge of the gallbladder, kidney or bladder | Can look like a fluid stripe or hide one |
| **Side lobe / grating lobe** | Energy outside the main beam | False echoes inside anechoic structures | Can put "debris" in the bladder or fluid |
| **Speckle** | Interference of many sub-resolution scatterers | Granular texture in tissue | Not noise in the usual sense; texture is what the AI learns tissue from |
| **Speed displacement** | Speed differs from 1540 m/s | Interfaces appear shifted | Minor in FAST |
| **Anisotropy** | Reflection depends on beam angle | Pleura/diaphragm brightness changes with angle | Robot probe angle changes image appearance |

## 3.8 What normal vs positive looks like, as physics

- **Normal hepatorenal interface:** a single bright line between liver and the bright perirenal fat. Physics: two soft tissues and fat; specular reflection at the boundary.
- **Positive:** a black stripe or triangle between them. Physics: fluid has no internal scatterers, attenuates little → anechoic, often with enhancement beyond.
- **Clotted blood:** internal scatterers appear as fibrin forms → heterogeneous, hypoechoic, sometimes "sentinel clot" that is brighter near the injured organ.

## 3.9 Acoustic safety

Two on-screen indices from the output display standard:

| Index | Meaning | Note |
|---|---|---|
| **Mechanical index (MI)** | Risk of mechanical (cavitation) effects; roughly peak rarefactional pressure ÷ √frequency | US FDA 510(k) Track 3 limits: MI 1.9 and derated I<sub>SPTA.3</sub> 720 mW/cm² (ophthalmic much lower; Health Canada uses the same values) |
| **Thermal index (TI)** (TIS, TIB, TIC) | Ratio of output power to that needed to raise tissue temperature by 1 °C | Relevant for long dwell times, e.g. a robot holding a probe in one place, and for obstetric scans |

**ALARA** ("as low as reasonably achievable"): use the lowest output and shortest time that gives a diagnostic image. International safety requirements for diagnostic ultrasound equipment are in **IEC 60601-2-37:2024** (edition 3.0). For a robot, this means: avoid unnecessary dwell in one spot, and log output settings.

Probe surface temperature and contact pressure are separate safety issues for a robotic system (Chapter 11).

## 3.10 Image quality: what makes a scan "adequate"

An adequate eFAST window shows:

1. The **whole potential space**, from one end to the other (e.g. the entire hepatorenal interface, the diaphragm and the liver tip).
2. Correct **gain** (fluid black, tissue grey).
3. A **sweep** through the space, not a single plane — fluid can sit just off-plane.
4. Appropriate **depth** with the area behind the organs visible.

These are the criteria a view-quality classifier (Module B1) needs to learn; they are also what a human expert rates.

---

**Sources and further reading**

- Ultrasound physics primers: Radiopaedia articles on artefacts, attenuation and acoustic impedance. https://radiopaedia.org
- IEC 60601-2-37:2024. https://webstore.iec.ch/publication/78093
- ACEP Sonoguide, FAST and lung ultrasound modules (free). https://www.acep.org/sonoguide/basic/fast
- Lichtenstein DA, Mezière GA. Relevance of lung ultrasound in the diagnosis of acute respiratory failure: the BLUE protocol. Chest 2008;134:117–125.
- The POCUS Atlas (teaching images and clips). https://www.thepocusatlas.com

- Health Canada, Guidelines for the safe use of diagnostic ultrasound. https://www.canada.ca/en/health-canada/services/environmental-workplace-health/reports-publications/radiation/guidelines-safe-use-diagnostic-ultrasound.html
[← Physiology](./02-physiology-of-hemorrhage.md) · [Handbook index](./README.md) · [Next: eFAST technique →](./04-efast-technique.md)
