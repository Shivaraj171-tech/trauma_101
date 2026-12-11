# 1. Problem statement and clinical workflow

*Working document for the ICMR-funded project "Robotics and AI-assisted system for early Hemorrhage assessment in Trauma care". Engineering interpretation of the clinical problem; to be reviewed with the clinical team.*

## 1.1 The clinical problem in one paragraph

Bleeding is among the leading causes of death after injury, and many of those deaths happen in the first hours. Two things make it hard to catch early. First, the body hides blood loss: heart rate and vessel tone rise to keep blood pressure normal until roughly 30% of blood volume is gone, so the commonest bedside number (systolic pressure) falls late. Second, the bedside imaging test used to look for internal bleeding, eFAST ultrasound, depends on the operator, is often done once, and misses small or early bleeds. The window for life-saving action (blood, tranexamic acid, surgery or embolisation) is short, and in many Indian hospitals there is not always a trained sonographer at the bedside when the patient arrives.

Supporting figures, all to be checked against primary sources before formal use (see [`data/epidemiology.csv`](../data/epidemiology.csv)):

| Measure | Value | Source |
|---|---|---|
| Share of trauma deaths due to hemorrhage | 30–40% | Kauvar, Lefering & Wade 2006 |
| In-hospital trauma deaths judged preventable, 5 Indian urban hospitals | 58% | Roy et al., BMC Health Serv Res 2017 |
| TXA benefit when given within 3 h (death due to bleeding) | RR 0.72 | CRASH-2 |
| TXA harm when first given after 3 h | RR 1.44 | CRASH-2 |
| CRI vs SBP for predicting need for life-saving intervention | AUROC 0.83 vs 0.62 | Johnson et al. 2018 (n = 89) |

## 1.2 How doctors handle it today (simplified)

```mermaid
flowchart TD
  A[Pre-alert from ambulance] --> B[Team assembles, roles assigned, blood ready]
  B --> C[Arrival: handover, primary survey xABCDE]
  C --> D{Catastrophic external bleeding?}
  D -- yes --> D1[Tourniquet / pressure / packing] --> E
  D -- no --> E[Vitals, IV/IO access, bloods incl. lactate and group-and-match]
  E --> F[eFAST during the primary survey]
  F --> G{Hemodynamically stable?}
  G -- no, eFAST positive abdomen --> H[Theatre: laparotomy; activate MTP; TXA within 3 h]
  G -- no, eFAST negative --> I[Look elsewhere: chest, pelvis, long bones, external; consider IR]
  G -- yes, eFAST positive --> J[CT with contrast; observe; consider angio-embolisation]
  G -- yes, eFAST negative --> K[CT if mechanism warrants; serial exam and repeat eFAST]
  K -. deteriorates .-> G
```

The decision rules behind this chart are in [`data/efast_disposition_rules.csv`](../data/efast_disposition_rules.csv). Local protocols take precedence; this is a teaching summary, not a protocol.

## 1.3 Where the gaps are, and where engineering can help

| Gap in today's workflow | Consequence | Project response |
|---|---|---|
| eFAST needs a skilled operator at the bedside | Delayed or missed scans in resource-limited settings | Robot-positioned probe with guided or autonomous window acquisition (Module A) |
| One-off scan, read by eye | Small or evolving bleeds missed; no objective trend | AI free-fluid detection with a confidence output and serial re-scanning (Module B) |
| Blood pressure falls late | Compensated shock is under-recognised | Physiological reserve estimate from arterial or PPG waveforms (Module C) |
| Information arrives in pieces | Decisions rely on the leader's synthesis under pressure | Fused risk display that combines imaging and physiology, with the evidence shown (Fusion) |

## 1.4 What the system is not

- Not a replacement for clinical judgement or for CT; it supports triage and trend monitoring.
- Not a treatment device. It does not decide on surgery or transfusion.
- Not validated. All performance numbers in this repository come from other groups' studies.

## 1.5 Open questions for the clinical team

1. Which patient group comes first: adult blunt torso trauma only, or penetrating and paediatric too? (Performance differs; see [`data/efast_performance.csv`](../data/efast_performance.csv).)
2. What is the reference standard for "hemorrhage": CT, operative findings, transfusion within 24 h, or a composite?
3. Is an arterial line available early enough for Module C, or must it work from finger PPG alone?
4. Where would the robot physically sit during a resuscitation without blocking the team?
