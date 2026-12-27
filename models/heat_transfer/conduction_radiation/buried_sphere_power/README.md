# Buried-sphere power measurement (magnetic ablation)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0397`

A small heated sphere (the probe of a magnetic-ablation power measurement) is
buried in agar with its centre at depth `w` above an isothermal ice bath. The
conduction power is obtained from the isothermal sphere-to-plane conduction
shape factor: `S = 2*pi*D/(1 - D/(4*w))` with `D = 2*R_sp`, then
`R = 1/(k*S)` and `q_dot = (T_s - T_ice)/R`. This is the application example
of the shape-factor catalogue `CSL-0106` (EES example 2.1-1 of Nellis & Klein,
*Heat Transfer*, 2009, which calls the EES built-in `SF_1`).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid conduction) |
| **Size** | 9 equations (largest block: 1) |
| **Source** | EES example file of F-Chart Software (ees-examples, Case_Study), Nellis & Klein ex. 2.1-1 |
| **Authors** | G. F. Nellis, S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified (see verification field) |

## Problem statement

Example 2.1-1 of Nellis & Klein, *Heat Transfer* (Cambridge University Press,
2009): the power deposited by a magnetic-ablation probe is measured by
observing the melting of agar around it. The probe is a sphere of radius
`R_sp = 1.0 mm` held at `T_s = 95 °C`, buried with its centre at depth
`w = 5 cm` in agar (`k = 0.35 W/m-K`) whose far boundary is an ice bath at
`T_ice = 0 °C`. The conduction shape factor of a sphere in a semi-infinite
medium with an isothermal surface gives the thermal resistance and the
measured heat rate.

## Model

- Isothermal sphere of diameter `D = 2*R_sp` with its centre at depth `w`
  below an isothermal plane, conduction in a semi-infinite medium:
  `S = 2*pi*D/(1 - D/(4*w))` (relation of `CSL-0106`,
  `S_isothermal_sphere_to_plane`; the original calls the EES built-in `SF_1`
  with identical arguments and it returns the same value).
- `R = 1/(k*S)`, `q_dot = (T_s - T_ice)/R`; only the temperature
  *difference* enters, so the °C inputs of the library give the same heat
  rate as the K values of the original.

| Input | Value | Unit |
|---|---|---|
| `R_sp` | 0.001 | m |
| `w` | 0.05 | m |
| `k` | 0.35 | W/m-K |
| `T_ice` | 0 | °C |
| `T_s` | 95 | °C |

| Output | Value | Unit |
|---|---|---|
| `S` | 0.012693 | m |
| `R` | 225.09 | K/W |
| `q_dot` | 0.42205 | W |

## How to run

```
coolsolve ./buried_sphere_power.eescode
```

Fully explicit equations; no guesses needed (no `.initials`).

## Results

| Variable | EES (stored) | CoolSolve |
|---|---:|---:|
| `S` [m] | 0.01269330365 | 0.01269330 |
| `R` [K/W] | 225.0905624 | 225.090562 |
| `q_dot` [W] | 0.4220523464 | 0.42205235 |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![Buried-sphere shape factor](figures/buried_sphere_power_sweep.png)  + one-line caption -->

## Verification

Compared with the solution stored in the binary `.eez` of the original file
(`ees-examples-raw/Case_Study/example_2.1-1_magnetic_ablative_power_measurement.eez`,
extracted with `tools/ees_extract.py`), `compare_solution.py --ees-units`
(the tool converts the stored K temperatures of `T_ice`/`T_s` to °C):

> 8 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 2

(the two extra CoolSolve variables are `D` and the constant `pi`, both introduced
by the inline shape-factor equation; the comparison table is empty because no
variable differs). The stored records are fresh (no −9999, no stale-value
warning). Hand check of the shape-factor equation against the stored value:
`S = 2*pi*0.002/(1 - 0.002/0.2) = 0.012693304` (relative difference 7e-11,
limited by the 10-significant-digit storage of EES); `q_dot = 95/225.0905624 =
0.42205235` matches the stored value to 2e-11.

## Source and attribution

EES example file *Example 2.1-1: Magnetic Ablative Power Measurement* of the
*Heat Transfer* textbook example set, © G. F. Nellis and S. A. Klein /
F-Chart Software, distributed under MIT by
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
(commit `5c703d0`, plain-text mirror
`Case_Study/example_2.1-1_magnetic_ablative_power_measurement.ees`); the
binary `.eez` (stored solution) is
`ees-examples-raw/Case_Study/example_2.1-1_magnetic_ablative_power_measurement.eez`
of the same repository (saved by EES X11.909). Textbook: Nellis & Klein,
*Heat Transfer*, Cambridge University Press, 2009, Example 2.1-1.

## Conversion log

- **2026-11-25 — import**: extracted from the `.eez` (zip) with
  `tools/ees_extract.py` (EES X11.909, unit system `SI MASS RAD PA K J`,
  no tables). Unit conversion by hand (ees_import.md §6): the original sets
  `T_ice = ConvertTemp(C,K,0)` = 273.15 K and `T_s = 95 °C` = 368.15 K;
  stored as 0 °C and 95 °C (only their difference enters `q_dot`, so the heat
  rate is unchanged). `Convert`/`ConvertTemp` calls removed: `R_sp = 0.001 m`
  (1.0 mm in the original), `w = 0.05 m` (5 cm in the original). No `[-]`
  annotation in the file. The uncertainty-propagation comment of the original
  (*"Press F6 to do the Uncertainty calculation"*) is dropped: EES GUI
  feature, no equation depends on it.
- **2026-11-25 — `SF_1` replaced by its analytical relation**: CoolSolve has
  no built-in shape-factor function `SF_1`; per the task card (no new gap
  registration) the call `S=SF_1(2*R_sp,w)` is replaced by the equivalent
  isothermal sphere-to-plane relation of library model `CSL-0106`,
  `S = 2*pi*D/(1 - D/(4*w))` with `D = 2*R_sp` (valid EES, `pi` allowed in a
  main program; `pi` is also a variable of the CoolSolve output). The value
  agrees with the EES-stored `S` to 7e-11, so all results are unchanged.
  This is the only change to the original equations.
- **Level**: equations 9 (< 50 → 0), largest block 1 (≤ 5 → 0), no
  functions/arrays (0), no discretisation (0), no calibration/off-design (0),
  no curated guesses (0): score 0 → level 1.
- **2026-12-27 — dashboard** `dashboards/main.html`: isotherms and flow lines around the buried sphere, the temperature below it and the heat rate against the depth. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- Physical: semi-infinite isothermal surface assumption; the EES original
  also proposes an uncertainty propagation (F6), not reproduced here (EES GUI
  feature).
- No CoolSolve gap blocks this model; `SF_1` was replaced by its analytical
  relation (see conversion log) and no gap was registered for it.

## Related models

- `CSL-0106` *conduction_resistances_and_shapes*: the shape-factor catalogue;
  the relation `S = 2*pi*D/(1 - D/(4*w))` used here comes from its
  `S_isothermal_sphere_to_plane` function (kept inline in this model).
