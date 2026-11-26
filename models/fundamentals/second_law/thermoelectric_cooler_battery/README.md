# Thermoelectric cooler and battery mass

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0405`

Energy budget of a thermoelectric cooler operated at a fixed coefficient of
performance: the heat rate pumped at the cold side follows from the thermal
resistance between the cold and hot sides and their temperature difference,
the COP gives the electrical power, and the mass of batteries needed to power
the cooler for two days follows from the battery specific energy.

| | |
|---|---|
| **Category** | Fundamentals › Second law and exergy |
| **Fluids** | none |
| **Size** | 12 equations, all explicit (largest block: 1) |
| **Source** | Nellis & Klein, *Introduction to Engineering Heat Transfer*, Cambridge University Press, 2021 — example 1.1 ([EES file](https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%201/example%201.1.eez)) |
| **Authors** | G.F. Nellis and S.A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified (see *Verification*) |

## Problem statement

A wall separates the cold side of a thermoelectric cooler (T_C = −15 °C) from
its hot side (T_H = 30 °C); the thermal resistance between the two is
R = 5.3 K/W. The cooler operates with a COP of 0.5. The cooler is powered by
batteries with a specific energy of 120 W-h/kg. Determine (a) the heat rate
absorbed at the cold side, (b) the electrical power, (c) the heat rate
rejected at the hot side and (d) the mass of batteries required to operate
the cooler for two days.

## Model

The heat rate through the wall is driven by the temperature difference and
the resistance:

$$\dot q_{wall} = (T_H - T_C)/R, \qquad \dot q_C = \dot q_{wall}$$

The COP defines the electrical power and the heat rejected at the hot side:

$$COP = \dot q_C/\dot w, \qquad \dot q_H = \dot q_C + \dot w$$

The battery mass follows from the total energy over the operating time and
the battery specific energy:

$$W = \dot w\, t, \qquad m = W/ed$$

All equations are explicit; `T_C` and `T_H` enter only through their
difference, so they are stored in °C (a °C difference equals a K difference).

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `T_C` cold-side temperature | −15 °C | `q_dot_C` heat rate at the cold side | 8.49 W |
| `T_H` hot-side temperature | 30 °C | `w_dot` electrical power | 16.98 W |
| `R` thermal resistance | 5.3 K/W | `q_dot_H` heat rate at the hot side | 25.47 W |
| `COP` coefficient of performance | 0.5 | `W` energy for 2 days | 2.934 MJ |
| `ed` battery specific energy | 432 000 J/kg (120 W-h/kg) | `m` battery mass | 6.79 kg |
| `time` operating time | 172 800 s (2 days) | | |

## How to run

Open `thermoelectric_cooler_battery.eescode` in the CoolSolve GUI and press
*Solve*, or from a terminal:

```bash
coolsolve ./thermoelectric_cooler_battery.eescode
```

No guesses needed (all equations explicit).

## Results

| Quantity | Value |
|---|---:|
| `q_dot_wall` = `q_dot_C` | 8.4906 W |
| `w_dot` | 16.9811 W |
| `q_dot_H` | 25.4717 W |
| `W` (2 days) | 2.934 MJ |
| `m` battery mass | 6.792 kg |

Hand check: (30 − (−15))/5.3 = 8.4906 W; 8.4906/0.5 = 16.9811 W;
16.9811 × 172 800 = 2.9343 MJ; 2 934 340/432 000 = 6.7925 kg.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. battery mass or
     power vs thermal resistance (Parametric tab),
     figures/thermoelectric_cooler_battery_*.png -->

## Verification

The CoolSolve solution was compared with the solution stored in the original
EES file (extracted from `example_1.1.eez`, EES X11.917) with
`compare_solution.py thermoelectric_cooler_battery.sol reference/ees_variables.csv --ees-units`
(the reference temperatures are stored in K and were converted to °C by the
tool):

> Converted EES reference values: T_C (K->C), T_H (K->C)
>
> 12 common variables, 0 differ (rtol=0.001); only in EES: 0; only in
> CoolSolve: 0

Maximum relative difference over the 12 variables: 2.7·10⁻¹⁰ (exact up to the
precision of the stored values). The stored values were also cross-checked by
hand: every equation of the model is explicit and reproduces the stored
solution.

## Source and attribution

Example 1.1 of **G.F. Nellis and S.A. Klein**, *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021, distributed as an EES
example by F-Chart Software:
`https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%201/example%201.1.eez`
(companion text file `Case_Study/example_1.1.ees` of the ees-examples
collection; inventory candidate `EEX-371`).

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the `.EES` file contained
  in the companion `.eez` zip): unit system `SI MASS RAD PA K J` (K
  temperatures, RAD trigonometry — neither used in any equation except
  `ConvertTemp`/`Convert`). No lookup or parametric table, 12 variables with
  their stored solution. The licence tag `{$ID$ #0002: For developmental use
  by S.A. Klein, F-Chart Software Klein}` and display tags were removed by the
  extractor.
- **2026-11-25 — unit conversion by hand** (ees_import.md §6): `T_C` and
  `T_H` stored in °C (−15 °C and 30 °C) instead of the `ConvertTemp(C,K,…)`
  calls of the original (K values 258.15 K and 303.15 K); the heat rate uses
  only their difference, so the equations are unchanged. `Convert` calls
  replaced by converted values: `ed = 432000` (120 W-h/kg × 3600 s/h) and
  `time = 172800` (2 days × 86400 s/day). The `$UnitSystem` and `$TabStops`
  directives were removed. Comments kept as in the original; no `[-]` unit
  annotations.
- **Level**: equations 12 (< 50) → 0; largest block 1 → 0; no functions,
  arrays or multi-zone structure → 0; no calibration/off-design/dynamics → 0;
  no curated guesses → 0. Score 0 → level 1.

## Limitations and CoolSolve gaps

- The cooler itself is not modelled: the COP is an imposed constant, as in
  the original example. The wall heat rate is the only load.

## Related models

None (no other thermoelectric model in the library).
