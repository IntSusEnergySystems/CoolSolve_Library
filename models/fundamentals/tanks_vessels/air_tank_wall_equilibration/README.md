# Air tank wall equilibration

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0452`

Warm compressed air in a rigid spherical steel tank comes to thermal
equilibrium with the tank wall: the energy given by the cooling air is stored
in the thermal mass of the wall, and air and wall end at one common final
temperature. The model finds that temperature from an energy balance over
air + wall, together with the final air pressure at the (unchanged) tank
volume.

| | |
|---|---|
| **Category** | Fundamentals › Tanks and vessels |
| **Fluids** | Air (ideal gas) |
| **Size** | 20 equations (largest block: 3) |
| **Source** | Klein & Nellis, *Thermodynamics* (Cambridge University Press, 2011), example 3.3-2 — EES example of F-Chart Software |
| **Authors** | S. A. Klein and G. F. Nellis |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified against the EES stored solution (see *Verification*) |

## Problem statement

A rigid spherical tank (inner diameter 10 cm, wall thickness 0.35 mm, steel:
c_s = 471.9 J/kg-K, ρ_s = 7902 kg/m³) initially at 20 °C contains air at
200 °C and 350 psi. The tank is insulated; the air cools down and the wall
heats up until both reach the same temperature. Determine the final
equilibrium temperature, the final air pressure and the masses of air and
tank material.

## Model

- masses: air volume `Vol_a = 4·π·R_t³/3` and wall volume
  `Vol_t = 4·π·((R_t+th_t)³ − R_t³)/3` from the geometry (the original uses
  `R_t` — called "inner diameter" in its comment — as the sphere radius;
  both are kept as written), air mass from the ideal-gas specific volume
  `v_a[1] = Volume(Air, T=T_a[1], P=P_a[1])`;
- rigid tank: `v_a[2] = v_a[1]`;
- energy balance over air + wall (no work, no external heat):
  `m_t·c_s·(T_t[2] − T_t[1]) + m_a·(u_a[2] − u_a[1]) = 0`, with
  `u = IntEnergy(Air, T=…)`;
- thermal equilibration `T_a[2] = T_t[2]`, then
  `P_a[2] = Pressure(Air, T=T_a[2], v=v_a[2])`.

The air internal energy enters the balance only through the difference
`u_a[2] − u_a[1]`, so any property-reference offset cancels: with a
single-property `IntEnergy(T)` ideal-gas call the final temperature depends
only on the mass ratio and the temperature levels.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `R_t` tank radius (comment: diameter) | 10 cm | `T_t[2]` = `T_a[2]` = `T_2_C` final temperature | 64.56 °C |
| `th_t` wall thickness | 0.35 mm | `P_a[2]` final pressure | 1.722 MPa |
| `c_s` / `rho_s` wall material | 471.9 J/kg-K / 7902 kg/m³ | `P_a_2_psi` final pressure | 249.8 psi |
| `T_t[1]` / `T_a[1]` / `P_a[1]` initial state | 20 °C / 200 °C / 350 psi | `m_a` / `m_t` masses | 0.0744 kg / 0.349 kg |

## How to run

```bash
coolsolve ./air_tank_wall_equilibration.eescode
```

No initial guesses are needed. The energy balance solves in 3 iterations.

## Results

CoolSolve: T_t[2] = T_a[2] = 64.560 °C, P_a[2] = 1 722 394 Pa (249.8 psi),
m_a = 0.07443 kg, m_t = 0.34877 kg. The air (≈ 74 g) and the wall (≈ 349 g)
have comparable heat capacities, so the equilibrium temperature sits about
44.6 K above the initial wall temperature.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): plot made in CoolSolve,
     e.g. a parametric sweep of the final temperature vs the initial air temperature,
     figures/air_tank_wall_equilibration_*.png -->

## Verification

Compared with the solution stored in the original EES file (inner `.EES`
extracted from the `.eez` companion, then `tools/ees_extract.py`; EES X11.912,
unit system SI-K, temperatures converted K→°C by `--ees-units`):

```
20 common variables, 2 differ (rtol=0.001); only in EES: 3; only in CoolSolve: 1
| u_a[1] | 339976 | 466059 | 2.71e-01 | **DIFF** |
| u_a[2] | 241437 | 367519 | 3.43e-01 | **DIFF** |
```

- All temperatures, pressures, specific volumes and masses agree. The two
  differences are the air internal energies: CoolProp `Air` and EES `Air` use
  different reference states (constant offset +126 083 J/kg on both `u_a[1]`
  and `u_a[2]`), which cancels in the energy balance — the agreeing final
  temperature confirms it.
- Maximum relative difference over the final temperature (`T_t[2]`, `T_a[2]`,
  `T_2_C`), the pressures (`P_a[2]`, `P_a_2_psi`) and the masses (`m_a`,
  `m_t`): **5.0e-06** (on `m_a`; the stored EES values carry about 10
  significant digits).
- Energy balance re-checked by hand with the EES numbers:
  wall term m_t·c_s·ΔT = 7333.85 J = |air term| m_a·Δu = 7333.85 J.

Without `--ees-units`, `compare_solution.py` reports 6 differences: the five
temperatures (stored in K, CoolSolve in °C, e.g. `T_a[2]` 337.71 K vs
64.56 °C) and the two `u_a` reference offsets above.

## Source and attribution

Example 3.3-2 (*Air in a Tank*) of S. A. Klein and G. F. Nellis,
*Thermodynamics*, Cambridge University Press, 2011, distributed as an EES
example by F-Chart Software through the EES-Community/ees-examples collection
(folder `Case_Study/`). The binary `.eez` companion (zip containing the
`.EES` file) holds the EES stored solution used as verification reference.
Credit: (c) F-Chart Software / G. F. Nellis & S. A. Klein, MIT via
EES-Community/ees-examples.

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py` on the `.EES` extracted
  from the `.eez` zip; CoolSolve 0.5.0): unit system `$UnitSystem SI MASS
  RADIAN J K PA` (K temperatures) converted by hand to SI-°C-Pa-J:
  - `T_t[1] = 20` and `T_a[1] = 200` (the original wrote
    `ConvertTemp(C, K, 20 [C])` etc. to store K); the Celsius values are
    passed directly to `Volume`, `IntEnergy` and `Pressure`;
  - the energy balance needs no change (temperature difference: °C = K);
  - `T_2_C = T_a[2]` replaces `T_2_C = ConvertTemp(K, C, T_a[2])`: the final
    temperature is already in °C;
  - `Convert(cm, m)`, `Convert(mm, m)`, `Convert(psi, Pa)`, `Convert(Pa, psi)`,
    `pi` and the `IntEnergy(Air, T=…)` calls kept as in the original;
  - `$TabStops` directive and EES GUI tags removed; comments translated where
    needed. Level score: 20 equations (0), largest block 3 (0), arrays
    present (1) → level 1.
- The comment of the original calls `R_t` the *inner diameter* while its
  sphere formulas use it as a radius; both are kept as written (the physical
  radius of the air volume is 5 cm).

## Limitations and CoolSolve gaps

- No CoolSolve gap: the native file runs as imported (`missing_features` is
  empty).
- One lumped wall temperature (uniform wall, no transient): the model gives
  the final equilibrium state only, as the original does.
- The wall material properties are constant; radiation and external
  convection are neglected (insulated tank), as in the original.

## Niche and related models

`related` is empty: no library model covers this system. The closest one,
`CSL-0230` *rigid_vessel_water_heat_removal*, also closes a final state with a
constant-volume energy balance, but for water with an imposed heat removal and
no wall thermal mass; here the thermal mass of the tank wall is the heat sink
and the closure is the air–wall thermal equilibration, with a
single-property `IntEnergy(T)` ideal-gas air call.
