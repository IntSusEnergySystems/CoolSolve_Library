# Fire extinguishing system discharge (air-cushion water tank)

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⏱️ **Dynamic** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0379`

A 50-gal fire-extinguishing tank is 80 % full of water (the agent) pressurised
by an air cushion at 100 psi. When the valve opens, the expanding gas pushes
the water out through a valve of linear resistance 10 psi/gpm. The model
integrates three coupled ODEs (two liquid/gas volume balances and the ideal-gas
pressure balance of the isothermal cushion) over 120 s and gives the pressure,
the gas volume and the remaining liquid as functions of time; at 120 s the
pressure has fallen from 100 to 49.6 psi and 10.17 gal have been expelled.

| | |
|---|---|
| **Category** | Fundamentals › Tanks and vessels |
| **Fluids** | Water (agent, constant ρ = 998.2 kg/m³), air cushion (constant R = 287 J/kg-K; no property calls) |
| **Size** | 20 equations (largest algebraic block: 3, the coupled rates; 3 integrated states) |
| **Source** | Klein & Nellis, *Thermodynamics*, Cambridge University Press, 2011, example 2.6-1 (F-Chart Software EES example, EES-Community/ees-examples) |
| **Authors** | S. A. Klein and G. F. Nellis (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@e7e814d — verified (see verification field) |

## Problem statement

Example 2.6-1 of Klein & Nellis (2011): a fire-extinguishing system is a tank
of volume V = 50 gal, 80 % filled with liquid agent (water) and pressurised by
an air cushion at P_ini = 100 psi, at 20 °C. The water leaves through a valve
whose pressure drop is linear in the flow rate, ΔP = R_v·V̇ with
R_v = 10 psi/gpm. Find the tank pressure and the volume of water remaining
after 120 s of discharge (and the volume expelled).

## Model

Two coupled zones in a rigid tank of constant total volume: the liquid
(volume `V_f`, constant density `rho`) and the air cushion (volume `V_g`,
ideal gas at constant `T`, hence isothermal). With the linear valve law and
`P_atm` downstream:

- valve law (liquid mass balance): `0 = (P − P_atm)/R_v + dVfdt`
- constant tank volume: `dVfdt + dVgdt = 0`
- ideal-gas mass balance of the cushion (isothermal, `P·V_g` constant):
  `V_g·dPdt + P·dVgdt = 0`
- states, integrated from the initial fill: `P = P_ini + Integral(dPdt, time, 0, t_sim)`,
  likewise `V_g` and `V_f`; `t_sim = 120 s`

Inputs: `V`, `T`, `f`, `P_ini`, `R_v`, `P_atm` (and the constants `R`, `rho`;
`T` and `rho` are not used by the equations, as in the original). Outputs: the
state at `t_sim` (`P`, `V_g`, `V_f`, rates) and the reporting variables
`P_psi`, `V_f_gal`, `V_expel_gal`. The `$IntegralTable` tabulates the
trajectory of `time`, `P`, `V_g`, `V_f`, `P_psi`, `V_f_gal`.

## How to run

```bash
coolsolve ./fire_extinguisher_discharge.eescode
```

No guess file needed (the dynamic solver takes the initial values from the
`Integral` bases); no `coolsolve.conf`. The run writes the trajectory to
`fire_extinguisher_discharge-integral.csv` and appends it to the `.sol`
baseline. `$IntegralAutoStep` of the original is recognised by CoolSolve for
EES compatibility but not interpreted (warning at parse time); the built-in
adaptive integration is used.

## Results (t = 120 s)

| Variable | Value | Unit |
|---|---:|---|
| `P` | 341 749 | Pa (49.57 psi) |
| `V_g` | 0.076 370 | m³ |
| `V_f` | 0.112 900 | m³ (29.825 gal) |
| `V_expel_gal` | 10.1749 | gal |
| `dVfdt` | −2.200·10⁻⁴ | m³/s |
| `dPdt` | −984.47 | Pa/s |

Balances at 120 s: expelled volume `V_f_ini − V_f` = 0.151 416 − 0.112 900 =
0.038 516 m³ = **10.1749 gal** = `V_expel_gal` (exact closure). Isothermal
cushion: `P·V_g` = 26 099.4955 Pa·m³ at 120 s against `P_ini·V_g_ini` =
26 099.4955 Pa·m³ — conserved to 5·10⁻¹¹ relative (exact ODE invariant; the
6.8·10⁻⁵ deviation of `P` from the EES value is the integration tolerance of
the trajectory, not a balance error). The tank does not empty in the 120 s
horizon: full expulsion would need `V_g → V`, i.e.
`P → P_ini·V_g_ini/V` ≈ 137.9 kPa, still above `P_atm` = 101.325 kPa.

![Pressure and liquid mass during the discharge](figures/fire_extinguisher_discharge_trajectory.png)

*Trajectory of the tank pressure (left axis) and of the liquid mass
`rho·V_f` (right axis) over the 120 s discharge, from the CoolSolve
`-integral.csv` output of the `$IntegralTable` of the model.*

## Verification

Compared with the solution stored by EES in the binary `.eez` companion of the
source file (21 variables, `compare_solution.py --ees-units`; the EES file
stores `T` in K). Summary quoted from the tool:

> 21 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0

All 21 variables agree; the largest relative deviation, computed from the
`.sol` and the reference, is **1.5·10⁻⁴** on the final rate `dPdt`, with the
states at 6.8·10⁻⁵ (`P`, `P_psi`) — the integration-tolerance level (EES
adaptive `$IntegralAutoStep` vs the CoolSolve adaptive integrator; the model
has no property call). The inputs `P_ini` and `R_v` differ from the stored
values by 9·10⁻⁸ and 3·10⁻⁸ (EES's psi and gpm conversion constants differ
from the SI exact ones in the 8th digit). Checks: `ees-stored-solution`,
`energy-balance`.

## Source and attribution

- S. A. Klein and G. F. Nellis, *Thermodynamics*, Cambridge University Press,
  2011, example 2.6-1 "Fire extinguishing system"; EES example © F-Chart
  Software, MIT, distributed in the EES-Community/ees-examples collection
  (commit 5c703d0, `Case_Study/example_2.6-1.ees`) with the binary `.eez`
  companion (EES 11.912) whose stored solution is the verification reference.
- Original download page pointed to by the file header:
  `https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%202/example%202.6-1.eez`.
- Library source inventory: `sources/ees_examples/inventory.csv`, row `EEX-187`.

## Conversion log

- **2026-11-22 — import**: extraction of the `.eez` companion (EES 11.912,
  unit system `SI MASS RAD PA K J`) with `tools/ees_extract.py`; 21 stored
  variables taken as the verification reference. The equations are unchanged
  except the items below.
- **2026-11-22 — unit conversion** (by hand, ees_import.md §6, K → °C):
  `V = 0.1892705892 m³` (50 gal), `T = 20 °C` (the original
  `ConvertTemp(C,K,20)` removed), `P_ini = 689475.7293 Pa` (100 psi),
  `R_v = 1.0928413108E9 Pa-s/m³` (10 psi/gpm), `P_atm = 101325 Pa` (1 atm);
  reporting variables `P_psi = P/6894.757293` and
  `V_f_gal = V_f/0.003785411784` (original `Convert(Pa,psi)` and
  `Convert(m^3,gal)`), same for `V_expel_gal`. No `Convert` call is left; no
  `$UnitSystem` directive. The unit annotations of the original
  (`0.8 [-]`, `[gal]`, `[psi]`…) follow the new values.
- **2026-11-22 — directives dropped** (card decision): `$TabStops` and
  `$ShowWindow Plot` (GUI/plot-window lines) are not in the library file.
  `$IntegralTable time,P,V_g,V_f,P_psi,V_f_gal` is **kept** (supported by
  CoolSolve, space-separated) so the trajectory ships with the model;
  `$IntegralAutoStep Vary=1 Min=5 Max=2000 Reduce=1e-3 Increase=1e-5` is kept
  as written (recognised for EES compatibility, not interpreted — one warning
  per run). The brace comment of the original (the commented-out "arbitrary
  values of variables" block) is kept as in the original.
- **2026-11-22 — `Max` rewrite**: none needed — `Max(V_f, 0 [m^3])` of the
  original parses and runs as written (guard for a tank emptying before
  `t_sim`, not active at 120 s).
- **Level**: 20 equations → 0; largest algebraic block 3 → 0; no
  functions/arrays → 0; two-zone tank (gas cushion over liquid) → 1;
  dynamics → 1; solves from built-in defaults → 0. Score 2 → level 2 (the
  inventory guessed 2; a chapter-2 textbook exercise, but the coupled
  two-zone ODE system goes beyond a single-process level-1 exercise).
- **2026-12-27 — dashboard** `dashboards/main.html`: animated tank, gauge and jet, expansion of the air in the p-V diagram with the work done so far, pressure and water volume over time. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

None blocking: the library file runs in CoolSolve as transcribed (every change
logged above); `missing_features` is empty. The faithful original (with its
`Convert(psi/gpm, Pa-s/m^3)` call) does **not** parse: `gpm` is missing from
CoolSolve's `CONVERT` unit table — registered as `CS-GAP-CONVERT-GPM`
(P3); the library import converts the inputs by hand anyway (ees_import.md
§6). Physical limitation: constant agent density and isothermal, constant-R
cushion (textbook chapter-2 level; no thermodynamic property of the agent is
needed).

## Related models

- `CSL-0320` *r12_tank_discharge_heat_supply*: tank discharge of a real fluid
  (R12) with heat supply, steady uniform-state; here the discharge is dynamic
  and the tank has a gas cushion.
- `CSL-0351` *butane_tank_blowdown*: dynamic blowdown of a uniform-state tank
  (single zone, real fluid); here two zones (liquid + ideal-gas cushion).
- `CSL-0356` *ideal_gas_tank_blowdown*: steady/uniform single-zone ideal-gas
  blowdown; here the gas pushes an incompressible liquid out.
- `CSL-0378` *hydrogen_vehicle_tank_filling*: the inverse transient (tank
  filling), uniform-state.

The same IDs, and only IDs, are in `model.json` `related` (back-links added).
