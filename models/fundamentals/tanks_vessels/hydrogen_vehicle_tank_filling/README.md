# Filling of a hydrogen vehicle storage tank (fast fill)

🟢 **Level 2 · Intermediate** &nbsp;|&nbsp; ⏱️ **Dynamic** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0378`

Three rigid compressed-hydrogen tanks of a fuel-cell vehicle (65 cm height,
28 cm diameter, 40 l each) are filled in 180 s from a 300 bar supply at
ambient temperature. The unsteady mass and energy balances of the tank
content are integrated over the fill and the state of the hydrogen is read
from the real-fluid property functions with the (u, v) input pair; the model
returns the tank pressure and temperature as functions of time and the fuel
mass added.

| | |
|---|---|
| **Category** | Fundamentals › Tanks and vessels |
| **Fluids** | Hydrogen (real fluid) |
| **Size** | 33 equations (largest algebraic block ≈ 6; `m` and `Utot` are integrator state variables) |
| **Source** | [ees-examples `Case_Study/example_4.5-1.ees`](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_4.5-1.ees) (MIT) |
| **Authors** | S. A. Klein, G. F. Nellis (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@e7e814d — verified (see `verification` in `model.json`) |

## Problem statement

Paraphrased (the book text is copyrighted): a vehicle hydrogen storage system
of three tanks, initially at 60 bar and ambient temperature (25 °C), is
filled through a supply valve in 3 min from a 300 bar source at ambient
temperature. The tanks exchange heat by convection with their wall, kept at
the ambient temperature (`h = 40 W/m²-K`). Determine the final mass of
hydrogen stored and the pressure and temperature at the end of the fill
(and, as the model integrates the balances, their whole trajectory).

## Model

Uniform-state assumptions: the tank content is at a uniform state at every
instant; kinetic and potential energy terms are neglected (as in the
original). The valve is described by the choked-orifice law of the original,
`m_dot = C_valve*sqrt(P_supply - P)` with `C_valve = 2.68e-6 kg/s-Pa^0.5`.

Governing equations (integrated from `t = 0` to `t_fill = 180 s`, step 1 s):

- mass:  `dm/dt = m_dot`
- energy: `dUtot/dt = m_dot*h_supply + Q_dot`, with the wall heat transfer
  `Q_dot = h_conv*A_s*(T - T_wall)`
- state: `u = Utot/m`, `v = V_tank*N_tank/m`, and `P` and `T` read on the
  real fluid `Hydrogen` with the (u, v) input pair — CoolSolve evaluates
  this pair (a 2-line reproducer was run before the import; the registered
  `CS-GAP-PROP-UV` concerns pseudo-pure R407C, not Hydrogen).

Inputs: tank geometry and number, supply pressure and temperature, initial
pressure and temperature, valve coefficient, wall heat-transfer coefficient,
fill time. Outputs: final mass and fuel added, final (and time-dependent)
tank pressure and temperature.

## How to run

```bash
coolsolve ./hydrogen_vehicle_tank_filling.eescode
```

No guesses needed (the model converges with defaults); the `.sol` baseline is
the regression reference. The trajectory is written to
`hydrogen_vehicle_tank_filling-integral.csv` (`$IntegralTable time T_C P_bar m_fuel`,
the columns of the original).

## Results

| Quantity | EES stored | CoolSolve |
|---|---:|---:|
| Initial mass `m_ini` [kg] | 0.5657 | 0.5657 |
| Fuel added `m_fuel` [kg] | 1.4502 | 1.4502 |
| Final mass `m` [kg] | 2.0158 | 2.0158 |
| Final pressure `P_bar` [bar] | 286.41 | 286.41 |
| Final temperature `T_C` [°C] | 85.69 | 85.69 |
| Final wall heat rate `Q_dot` [W] | 5060.8 | 5060.8 |

The tank reaches 286 bar at 85.7 °C: the fast charge heats the gas far above
ambient (compression-like filling), and the temperature peaks near 89 °C
mid-fill and then falls slightly as wall heat transfer overtakes.

![Tank temperature and pressure versus time during the 180 s fast fill](figures/hydrogen_vehicle_tank_filling_trajectory.png)

*Tank temperature (top) and pressure with fuel mass added (bottom) versus
time; matplotlib plot of the CoolSolve trajectory table.*

## Verification

Compared with the solution stored in the `.eez` companion of the source file
(EES 11.912, 34 variables) with `tools/compare_solution.py --ees-units`:
"34 common variables, 1 differ (rtol=0.001); only in EES: 0; only in
CoolSolve: 1". The single flag is `P_bar`, a unit-conversion artifact of the
tool (it multiplies the reference by 1e5 because EES stores the unit "bar",
while the model computes `P_bar` in bar on both sides: 286.4117 against
286.4127, relative difference 3.3e-6). The largest same-unit deviation is
3.5e-5 on `m_dot`; both tools use the reference equation of state of
hydrogen, well within the 0.1 % same-EOS tolerance. The final row of the
trajectory table agrees with the stored solution (85.69 °C, 286.41 bar,
1.45016 kg).

## Niche

No library model covers hydrogen storage (checked with
`grep -ril tank models/fundamentals/tanks_vessels` and a hydrogen search over
`models/`). Against the nearest tank models this one adds **real-gas
hydrogen at high pressure (up to 300 bar) during a filling transient** with
the (u, v) property input pair: `CSL-0351` empties a two-phase n-butane tank
(blowdown), `CSL-0356` blows down an ideal-gas tank, `CSL-0003` is a steady
methane boil-off calculation. The fill-heating physics (temperature rising
from compression-like charging, then relaxing towards the wall temperature)
only appears here.

## Source and attribution

Example 4.5-1 of S. A. Klein and G. F. Nellis, *Thermodynamics*, Cambridge
University Press, 2011; EES example file © S. A. Klein / F-Chart Software,
MIT, via [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
(commit 5c703d0), file `Case_Study/example_4.5-1.ees`. Problem statement
paraphrased, not copied.

## Conversion log

- **2026-11-22 — import**: extracted with `tools/ees_extract.py` from the
  `.eez` companion (EES 11.912, plain-text equations, no tables); unit
  system `SI MASS RAD PA K J` converted by hand to SI-°C-Pa-J: temperatures
  K → °C in the property-call arguments and state outputs (`T` is now the
  °C state temperature; `T_amb`, `T_supply`, `T_ini`, `T_wall` entered as
  25 °C), `Convert()`/`ConvertTemp()` removed with the original values kept
  in the comments (`H_tank` 65 cm, `D_tank` 28 cm, `P_supply` 300 bar,
  `P_ini` 60 bar, `t_fill` `t_fill_min*60`), `P_bar = P*1e-5` and
  `T_C = T` kept as the display aliases of the original; the RAD setting
  concerned nothing (no trigonometric function in the model). The
  `$ShowWindow`/`$HideWindow` GUI directives were dropped, and the
  commented-out initialization block (`Utot`, `m`, `time = 0`) was removed
  (dead code; the state variables are carried by the two `INTEGRAL`
  equations, as in the original). Fluid `Hydrogen` kept (real fluid, as in
  the original; not the ideal-gas `H2`). Comments translated/paraphrased in
  English. No CoolSolve gap blocks the native file.
- **Level**: equations 33 (< 50) → 0; largest algebraic block ≈ 6 (6–30) → 1;
  no functions/arrays → 0; no multi-zone → 0; dynamics → 1; converges with
  default guesses → 0. Score 2 → **level 2**.
- **2026-12-27 — dashboard** `dashboards/main.html`: animated filling of the tanks, gauge, path of the hydrogen in the temperature-density diagram, temperature and pressure over time. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

Physical: uniform-state lumped model with a fixed wall temperature and a
convective coefficient given as a constant; valve law valid while
`P_supply > P` (choked flow); real-fluid properties limited by the CoolProp
Hydrogen model. No CoolSolve gap blocks the file (`missing_features` empty);
the (u, v) input pair is evaluated for `Hydrogen`.

## Related models

- CSL-0351 `butane_tank_blowdown`: the inverse transient (emptying) on a
  two-phase real fluid, same uniform-state balances.
- CSL-0356 `ideal_gas_tank_blowdown`: blowdown of an ideal-gas tank
  (constant heat capacities), the ideal-gas contrast to this real-gas model.
- CSL-0003 `methane_tank_evaporation`: steady boil-off of a cryogenic real
  fluid in a tank.
