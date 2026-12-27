# Square fin in crossflow of saturated liquid R134a

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0416`

Heat rate, fin efficiency and drag force of a fin with a square cross-section
immersed in a crossflow of saturated liquid R134a. The flow orientation —
"from side" or "from corner" — is selected with the string variable `Flow$`
and changes the characteristic length, the average Nusselt-number correlation
and the drag coefficient. Constant liquid properties and a 1-D fin with a
constant cross-section, as in the original example.

| | |
|---|---|
| **Category** | Heat transfer › External convection |
| **Fluids** | R134a (saturated liquid at 260 K, properties given as constants) |
| **Size** | 23 equations (largest block: 1) |
| **Source** | F-Chart Software EES examples, [example 8.8 (.eez)](https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%208/example%208.8.eez) |
| **Authors** | G. F. Nellis, S. A. Klein (University of Wisconsin-Madison) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement

Example 8.8 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021): a fin of square cross-section (side
H = 4 mm, length L = 2.5 cm, conductivity k_m = 320 W/m-K) is exposed to a
free-stream flow of saturated liquid R134a at 260 K (u_f = 3.5 m/s,
T_infinity = 240 K; base temperature T_b = 280 K). The flow either passes
over a flat side of the square or comes onto a corner; each orientation has
its own correlation for the average Nusselt number and drag coefficient.
Compute the heat transfer rate of the fin, its efficiency and the drag force.

## Model

For the active orientation, the characteristic length `W` is the side length
`H` ("from side") or the corner-to-corner distance `2*cos(45°)*H` ("from
corner"). The correlations of the original are:

- from side: `Nusselt_bar_W = 0.102*Re_W^0.675*Pr^(1/3)`, `C_D = 2.1`
- from corner: `Nusselt_bar_W = 0.246*Re_W^0.588*Pr^(1/3)`, `C_D = 1.6`

with `Re_W = rho*u_f*W/mu`. The fin is treated with the standard 1-D
constant-cross-section solution: fin constant `mL = sqrt(h_bar*4/(k_m*H))*L`,
efficiency `eta_fin = tanh(mL)/mL`, heat rate
`q_dot_fin = h_bar*4*H*L*eta_fin*(T_b - T_infinity)` (perimeter 4*H), and
`Bi = (H/2)*h_bar/k_m`.

Inputs: `L`, `H`, `u_f`, `k_m`, `T_b`, `T_infinity`, liquid properties
(`rho`, `k`, `mu`, `Pr`) and `Flow$`. Outputs: `q_dot_fin`, `eta_fin`, `F_D`,
`h_bar`, `Bi`. `P` is given but unused by the equations, as in the original.

## How to run

```bash
coolsolve ./square_fin_crossflow.eescode
```

The constant string condition `$if Flow$='from corner'` selects the active
branch at compile time; both branches of the original are kept (set
`Flow$='from side'` to switch). No guesses needed (solves in 0 iterations).

## Results ("from corner", the default run)

| Variable | EES (stored) | CoolSolve |
|---|---:|---:|
| W [m] | 0.005657 | 0.005657 |
| Re_W [-] | 83 955.75 | 83 955.75 |
| Nusselt_bar_W [-] | 309.94 | 309.94 |
| h_bar [W/m^2-K] | 5 484.50 | 5 484.50 |
| mL [-] | 3.27290 | 3.27290 |
| eta_fin [-] | 0.304663 | 0.304663 |
| q_dot_fin [W] | 26.7347 | 26.7347 |
| C_D [-] | 1.6 | 1.6 |
| F_D [N] | 1.85299 | 1.85299 |
| Bi [-] | 0.034278 | 0.034278 |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![Fin efficiency vs free-stream velocity](figures/square_fin_crossflow_eta.png)  + one-line caption -->

## Verification

Reference: the EES stored solution of the `.eez` companion of the source file
(EES 11.918; the `.eez` is a zip — the inner `Example 8.8.EES` was extracted,
then `tools/ees_extract.py`). The unit conversion was verified with:

```
Converted EES reference values: T_infinity (K->C), T_b (K->C)
22 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 2
```

Maximum relative difference 2.6e-10 on `A_p` (explicit algebra, no property
call in the model). The 2 variables only in CoolSolve are `Flow$` (string
constant) and `pi` (built-in constant), which the reference does not export.

## Source and attribution

EES example of F-Chart Software, distributed with the EES-Community/ees-examples
collection; exercise 8.8 of Nellis & Klein, *Introduction to Engineering Heat
Transfer* (Cambridge University Press, 2021). Authors of the original: G. F.
Nellis and S. A. Klein (University of Wisconsin-Madison). Source file:
`Case_Study/example_8.8.ees` of the ees-examples collection (the binary
companion `ees-examples-raw/Case_Study/example_8.8.eez` holds the stored
solution). License MIT.

## Conversion log

- **2026-11-25 — import**: extracted from the inner `.EES` of
  `example_8.8.eez` with `tools/ees_extract.py` (EES 11.918, 22 variables,
  no tables). Unit system `SI MASS RAD PA K J` converted by hand:
  `T_b = 6.85 °C` (280 K), `T_infinity = -33.15 °C` (240 K); the only
  temperature relation is the difference `T_b - T_infinity` (40 K in both
  systems), so no 273.15 offset enters any equation. Trigonometry: the
  original radian file computes the corner-to-corner length as
  `2*Cos(pi/4)*H`; CoolSolve takes degrees, so the argument becomes
  `Cos(pi/4*180/pi)`. The `Convert(cm,m)`, `Convert(mm,m)` and
  `Convert(kPa,Pa)` calls were replaced by converted values with the original
  value in the comment (L = 0.025 m, H = 0.004 m, P = 500 000 Pa). The
  `{$NC$...}` no-calculate line at the end of the original is not copied; the
  `$TabStops` and `$UnitSystem` directives are dropped. Both `$if` branches
  are kept; `Flow$='from corner'` is the active one, as in the stored
  solution. Comments kept as in the original; `[-]` unit annotations dropped.
- **Level**: equations 23 < 50 → 0; largest block 1 ≤ 5 → 0; no
  functions/arrays → 0; no multi-zone → 0; no off-design → 0; no tuned
  guesses → 0. Score 0 → level 1.
- **2026-12-27 — dashboard** `dashboards/main.html`: the fin coloured by its temperature, its cross-section in the flow, the temperature along the fin and the heat rate against the fin length. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

Constant liquid properties (the R134a values are given at 260 K, not
computed); correlations valid for the ranges of the original example. No
CoolSolve gap: the constant-string `$if` condition is supported and both
branches of the original are kept (`missing_features` is empty).

## Related models

None listed (`related` is empty). Nearest library models: CSL-0109
(circular-fin efficiency and wall factors, function library) and CSL-0349
(transient circular fin) — both concern circular fins, not the square
cross-section with crossflow drag of this example.
