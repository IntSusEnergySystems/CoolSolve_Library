# Conveyor-belt cooling time (lumped capacitance)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0417`

A part (a disk of diameter `D` and thickness `th`) leaves an oven at `T_ini` and
cools on a conveyor belt by convection from its exposed face. The
lumped-capacitance model gives the cooling time `t_cool` needed to reach the
maximum handling temperature `T_max`, and the belt length `L` then sets the
conveyor speed `u_c`. Textbook Example 3.1-1 of Nellis & Klein (2009).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid part, constant properties) |
| **Size** | 17 equations (largest block: 1) |
| **Source** | [EES example, F-Chart Software](https://fchartsoftware.com/ees/examples/examples_heat_transfer_2009/chapter%203/example%203.1-1%20design%20of%20a%20conveyor%20belt.eez) (Nellis & Klein, *Heat Transfer*, Cambridge University Press, 2009, Example 3.1-1) |
| **Authors** | G. F. Nellis, S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` in `model.json`) |

## Problem statement

A metal part of thickness `th = 2 mm` and diameter `D = 10 cm` leaves an oven at
`T_ini = 180 °C` onto a conveyor belt in ambient air at `T_infinity = 20 °C`
(convection coefficient `h_bar = 15 W/m2-K`; part properties `k = 0.35 W/m-K`,
`rho = 1100 kg/m3`, `c = 1900 J/kg-K`). Parts may be handled once they have
cooled to `T_max = 80 °C`. How long must the belt of length `L = 4.572 m`
(15 ft) be traversed, i.e. what conveyor speed does the cooling time impose?

## Model

Lumped capacitance: the part is a single thermal capacitance with convection
from the exposed face (one face of the disk, as in the original: `As` is the
area of that face). The validity check is the Biot number based on the
characteristic length `L_c = V/As`:

- `V = pi*D^2*th/4`, `As = pi*D^2/4`, `L_c = V/As = th`
- `Bi = h_bar*L_c/k = 0.0857 < 0.1`: the lumped-capacitance assumption is valid
- `tau_lumped = V*rho*c/(h_bar*As) = 278.67 s`
- cooling: `T_max = T_infinity + (T_ini - T_infinity)*exp(-t_cool/tau_lumped)`
- conveyor speed: `u_c = L/t_cool`

Temperatures are carried in °C: the cooling equation involves temperature
*differences* only, so the °C values behave exactly like the K values of the
original (no 273.15 added).

| Input | Value | Unit |
|---|---|---|
| `th` | 0.002 (2 mm in the original) | m |
| `k` | 0.35 | W/m-K |
| `D` | 0.1 (10 cm) | m |
| `rho` | 1100 | kg/m3 |
| `c` | 1900 | J/kg-K |
| `h_bar` | 15 | W/m2-K |
| `T_ini` | 180 | °C |
| `T_infinity` | 20 | °C |
| `T_max` | 80 | °C |
| `L` | 4.572 (15 ft) | m |

## How to run

```bash
coolsolve ./conveyor_belt_cooling.eescode
```

Explicit inputs, no guesses needed (`.initials` not required).

## Results

| Variable | Value | Unit |
|---|---|---|
| `L_c` | 0.002 | m |
| `Bi` | 0.0857 | – |
| `tau_lumped` | 278.67 | s |
| `t_cool` | 273.32 | s (≈ 4.6 min) |
| `u_c` | 0.01673 | m/s |
| `u_c` (EES also reports `u_c_fpm`) | 3.293 | ft/min |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![P-h diagram of the cycle](figures/<name>_ph.png)  + one-line caption -->

## Verification

Compared with the EES stored solution of the binary `.eez` companion
(EES 11.911) using `compare_solution.py --ees-units`, which converted the three
`T*` variables of the reference from K to °C:
**17 common variables, 0 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 1**.
Only in EES reference: `u_c_fpm` (dropped per import decision; it converts to the
same `u_c`: 3.2928 ft/min = 0.016727 m/s); only in CoolSolve: `pi`. At
rtol=1e-12 the maximum relative difference is 1.36e-08 (`t_cool`). Hand checks
agree: `tau_lumped = 1100*1900*0.002/15 = 278.667 s`,
`exp(-273.3244/278.6667) = 0.375 = (80-20)/(180-20)`.

## Niche

Closest library model: `CSL-0343` (`lumped_capacitance_cooling`,
`fundamentals/tanks_vessels`) — a *sphere* integrated in time (`INTEGRAL`,
dynamic). This model is a different object and use: the cooling *time* of a
**disk cooled on one face** follows from the exponential lumped solution in a
single algebraic equation (no integration), and the result is a conveyor speed.
No integration, no property calls, no overlap with the sphere ODE model.

## Source and attribution

EES example distributed by F-Chart Software with *Heat Transfer* (G. F. Nellis
and S. A. Klein, Cambridge University Press, 2009), Example 3.1-1, Example 3.1-1
of the textbook; MIT licence via the EES-Community/ees-examples mirror. The
binary `.eez` companion
(`ees-examples-raw/uncategorized/example_3.1-1_design_of_a_conveyor_belt.eez`,
EES 11.911) carries the stored solution used as verification reference;
plain-text source `uncategorized/example_3.1-1_design_of_a_conveyor_belt.ees`.

## Conversion log

- **2026-11-25 — import**: `ees_extract.py` on the inner `.EES` of the `.eez`
  companion (EES 11.911, unit system `SI MASS RAD PA K J`); units converted by
  hand to SI-°C-Pa-J: `th = 0.002 [m]` (2.0 mm), `D = 0.1 [m]` (10 cm),
  `L = 4.572 [m]` (15 ft), `T_ini/T_infinity/T_max = 180/20/80 [°C]`
  (`ConvertTemp(C,K,…)` removed); `Convert(mm,m)`/`Convert(cm,m)`/`Convert(ft,m)`
  removed; `$UnitSystem` and `$TABSTOPS` directives removed; no 273.15 added
  (the cooling equation uses temperature differences only). Output `u_c_fpm`
  (ft/min) dropped per import card; no other equation changed.
- **2026-11-25 — comments**: translated/kept from the original; "Surface area
  exposed to cooling" annotated as one face of the disk (per the source
  description of the example).
- **Level**: equations 17 < 50 → 0; largest block 1 → 0; no functions/arrays → 0;
  not multi-zone → 0; no semi-empirical physics → 0; no curated guesses → 0;
  score 0 → level 1.
- **2026-12-27 — dashboard** `dashboards/main.html`: the belt with the parts cooling along it, the temperature profile and the belt speed against the handling temperature. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- Lumped capacitance requires `Bi << 1` (satisfied here: 0.086); constant
  properties; convection from one face only, radiation neglected (as in the
  original).
- No CoolSolve gaps: the model runs natively in CoolSolve.
