# Steam and liquid water equilibrating in a rigid tank

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0456`

A closed, rigid and insulated tank of 10 m³ contains 1 m³ of liquid water at
40 °C and 9 m³ of steam at 600 °C, both initially at 20 MPa. The two parts
equilibrate; the final state (pressure, temperature, quality) follows from the
mass, volume and energy balances of the tank. Textbook example of a closed
system with a two-phase final state evaluated with `(u, v)` property calls.

| | |
|---|---|
| **Category** | Fundamentals › Tanks and vessels |
| **Fluids** | Water |
| **Size** | 23 equations, all explicit (largest block: 1) |
| **Source** | Klein & Nellis, *Thermodynamics* (Cambridge University Press, 2011), example 3.3-1 — [EES example file](https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%203/example%203.3-1.eez) |
| **Authors** | S. A. Klein, G. F. Nellis |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified against the EES stored solution (see *Verification*) |

## Problem statement

A rigid tank of 10 m³ holds 1 m³ of saturated-liquid-region water at 40 °C and
9 m³ of steam at 600 °C, both at 20 MPa (initial states given by temperature
and pressure). The tank is insulated and rigid, so the equilibration is a
closed-system process with no work and no heat. Determine the final equilibrium
pressure, temperature and quality of the water, and the saturation temperature
at the initial pressure.

## Model

Initial state: the specific volumes at `(T, P)` give the two masses
(`m_liq[1] = Vol_liq[1]/v_liq[1]`, `m_s[1] = Vol_s[1]/v_s[1]`), hence the total
mass `m[1]`. Final state (subscripts `[2]`):

- mass balance: `m[2] = m[1]`;
- volume: `v[2] = Vol/m[2]`;
- energy balance (rigid, insulated, closed): `m[2]*u[2] = m_s[1]*u_s[1] + m_liq[1]*u_liq[1]`;
- final state from `(u, v)`: `P[2]`, `T[2]`, `x[2]` with `Pressure`, `Temperature`
  and `Quality` calls on `Water`.

| Inputs | Value | Outputs (CoolSolve) | Value |
|---|---|---|---|
| `Vol` tank volume | 10 m³ | `P[2]` final pressure | 3.189 MPa |
| `P[1]` initial pressure | 20 MPa | `T[2]` final temperature | 237.26 °C |
| `T_s[1]` initial steam temperature | 600 °C | `x[2]` final quality | 0.0889 |
| `T_liq[1]` initial liquid temperature | 40 °C | `m[2]` total mass | 1495.7 kg |
| `Vol_liq[1]` initial liquid volume | 1 m³ | `T_sat` at `P[1]` | 365.75 °C |

The final state is two-phase (quality 0.089, `T[2]` = saturation temperature
at `P[2]`): part of the steam condenses to heat and saturate the liquid.

## How to run

```bash
coolsolve ./steam_liquid_equilibration.eescode
```

The file solves from a zero start (4 iterations). The energy balance determines `u[2]`.

## Results

| Quantity | EES (stored) | CoolSolve |
|---|---:|---:|
| `P[2]` final pressure | 3.18931 MPa | 3.18875 MPa |
| `T[2]` final temperature | 237.27 °C | 237.26 °C |
| `x[2]` final quality | 0.088868 | 0.088855 |
| `m[2]` total mass | 1495.69 kg | 1495.69 kg |
| `T_sat` at 20 MPa | 365.75 °C | 365.75 °C |

The arrays `P[i]`, `T[i]` (i = 1 initial, 2 final) locate the two states; the
initial states are superheated steam and subcooled liquid at 20 MPa, the final
state two-phase.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a T-v or P-v sketch of the
     initial and final states, figures/steam_liquid_equilibration_*.png -->

## Verification

Compared with the EES stored solution of the original file
(`reference` values of the extraction; temperatures are stored in K, so
`compare_solution.py … --ees-units` is the temperature comparison):

| Variable | EES (--ees-units) | CoolSolve | rel. diff |
|---|---:|---:|---:|
| `P[2]` | 3.18931e+06 | 3.18875e+06 | 1.76e-04 |
| `x[2]` | 0.088868 | 0.0888548 | 1.49e-04 |
| `m[1]` / `m[2]` | 1495.69 | 1495.69 | 1.13e-10 |
| `m_liq[1]` | 1000.77 | 1000.77 | 3.23e-10 |
| `m_s[1]` | 494.919 | 494.919 | 2.93e-10 |
| `T[2]` | 237.271 | 237.261 | 3.95e-05 |
| `T_sat` | 365.747 | 365.749 | 5.59e-06 |
| `u[2]` | 1.16122e+06 | 1.16122e+06 | 2.46e-10 |

All 23 common variables agree (largest relative difference 1.76e-04, on
`P[2]`, well within the 0.5 % property tolerance of ees_import.md §11).
Notes on the comparison:

- `--ees-units` rescales the kPa reporting variable `P_2_kPa` (×1000, EES kPa
  → CoolSolve Pa) so the tool prints 9.99e-01 for it; its content is correct
  (CoolSolve 3188.75 kPa), and `P[2]` agrees at 1.76e-04.
- The water internal energies agree within 1.7e-09, so no reference-state
  offset had to be considered (EES and CoolProp use the same reference for
  `Water`); the offsets would cancel in the energy balance anyway.
- The energy balance was checked by hand: `m[2]*u[2] − m_s[1]*u_s[1] −
  m_liq[1]*u_liq[1] = 0` within 2e-10 relative.
- The stored solution carries 5 records (`T[1]`, `x`, `u`, `P`, `T`) that do not
  belong to the current equations (leftovers of earlier code in the file); they
  are reported as "only in EES reference" by the tool and are not part of the
  comparison.

## Source and attribution

Example 3.3-1 *Hot Steam Equilibrating with Cold Liquid Water* of S. A. Klein
and G. F. Nellis, *Thermodynamics*, Cambridge University Press, 2011.
Distributed as an EES example (MIT licence, EES-Community/ees-examples mirror;
the original distribution file is the `.eez` of the fchartsoftware URL above,
whose equations are stored in UTF-16).

Source file: `Case_Study/example_3.3-1.ees` of the `ees-examples` collection
(inventory candidate `EEX-194`); not stored in the library.

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py` on the `.EES` file extracted
  from `example_3.3-1.eez`): unit system `$UnitSystem SI MASS RAD PA K J`
  converted by hand to CoolSolve SI-°C-Pa-J. The steam and liquid temperatures
  are written directly in °C (`T_s[1] = 600`, `T_liq[1] = 40`) instead of
  `ConvertTemp(C,K,…)`, because CoolSolve property calls take °C; `T_sat_C` and
  `T_2_C` become `T_sat` and `T[2]` instead of `ConvertTemp(K,C,…)` (CoolSolve
  `T_sat(Water,P=)` and `Temperature(Water,u=,v=)` already return °C). No other
  equation changed: `P[1]` keeps `20000 [kPa]*Convert(kPa,Pa)`, `P_2_kPa` keeps
  `Convert(Pa,kPa)`, and the balances, masses and specific volumes are
  unit-independent. The `$UnitSystem` and `$TabStops` directives were removed.
  The file solves from a zero start in 4 iterations, so no `.initials` file is
  kept. The 5 stale records (`T[1]`, `x`, `u`, `P`, `T`) of the stored solution
  were dropped. Comments kept in
  English; standard header added.
- **Niche**: the nearest library models are `CSL-0172` (rigid two-compartment
  tank, compressed-liquid states, entropy change) and the air-tank models
  (ideal gas); this example adds the closed-tank equilibration of steam and
  liquid water with a two-phase final state from `(u, v)` property calls, and
  is not a duplicate of either.
- **Level**: 23 equations (< 50 → 0), largest block 1 (≤ 5 → 0), array
  notation present (→ 1), no multi-zone (0), no off-design/dynamics (0), no
  curated guesses (0) → score 1 → **level 1**.

## Limitations and CoolSolve gaps

- Physical: the final state is computed from one lumped equilibrium state; no
  stratification, no tank heat loss, as in the original.
- No CoolSolve gap: `(u, v)`, `(T, P)` and `T_sat(P=)` calls on `Water` are
  supported; `missing_features` is empty.

## Related models

None linked (`related` empty); see *Niche* in the conversion log for the
nearest models.
