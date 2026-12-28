# Road-load power of a car (rolling resistance and aerodynamic drag)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0403`

Power required to drive a car at constant speed on a level road. The load is
the sum of the tire rolling resistance (rolling coefficient `f` times the
vehicle weight) and the aerodynamic drag (`A_f*C_d*rho*vel^2/2`); the power is
the load times the speed. The original example is a 2010 Toyota Prius at
65 mph; the aerodynamic contribution and the rolling resistance are of the
same order of magnitude at that speed.

| | |
|---|---|
| **Category** | Engines › Performance and emissions |
| **Fluids** | none (constant air density given as input) |
| **Size** | 9 equations (largest block: 1) |
| **Source** | EES example, Case_Study/example_1.6-2.ees ([ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.6-2.ees)) |
| **Authors** | S. A. Klein, G. F. Nellis |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement

Example 1.6-2 of *THERMODYNAMICS* (S.A. Klein and G.F. Nellis, Cambridge
University Press, 2011): determine the power required by a vehicle traveling
at 65 mph, given the air density (0.075 lbm/ft^3), the rolling resistance
coefficient (f = 0.02), the drag coefficient and frontal area of the Prius
(C_d = 0.29, A_f = 21.2 ft^2) and its weight (2930 lbf). The original file
also contains the data of a Ford Escape (C_d = 0.40, A_f = 29.0 ft^2,
W = 3272 lbf) inside a comment; it is not part of the model and is not
reproduced here.

## Model

```
F_r   = f*W                      "rolling resistance of the tires [N]"
F_d   = A_f*C_d*rho*vel^2/2      "aerodynamic drag [N]"
W_dot = (F_r+F_d)*vel            "power [W]"
```

| Variable | Meaning | Unit | Value |
|---|---|---|---|
| rho | density of air | kg/m^3 | 1.201384753 (0.075 lbm/ft^3) |
| f | rolling resistance coefficient | dimensionless | 0.02 |
| vel | velocity of car | m/s | 29.0576 (65 mph) |
| C_d | drag coefficient of the Prius | dimensionless | 0.29 |
| A_f | frontal area of the Prius | m^2 | 1.969544448 (21.2 ft^2) |
| W | weight of the Prius | N | 13033.2893327 (2930 lbf) |

## How to run

```
coolsolve ./road_load_power.eescode
```

Explicit equations only: no guesses (`.initials`), no solver configuration.
No variants.

## Results

| Quantity | Value |
|---|---|
| F_r (rolling resistance) | 260.6658 N |
| F_d (aerodynamic drag) | 289.6913 N |
| W_dot (power) | 15992.05 W (≈ 21.4 hp) |

At 65 mph the two load terms are comparable; the power corresponds to about
21.4 hp, a plausible highway demand for a compact hybrid car.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g. a parametric sweep of W_dot vs vel  + one-line caption -->

## Verification

Reference: the EES solution stored in the binary `.eez` companion of the
source file (`example_1.6-2.eez`, EES 11.912), extracted with
`ees_extract.py`. The file was last run from a parametric study at
`vel = 50 m/s`, so the stored solution corresponds to that speed, not to the
65 mph of the exercise statement. The comparison (`compare_solution.py
--ees-units`) therefore differs by design on the three speed-dependent
variables:

```
| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| A_f | 1.96954 | 1.96954 | 0.00e+00 | ok |
| C_d | 0.29 | 0.29 | 0.00e+00 | ok |
| f | 0.02 | 0.02 | 0.00e+00 | ok |
| F_d | 857.741 | 289.691 | 6.62e-01 | **DIFF** |
| F_r | 260.666 | 260.666 | 8.65e-08 | ok |
| rho | 1.20138 | 1.20138 | 9.16e-09 | ok |
| vel | 50 | 29.0576 | 4.19e-01 | **DIFF** |
| W | 13033.3 | 13033.3 | 8.65e-08 | ok |
| W_dot | 55920.3 | 15992.1 | 7.14e-01 | **DIFF** |

9 common variables, 3 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 0
Only in EES reference: W_dot_hp
```

- The six speed-independent variables agree within **8.65e-08** relative
  (EES stores the converted inputs rounded in their last digits).
- The three **DIFF** rows are the deliberate speed change (50 m/s stored
  run vs 65 mph kept here). Recomputing `F_d` and `W_dot` at vel = 50 m/s
  with the converted inputs reproduces the stored values 857.7405005 N and
  55920.31549 W to within 4e-10 relative: the equations and the unit
  conversion are confirmed by the stored run.
- `W_dot_hp` (74.99 hp in the stored run) was dropped from the model as a
  pure unit-duplicate of `W_dot`.

## Source and attribution

Example 1.6-2 of *THERMODYNAMICS*, S.A. Klein and G.F. Nellis, Cambridge
University Press, 2011; EES example © F-Chart Software, MIT, distributed in
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
(`Case_Study/example_1.6-2.ees`, binary companion `ees-examples-raw/Case_Study/example_1.6-2.eez`).
Original download page in the file header:
<https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%201/example%201.6-2.eez>.

## Conversion log

- **2026-11-25 — import**: extracted from the `.eez` companion
  (`ees_extract.py`, EES 11.912, unit system `SI MASS RAD PA K J`).
  Unit conversion done by hand to SI-°C-Pa-J (no `Convert` calls):
  rho 0.075 lbm/ft^3 → 1.201384753 kg/m^3; vel 65 mph → 29.0576 m/s;
  A_f 21.2 ft^2 → 1.969544448 m^2; W 2930 lbf → 13033.2893327 N.
  Original values kept in the equation comments. `vel = 65 mph` was inside
  an `$ifnot ParametricTable` block: the `$ifnot`/`$elseif`/`$ShowWindow Plot`
  lines (GUI and parametric-study constructs) were dropped and the default
  run (65 mph) kept unconditional. `$TabStops` and `$UnitSystem` directives
  dropped. The commented-out Escape data was left out. `W_dot_hp`
  (`W_dot*Convert(W,hp)`, unit-duplicate output) dropped. Comments in
  English; no correction of the physics (equations unchanged).
- **Level**: equations 9 → 0; largest block 1 → 0; no functions/arrays → 0;
  no multi-zone → 0; no calibration/off-design → 0; no tuned numerics → 0.
  Score 0 → level 1.
- **2026-12-27 — dashboard** `dashboards/main.html`: car with drag and rolling-resistance arrows to scale and power against speed with its two parts. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

The model neglects grade resistance, acceleration and drivetrain losses: it
is the steady road load only, as in the original. No CoolSolve gap blocks
it (`missing_features` empty).

## Related models

None. `CSL-0278` (CO2 emissions of exhaust gas) was considered as nearest
neighbour and rejected: it is an exhaust-emissions model, a different
system.
