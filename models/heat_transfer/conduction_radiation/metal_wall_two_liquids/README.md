# Metal wall separating two liquids

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0439`

A metal wall separates a hot liquid from a cold liquid. The model computes the
steady-state heat rate through the wall and the temperatures of its two
surfaces from the convection–conduction resistance chain, then the two
equilibration time constants discussed in the example: the internal diffusive
time of the wall and the external lumped time based on a gas-side convection
coefficient.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none |
| **Size** | 19 equations, all explicit (largest block: 1) |
| **Source** | Nellis & Klein, *Introduction to Engineering Heat Transfer* (Cambridge University Press, 2021), Example 6.2 — EES example distributed by F-Chart Software |
| **Authors** | G.F. Nellis, S.A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified against the EES stored solution (see *Verification*) |

## Problem statement

A metal wall of thickness L = 0.8 cm and area A_c = 1 m² separates a hot
liquid at 500 K from a cold liquid at 400 K, each convecting with the wall
with heat-transfer coefficient h_bar_liq = 5000 W/m²-K. The wall has
k = 20 W/m-K, ρ = 8000 kg/m³, c = 400 J/kg-K. Determine:

- **(a)** the steady-state heat rate through the wall and the temperature of
  each wall surface;
- **(b)** the diffusive time constant that characterises the internal
  equilibration of the wall;
- **(c)** the lumped time constant of the wall exchanging with a gas at the
  same temperatures, with gas-side coefficient h_bar_gas = 100 W/m²-K.

## Model

Steady state (part (a)): the heat rate crosses the two convection resistances
and the conduction resistance in series,

$$\dot q = \frac{T_{hot} - T_{cold}}{2\,R_{conv,liq} + R_{cond}}, \qquad
R_{conv,liq} = \frac{1}{\bar h_{liq} A_c}, \qquad R_{cond} = \frac{L}{k A_c},$$

and the surface temperatures follow: T_0 = T_cold + q̇·R_conv_liq (cold side),
T_L = T_hot − q̇·R_conv_liq (hot side).

Equilibration times (parts (b)–(c)): the wall thermal diffusivity
α = k/(ρc) gives the internal diffusive time τ_dif = L²/(4α); the wall
capacity C_total = A_c·L·ρ·c behind the gas-side resistance
R_conv_gas = 1/(2·h_bar_gas·A_c) gives the external lumped time
τ_lumped = R_conv_gas·C_total.

## How to run

Open `metal_wall_two_liquids.eescode` in the CoolSolve GUI and press *Solve*,
or from a terminal:

```bash
coolsolve ./metal_wall_two_liquids.eescode
```

All equations are explicit: no guesses (`.initials`) are needed.

## Results

| Quantity | Value | | Quantity | Value |
|---|---:|---|---|---:|
| `q_dot` heat rate | 125 000 W | | `alpha` diffusivity | 6.25e-06 m²/s |
| `T_0` cold-side surface | 151.85 °C | | `tau_dif` diffusive time | 2.56 s |
| `T_L` hot-side surface | 201.85 °C | | `R_conv_gas` gas resistance | 0.005 K/W |
| `R_conv_liq` / `R_cond` | 0.0002 / 0.0004 K/W | | `C_total` wall capacity | 25 600 J/K |
| | | | `tau_lumped` lumped time | 128 s |

The diffusive time (2.56 s) is much shorter than the external lumped time
(128 s): with a gas, the wall equilibrates internally far faster than it
follows the fluid temperatures.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): plot made in CoolSolve,
     e.g. a parametric sweep, figures/metal_wall_two_liquids_<type>.png -->

## Verification

The model was solved in CoolSolve and compared with the solution stored in
the original EES file (`.eez` companion, extracted with `ees_extract.py`)
using `compare_solution.py --ees-units`, which converts the stored K
temperatures to °C:

```
19 common variables, 0 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 0
Only in EES reference: A
```

`A` is a stale Variable-Information record of a variable that is no longer in
the equations of the file; it is ignored. The temperatures agree exactly:
EES 425 K / 475 K = 151.85 °C / 201.85 °C. Every value was also recomputed by
hand (all equations are explicit algebra); the agreement is exact
(max. rel. diff 0.0 within the printed rtol = 0.001).

## Source and attribution

Example 6.2 of **G.F. Nellis and S.A. Klein**, *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021. The EES implementation is
one of the book examples distributed by F-Chart Software (MIT licence, mirror
`EES-Community/ees-examples`). Source file:
`Case_Study/example_6.2.ees` of the `ees_examples` collection
(inventory candidate `EEX-246`); the stored solution used for the verification
comes from the binary `.eez` companion (`ees-examples-raw/Case_Study/example_6.2.eez`).

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py` on the `.EES` file inside the
  `.eez` zip): unit system `SI MASS RAD PA K J` converted by hand to the
  CoolSolve SI-°C-Pa-J system: `T_cold = 400 K` → 126.85 °C and
  `T_hot = 500 K` → 226.85 °C (original values kept in the comments). The heat
  rate uses only the difference T_hot − T_cold, and the surface temperatures
  then come out in °C; the model contains no other absolute-temperature
  relation, so no 273.15 is added anywhere else. The RAD trigonometric setting
  is unused (no trigonometric function). `L = 0.8 [cm]*Convert(cm, m)` kept as
  in the original. Comments kept in English; standard header added. No
  equation changed beyond the two input temperatures.
- The stored-solution record of variable `A` (value 1) does not correspond to
  any equation of the file; it is a leftover of an older version and was not
  imported.
- **Level**: equations 19 (< 50) → 0; largest block 1 (≤ 5) → 0; no
  function/array structure → 0; no multi-zone/discretised structure → 0; no
  calibration/off-design/dynamics → 0; no curated guesses → 0. Score 0 →
  **level 1**.

## Limitations and CoolSolve gaps

- None: the model is fully explicit algebra and runs unchanged in CoolSolve.
- Physical scope, as in the original: the steady state assumes both liquids
  stay at their bulk temperatures; part (c) lumps the wall (Biot number ≪ 1
  for the gas-side exchange is implicitly assumed by the lumped formulation).

## Related models

- `CSL-0340` *transient_conduction_plane_wall*: the library transient-wall
  model, which solves the wall conduction in time rather than reducing it to
  resistance and time constants.
- `CSL-0438` *platinum_thermometer*: another time-constant exercise of the
  same chapter family (lumped thermometer bead), not the same system.
- `CSL-0412` *tank_wall_time_constants*: time constants of a storage-tank
  wall, same folder.
