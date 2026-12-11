# 2. System architecture (draft)

*A starting architecture for discussion. Component choices are placeholders, not decisions.*

```mermaid
flowchart LR
  subgraph Patient side
    P[(Patient on trauma trolley)]
    US[Ultrasound probe + scanner]
    R[Robot arm + force/torque sensor]
    CAM[Depth camera over the trolley]
    MON[Monitor: ECG, SpO2/PPG, NIBP or arterial line]
  end
  subgraph A [Module A: robotic acquisition]
    A1[Body surface model from depth camera]
    A2[Window localisation: 6 eFAST targets]
    A3[Force-controlled probe placement and sweep]
    A4[Image-quality feedback loop]
  end
  subgraph B [Module B: AI image analysis]
    B1[View classification: which window, adequate?]
    B2[Free-fluid detection and segmentation]
    B3[Lung sliding / pneumothorax detection]
    B4[Per-window result + confidence]
  end
  subgraph C [Module C: physiology]
    C1[Waveform capture and quality check]
    C2[Compensatory reserve / hypovolaemia estimate]
    C3[Trend and alert logic]
  end
  F[Fusion: hemorrhage risk + evidence panel]
  UI[Clinician display and record]
  CAM --> A1 --> A2 --> A3 --> R --> US
  US --> A4 --> A3
  US --> B1 --> B2 --> B4
  B1 --> B3 --> B4
  MON --> C1 --> C2 --> C3
  B4 --> F
  C3 --> F
  F --> UI
  UI -. clinician override / stop .-> R
```

## 2.1 Module A: robotic acquisition

| Function | Approach to evaluate | Requirement (draft) |
|---|---|---|
| Find the windows | Depth camera + body landmark model; map the six eFAST targets (see [`data/efast_windows.csv`](../data/efast_windows.csv) for positions on the project illustration) | Target error small enough that the window is found within one corrective sweep (to be set from phantom data) |
| Place the probe safely | Admittance/impedance control with a force limit; collision checks against the team's working space | Contact force limit agreed with clinicians; hard e-stop; probe can be removed by hand at any time |
| Get a usable image | Closed loop on an image-quality score (Module B1) with small fan/rock/slide adjustments | Usable view within a time budget compatible with the primary survey (eFAST by hand is typically a few minutes) |
| Work around the patient | Avoid wounds, dressings, drains and the chest during compressions | Human in the loop; operator approves each window |

## 2.2 Module B: AI image analysis

- **Inputs:** B-mode clips from each window, with the window label from Module A.
- **Outputs:** per window, `fluid present / absent / inadequate view` plus a confidence; an overlay for the clinician.
- **Known difficulties:** the mimics in [`data/efast_mimics.csv`](../data/efast_mimics.csv) (perinephric fat, seminal vesicles, physiological pelvic fluid, fluid-filled bowel, ascites), clotted blood that is not anechoic, and small volumes. Published detection becomes reliable only above roughly 1,000 mL in one instillation study (see [`data/efast_performance.csv`](../data/efast_performance.csv)).
- **Data:** see [03-data-plan.md](./03-data-plan.md). No open human eFAST dataset was found.

## 2.3 Module C: physiology

- **Idea:** estimate how much compensatory reserve is left from the shape of the arterial or PPG waveform, instead of waiting for blood pressure to fall. The best-known published approach is the compensatory reserve measurement (Convertino and colleagues); see [`data/technology_evidence.csv`](../data/technology_evidence.csv).
- **Development data:** open waveform databases (VitalDB, PhysioNet). These are not trauma populations, so local trauma data is needed for validation.
- **Output:** a 0–100% reserve trend with zones (≥ 60 / 30–59 / < 30, Convertino 2020) and a rate-of-change alert.

## 2.4 Fusion and display

Keep it explainable. A first version can be a transparent rule set (for example, a positive window plus falling reserve raises the alert level) before any learned fusion model. The display should always show the evidence (images and trend), not only a score.

## 2.5 Safety architecture (summary)

- Independent hardware e-stop and force limit outside the software stack.
- Every robot motion requires a live operator (dead-man or approve-to-move).
- AI outputs are advisory and labelled with confidence; "inadequate view" is a first-class output, never silently a negative.
- Full logging of images, robot state and outputs for audit and post-market review.

Details: [04-safety-and-regulatory.md](./04-safety-and-regulatory.md).
