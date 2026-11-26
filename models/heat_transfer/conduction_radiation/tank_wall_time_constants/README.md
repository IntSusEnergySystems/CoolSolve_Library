# Transient response of a tank wall

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0412`

Example 3.3-1 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2009). A tank wall separates a cold fluid from a
hot fluid. Part (a) solves the steady state: convection resistance at the two
wall surfaces (as in the original, both taken with the liquid coefficient
`h_bar_liq`) and conduction through the wall give the heat transfer rate and
the two surface temperatures. The model then computes the two equilibration
time constants of the wall: the internal diffusive one (`tau_dif`) and the
external lumped one (`tau_lumped`).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid wall with convection boundaries) |
| **Size** | 19 equations (largest block: 1) |
| **Source** | EES example of the F-Chart *Introduction to Engineering Heat Transfer* collection (2009) |
| **Authors** | G. F. Nellis, S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified (see *Verification*) |

## Problem statement

A tank wall of area `A_c` = 1 m² and thickness `th` = 0.008 m separates a cold
fluid at `T_cold` = 126.85 °C from a hot fluid at `T_hot` = 226.85 °C. The wall
material has `k` = 20 W/m-K, `c` = 400 J/kg-K and `rho` = 8000 kg/m³. The
liquid-to-wall heat transfer coefficient is `h_bar_liq` = 5000 W/m²-K and the
gas-to-wall coefficient is `h_bar_gas` = 100 W/m²-K. Determine (a) the
steady-state heat transfer rate and surface temperatures, and the time
constants of the internal (diffusive) and external (lumped) equilibration
processes of the wall.

## Model

Steady state (part (a), as in the original):

$$\dot q = \frac{T_{hot}-T_{cold}}{2 R_{conv,liq} + R_{cond}}, \quad
R_{conv,liq} = \frac{1}{\bar h_{liq} A_c}, \quad R_{cond} = \frac{th}{k A_c}$$

with the two surface temperatures `T_0 = T_cold + q_dot*R_conv_liq` (cold side)
and `T_L = T_hot - q_dot*R_conv_liq` (hot side).

Internal equilibration: `alpha = k/(rho*c)` and the diffusive time constant
`tau_dif = th^2/(4*alpha)`.

External equilibration: gas convection at the two surfaces,
`R_conv_gas = 1/(2*h_bar_gas*A_c)`, against the wall heat capacity
`C_total = A_c*th*rho*c`, giving the lumped time constant
`tau_lumped = R_conv_gas*C_total`.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `k`, `c`, `rho` wall material | 20 W/m-K, 400 J/kg-K, 8000 kg/m³ | `q_dot` heat transfer rate | 125 000 W |
| `T_cold` / `T_hot` fluid temperatures | 126.85 °C / 226.85 °C | `T_0` / `T_L` surface temperatures | 151.85 °C / 201.85 °C |
| `h_bar_liq` liquid-side coefficient | 5000 W/m²-K | `alpha` thermal diffusivity | 6.25·10⁻⁶ m²/s |
| `h_bar_gas` gas-side coefficient | 100 W/m²-K | `tau_dif` diffusive time constant | 2.56 s |
| `th` / `A_c` wall thickness / area | 0.008 m / 1 m² | `tau_lumped` lumped time constant | 128 s |

The wall conduction takes half of the total resistance; convection at the two
surfaces takes the other half. The external lumped time constant is 50 times
the internal diffusive one (128 s / 2.56 s).

## How to run

```bash
coolsolve ./tank_wall_time_constants.eescode
```

Fully explicit model (19 independent equations, largest block 1): no guesses,
`.initials` or `coolsolve.conf` needed.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![Steady-state temperature profile](figures/tank_wall_time_constants_profile.png)  + one-line caption -->

## Niche

The library models lumped cooling of a body (`CSL-0343`) and transient
conduction in a plane wall (`CSL-0340`), but no model that contrasts the two
equilibration time scales of a wall — internal diffusion `th²/(4α)` and
external lumped convection — next to the steady-state operating point that the
wall equilibrates from. This textbook example fills that slot in
`heat_transfer/conduction_radiation`.

## Verification

Compared with the EES stored solution of the `.eez` companion of the source
file (`ees-examples-raw/uncategorized/example_3.3-1_transient_response_of_a_tank_wall.eez`,
EES 11.912) with `compare_solution.py --ees-units` (which converts the four `T`
variables of the reference from K to °C):

```
19 common variables, 0 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 0
Only in EES reference: A
```

All 19 common variables agree exactly (maximum relative difference 0); the
model is pure algebra, no property calls. The extraneous reference record `A`
(value 1) has no counterpart in the code: no variable `A` exists in the
equations (the wall area is `A_c`), so it is a leftover record of the original
file, not a missing variable. Results were also recomputed by hand
(q_dot = 100 K / (4·10⁻⁴ K/W) = 125 000 W, tau_dif = 2.56 s, tau_lumped = 128 s).

## Source and attribution

Authors: G. F. Nellis and S. A. Klein, *Introduction to Engineering Heat
Transfer*, Cambridge University Press, 2009 (Example 3.3-1). EES example
© F-Chart Software, MIT via EES-Community/ees-examples. Source file:
`uncategorized/example_3.3-1_transient_response_of_a_tank_wall.ees` of the
`ees_examples` collection (candidate `EEX-018`); the binary `.eez` companion
(`ees-examples-raw/uncategorized/example_3.3-1_transient_response_of_a_tank_wall.eez`)
carries the stored solution used as verification reference.

## Conversion log

- **2026-11-25 — import**: `ees_extract.py` on the `.EES` file extracted from
  the `.eez` zip (EES 11.912, unit system `SI MASS RAD PA K J`). Unit
  conversion by hand (ees_import.md §6): `T_cold` 400 K → 126.85 °C, `T_hot`
  500 K → 226.85 °C; `th` = 0.8 cm, written with `Convert(cm,m)` in the
  original, becomes `th = 0.008 [m]` (the `Convert` call is removed). The RAD
  trigonometric setting is unused (no trigonometric function in the model).
  `q_dot`, `T_0` − `T_cold`, `T_L` and the two time constants involve only
  temperature differences and material properties: no other equation changed.
  Directives `$UnitSystem` and `$Tabstops` removed; licence/display tags
  (`{$ID$…}` York International 10-user licence, `{$PX$144}`, `{$ST$ON}`)
  removed by the extractor.
- **Level**: equations 19 (< 50: 0), largest block 1 (≤ 5: 0), no
  functions/arrays (0), no multi-zone (0), no dynamics/off-design (0), no
  curated guesses (0) → score 0 → level 1.

## Limitations and CoolSolve gaps

Physical: the steady state uses the liquid coefficient at both surfaces and
the external process uses the gas coefficient at both surfaces, as in the
original; the wall stays lumped in `tau_lumped` (valid when Biot ≪ 1). No
CoolSolve gap blocks this model (`missing_features` is empty).

## Related models

None (`related` is empty). Nearest neighbours by topic: `CSL-0340`
(transient conduction in a plane wall) and `CSL-0343` (lumped capacitance
cooling).
