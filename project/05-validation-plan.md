# 5. Validation plan (staged draft)

*Each stage has a clear exit criterion before the next starts. Numeric targets are left for the team to set with a statistician.*

```mermaid
flowchart LR
  S1[Stage 1<br/>Bench and phantom] --> S2[Stage 2<br/>Healthy volunteers] --> S3[Stage 3<br/>Retrospective clinical data] --> S4[Stage 4<br/>Prospective observational<br/>silent mode] --> S5[Stage 5<br/>Prospective with<br/>results shown]
```

| Stage | What is tested | Main measures | Exit criterion (to set) |
|---|---|---|---|
| 1. Bench and phantom | Robot accuracy, force control, e-stop, window finding on a FAST phantom with fluid inserts | Window localisation error, contact force, time per window, AI detection on phantom | All safety tests pass; time per full eFAST within budget |
| 2. Healthy volunteers (ethics approval) | Comfort, safety, image quality vs an expert sonographer | Image-quality score per window (expert-rated), force, time, volunteer comfort | Non-inferior image quality to expert for agreed windows |
| 3. Retrospective data | Module B and C models on existing clips and waveforms | Sensitivity, specificity, AUROC with 95% CI, per window and subgroup; calibration | Meets pre-registered targets on held-out patients |
| 4. Prospective observational, silent mode | Whole system alongside normal care; outputs not shown to the team | Diagnostic accuracy vs reference standard; lead time of reserve alert vs clinical recognition; workflow time | Safety and accuracy targets met; no workflow delay |
| 5. Prospective, results shown | Effect on decisions | Time to hemorrhage control, time to blood, TXA within 3 h, appropriate CT/theatre decisions | Defined with clinicians; may need a randomised or stepped design |

## Points to get right early

- **Pre-register** the analysis plan and primary outcome (CTRI for prospective work).
- **Reference standard:** the same for everyone and blinded from the index test where possible.
- **Inadequate views** count in the analysis (report them, don't drop them).
- **Subgroups:** sex, BMI, pregnancy, children, penetrating vs blunt, time from injury.
- **Comparator:** the expert human eFAST, done the same way, on the same patients.
- **Serial scans:** analyse change over time, not only the first scan.
