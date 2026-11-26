# Second-law efficiency of a two-source power system

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0400`

A power system receives heat from two reservoirs — 25 kW at 825 °C and 50 kW
at 240 °C — with a dead state at 20 °C, and produces 12 kW. Its second-law
efficiency is the produced power divided by the sum of the exergy rates of
the two heat inputs (each heat rate times its Carnot factor); a closure on a
reversible system receiving the same two heat rates reproduces the same
efficiency.

| | |
|---|---|
| **Category** | Fundamentals › Second law and exergy |
| **Fluids** | none |
| **Size** | 12 equations, all explicit (largest block: 1) |
| **Source** | EES-Community/ees-examples — Klein & Nellis, *Thermodynamics* (Cambridge University Press, 2011), example 7.2-1 |
| **Authors** | S. A. Klein, G. F. Nellis (F-Chart Software / University of Wisconsin-Madison) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified against the EES stored solution (see *Verification*) |

## Problem statement

Heat is transferred at 25 kW from a reservoir at 825 °C and at 50 kW from a
reservoir at 240 °C; the surroundings are at 20 °C and the system produces
12 kW of power. Determine the second-law efficiency, i.e. the ratio of the
produced power to the exergy rate associated with the two heat-transfer
processes, and check it against the power that a reversible system receiving
the same heat rates would produce.

## Model

- exergy rate of a heat input at absolute temperature $T$:
  $\dot X_Q = \dot Q\,(1 - T_0/T)$ with $T_0$ the dead-state temperature;
- second-law efficiency: $\eta_2 = \dot W_{out}/(\dot X_{Q,HT} + \dot X_{Q,MT})$;
- reversible closure: entropy balance
  $\dot Q_{HT}/T_{HT} + \dot Q_{MT}/T_{MT} = \dot Q_{0,rev}/T_0$ and energy
  balance $\dot Q_{HT} + \dot Q_{MT} = \dot W_{out,rev} + \dot Q_{0,rev}$,
  then $\eta_{2,check} = \dot W_{out}/\dot W_{out,rev}$.

Temperatures are stored in °C; every Carnot factor and every $Q/T$ term of
the entropy balance uses the absolute temperature $T + 273.15$ (the original
stores K).

| Inputs | Value | Outputs | Value |
|---|---:|---|---:|
| `Q_dot_HT` | 25 000 W (25 kW in the original) | `X_dot_Q_HT` | 18 326.3 W |
| `Q_dot_MT` | 50 000 W (50 kW in the original) | `X_dot_Q_MT` | 21 436.2 W |
| `W_dot_out` | 12 000 W (12 kW in the original) | `Q_dot_0_rev` | 35 237.5 W |
| `T_HT` / `T_MT` / `T_0` | 825 / 240 / 20 °C | `W_dot_out_rev` | 39 762.5 W |
| | | `eta_2` = `eta_2_check` | 0.30179 |

## How to run

```bash
coolsolve ./two_source_second_law_efficiency.eescode
```

No guesses needed (all equations explicit).

## Results

| Variable | EES | CoolSolve |
|---|---:|---:|
| `X_dot_Q_HT` [W] | 18 326.276 | 18 326.276 |
| `X_dot_Q_MT` [W] | 21 436.227 | 21 436.227 |
| `Q_dot_0_rev` [W] | 35 237.497 | 35 237.497 |
| `W_dot_out_rev` [W] | 39 762.503 | 39 762.503 |
| `eta_2` | 0.301792 | 0.301792 |
| `eta_2_check` | 0.301792 | 0.301792 |

Hand check: the Carnot factors are 1 − 293.15/1098.15 = 0.73305 (HT) and
1 − 293.15/513.15 = 0.42872 (MT), so the exergy rates are 18 326.3 W and
21 436.2 W; η₂ = 12 000/39 762.5 = 0.30179, equal to the reversible closure.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a sweep of eta_2 vs T_MT,
     figures/two_source_second_law_efficiency_eta2.png -->

## Verification

Compared with the EES solution stored in the binary source (`.eez` companion,
extracted with `tools/ees_extract.py`, EES 11.912):
`compare_solution.py --ees-units` reports **12 common variables, 0 differ
(rtol=0.001)**, with the three temperatures converted K → °C by the tool.
All variables agree to the last printed digit; the maximum relative
difference is 0 (exact). The stored solution is not flagged stale, and the
hand recomputation above confirms it.

## Source and attribution

Example 7.2-1 of **S. A. Klein and G. F. Nellis**, *Thermodynamics*,
Cambridge University Press, 2011; EES file © F-Chart Software, distributed by
the EES-Community/ees-examples repository (commit 5c703d0), MIT licence.
Source: `https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_7.2-1.ees`
(text export; the binary companion with the stored solution is
`https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%207/example%207.2-1.eez`).
Inventory candidate `EEX-270`.

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the inner `EXAMPLE
  7.2-1.EES` of the `.eez` companion): unit system `SI MASS RAD PA K J`
  (radian setting unused, no trigonometry in the model) → converted by hand
  to the CoolSolve SI-°C system: `Convert(kW,W)` and `ConvertTemp(C,K,…)`
  removed, `Q_dot_HT = 25000 [W]` (25 kW in the original), `Q_dot_MT = 50000`
  (50 kW), `W_dot_out = 12000` (12 kW), `T_HT = 825 °C`, `T_MT = 240 °C`,
  `T_0 = 20 °C`; `+273.15` added inside every `T_0/T` ratio and every `Q/T`
  term (Carnot factors, entropy balance). No `$UnitSystem` directive (the
  CoolSolve system is fixed). Comments translated to English, standard header
  added; the equations are otherwise unchanged. Verification unaffected
  (exact agreement, see above).
- **Level**: 12 equations (< 50 → 0), largest block 1 (≤ 5 → 0), no
  functions/arrays (0), single component (0), explicit textbook algebra (0),
  no curated guesses (0) → score 0 → level 1.

## Limitations and CoolSolve gaps

None: the model is a set of explicit algebraic equations and runs as is in
CoolSolve.

## Related models

None at import time: the library has no other two-source second-law model.
`CSL-0228` (*r113_heat_pump_second_law*) also computes a second-law
efficiency, but of a refrigerant heat-pump cycle (Carnot COP between
saturation temperatures) — a different system; `CSL-0350`
(*curzon_ahlborn_max_power*) is an endoreversible engine at maximum power —
also a different system.
