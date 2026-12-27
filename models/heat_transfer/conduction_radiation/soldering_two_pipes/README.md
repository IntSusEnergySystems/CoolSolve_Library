# Pipes being soldered together (straight-fin efficiency)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0450`

A torch brings the ends of two pipes to the melt temperature for soldering. Each pipe
loses heat to the air by convection and is treated as a straight fin of uniform
cross-section: the torch must supply, to each pipe, the heat rate that reaches the tip
of that fin, `q_dot = 2*(T_m - T_infinity)/R_fin` with the fin resistance built from the
efficiency `eta_fin = tanh(mL)/mL`. The exercise is repeated with an insulating sleeve
on each pipe, next to the joint: the bare length becomes the fin and the sleeved length adds a
pure conduction resistance, giving `q_dot2`.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid pipe, air treated through a constant heat-transfer coefficient) |
| **Size** | 20 equations (largest block: 1) |
| **Source** | [EES example](https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%203/example%203.5.eez) of *Introduction to Engineering Heat Transfer*, Example 3.5 (plain-text mirror: EES-Community/ees-examples, `Case_Study/example_3.5.ees`) |
| **Authors** | G.F. Nellis, S.A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see verification field) |

## Problem statement

Example 3.5 of *Introduction to Engineering Heat Transfer* (G.F. Nellis and S.A. Klein,
Cambridge University Press, 2021 — the header comment of the original file says
"EXAMPLE 1.3: Pipes being Soldered Together"): two pipes (inner diameter 4.0 inch,
thickness 0.375 inch, conductivity 150 W/m-K, length 2.5 ft) must be soldered; the ends
are held at the melt temperature T_m = 230 °C while the pipes convect to air at
T_infinity = 20 °C with h_bar = 20 W/m^2-K. How much heat must the torch supply?
Part (b) repeats the calculation when an 8-inch insulating sleeve covers each pipe
next to the joint.

## Model

Each pipe is an extended surface of uniform cross-section (area `A_c = pi/4*((D_in+2*th)^2-D_in^2)`,
perimeter `per = pi*(D_in+2*th)`), with fin parameter `mL = Sqrt(h_bar*per/(k*A_c))*L`,
efficiency `eta_fin = Tanh(mL)/mL` and resistance `R_fin = 1/(eta_fin*h_bar*per*L)`,
as in the original. The Biot number of the wall (`Bi = th*h_bar/k`) is computed for
information. With the insulating sleeve, the fin length becomes `L - L_ins` and the
sleeve adds `R_ins = L_ins/(k*A_c)` in series.

Inputs: `D_in`, `th`, `k`, `h_bar`, `T_infinity`, `L`, `L_ins`.
Outputs: `q_dot` (bare pipes), `q_dot2` (with sleeve); the intermediate results
`Bi`, `mL`, `eta_fin`, `R_fin`, `mL2`, `eta_fin2`, `R_fin2` are also solved.

## How to run

```
coolsolve ./soldering_two_pipes.eescode
```

No guesses are needed. Every equation has one unknown, and the file solves in
one pass. No variants and no `coolsolve.conf`.

## Results

| Quantity | Value | Unit |
|---|---:|---|
| Bi | 0.00127 | dimensionless |
| mL | 2.9706 | dimensionless |
| eta_fin | 0.3349 | dimensionless |
| q_dot (torch, bare pipes) | 812.4 | W |
| mL2 (bare length with sleeve) | 2.1785 | dimensionless |
| eta_fin2 | 0.4474 | dimensionless |
| q_dot2 (torch, with sleeve) | 449.2 | W |

The insulating sleeve divides the required torch power by 1.8 (812 W → 449 W).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/ -->

## Verification

Compared with the solution stored in the original EES file (from the `.eez` companion of
the plain-text mirror). The stored temperatures are in K (the original runs in
`SI MASS PA K J`), so the comparison uses `--ees-units`, which converts them to °C:

```
20 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1
```

(the extra CoolSolve variable is the built-in constant `pi`). Without `--ees-units`
only `T_infinity` and `T_m` differ, by construction (K in the reference, °C in the
model). Maximum relative difference taken from the heat rates: **7.2e-11**
(`q_dot2`, stored 449.1950729 W vs CoolSolve 449.1950729324 W; `q_dot`: 2.4e-11).
The model is pure algebra (no property calls), so agreement is at rounding level.

## Source and attribution

Example 3.5 of *Introduction to Engineering Heat Transfer*, G.F. Nellis and S.A. Klein,
Cambridge University Press, 2021; EES file distributed by F-Chart Software with the
book examples (`example%203.5.eez`, which contains the binary `Example 3.5.EES` used
here). The plain-text mirror is published under MIT by the EES-Community/ees-examples
repository. Published in the library under MIT.

## Conversion log

- **2026-11-26 — import**: `ees_extract.py` on the `Example 3.5.EES` extracted from the
  `.eez` (EES X11.917, 20 variables, no tables; plain-text mirror `example_3.5.ees`
  has the same equations but no stored solution). Unit system of the original
  `SI MASS PA K J` converted by hand to the CoolSolve SI-°C-Pa-J: `T_infinity = 20 [°C]`
  (was `ConvertTemp(C,K,20 [C])` = 293.15 K) and `T_m = 230 [°C]` (was 503.15 K); both
  only feed the difference `T_m - T_infinity`, so nothing else changes. Removed the
  `$UnitSystem` and `$TabStops` directives. Kept as in the original:
  `Convert(inch,m)`, `Convert(ft,m)`, `pi`, `Sqrt` and the hyperbolic `Tanh`
  (its argument is dimensionless; it is *not* a trigonometric function, so no 180/pi
  factor). Comments paraphrase the original; all equations unchanged.
- **Level**: score of docs/taxonomy.md §3: equations 20 (< 50) → 0; largest block 1 → 0;
  no functions/arrays → 0; no multi-zone → 0; no semi-empirical physics → 0; no curated
  guesses → 0; total 0 → level 1 (the inventory guessed level 2).
- **2026-12-27 — documentation**: each pipe has a sleeve, next to the joint (`q_dot2` has
  the factor 2). The equations are unchanged.
- **2026-12-27 — dashboard** `dashboards/main.html`: the two pipes and the torch, bare and with sleeves, the temperature along them and the torch heat against the heat transfer coefficient. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

Physical: one-dimensional fin assumption of uniform cross-section on a pipe wall
(usual straight-fin approximation, as in the original); constant properties and
h constant. No CoolSolve gap blocks the native file (`missing_features` empty).

## Related models

CSL-0109 (`fin_efficiency_and_wall_factors`): fin efficiency of annular (circular) fins
and wall factors — the closest library model. This model is a different object: a
straight fin of uniform cross-section applied to a pipe wall (the pipe itself is the
fin), with a sleeve variant; it does not use CSL-0109's correlations.
