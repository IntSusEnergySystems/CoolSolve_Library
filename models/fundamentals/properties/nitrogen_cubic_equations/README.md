# Nitrogen compressibility from the Dieterici and van der Waals equations of state

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0418`

<!-- Badges (copy exactly, see docs/taxonomy.md):
  🟢 **Level 1 · Introductory** | 🔵 **Level 2 · Intermediate** | 🟠 **Level 3 · Advanced** | 🔴 **Level 4 · Research**
  ⚙️ **Steady-state** | ⏱️ **Dynamic** | 🎯 **Optimisation** | 🧩 **Function library**
  ✅ **Verified** | ⚠️ **Runs (modified)** | ⛔ **Blocked** | ❌ **Failing** | 📄 **Documented only**
-->

The specific volume and the compressibility factor of nitrogen are computed at
the reduced state `P_r = 0.9999`, `T_r = 1` (just below the critical point)
from two cubic equations of state — van der Waals and Dieterici — and compared
with the built-in nitrogen properties. The Dieterici EOS is the only simple EOS
whose critical compressibility factor, `Z_crit = 2*exp(-2) = 0.2707`, is close
to that of real fluids. Textbook example 10.1-2 of Klein & Nellis,
*Thermodynamics* (Cambridge University Press, 2011).

| | |
|---|---|
| **Category** | Fundamentals › Properties |
| **Fluids** | Nitrogen |
| **Size** | 20 equations (largest block: 1) |
| **Source** | [EES example `Case_Study/example_10.1-2.ees`](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_10.1-2.ees) (F-Chart Software; `.eez` companion with the stored solution) |
| **Authors** | S. A. Klein, G. F. Nellis (University of Wisconsin-Madison) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see [Verification](#verification)) |

## Problem statement

Compute the specific volume and the compressibility factor of nitrogen at
`P_r = 0.9999`, `T_r = 1` (a) from the van der Waals equation of state,
(b) from the Dieterici equation of state, and (c) from the built-in nitrogen
properties; compare the compressibility factors with the critical value that
each EOS predicts.

## Model

Both EOS take their coefficients from the critical properties:

- van der Waals: `P = R*T/(v - b) - a/v^2` with `a = 27*R^2*T_crit^2/(64*P_crit)`
  and `b = R*T_crit/(8*P_crit)`;
- Dieterici: `P = R*T*exp(-a_D/(R*T*v_D))/(v_D - b_D)` with
  `a_D = 4*R^2*T_crit^2/(P_crit*exp(2))` and `b_D = R*T_crit/(P_crit*exp(2))`;
  its critical compressibility factor is `Z_crit = 2*exp(-2) = 0.2707`.

`R = R#/MolarMass(Nitrogen)` = 296.802 J/kg-K. The temperature of the state is
`T_r` times the *absolute* critical temperature; it is stored in °C, and every
product `R*T`, `T_crit^2` and every exponential of the EOS uses the absolute
temperature `(T + 273.15)` / `(T_crit + 273.15)` (CoolSolve returns `T_crit`
in °C; the original file ran in K).

| Variable | Meaning | Unit |
|---|---|---|
| `P_r`, `T_r` | reduced pressure (0.9999) and temperature (1) of the state | – |
| `v`, `Z` | specific volume, compressibility factor — van der Waals | m³/kg, – |
| `v_D`, `Z_D` | specific volume, compressibility factor — Dieterici | m³/kg, – |
| `v_EES`, `Z_EES` | specific volume, compressibility factor — built-in properties | m³/kg, – |

## How to run

```bash
coolsolve ./nitrogen_cubic_equations.eescode
```

No `.initials` needed: the file converges from the default guesses in 68
iterations. The original `$ifnot ParametricTable` block is kept: it sets
`P_r = 0.9999` when the file is solved directly (and only shows plot 3 in EES
when the file is run from a parametric table).

## Results

CoolSolve solution (solve of 2026-11-25):

| Variable | Value | | Variable | Value |
|---|---:|---|---|---:|
| `P_crit` | 3 395 800 Pa | | `Z_crit` (2·e⁻²) | 0.270671 |
| `T_crit` | −146.958 °C (126.192 K) | | `v` (vdW) | 0.00431210 m³/kg |
| `P` | 3 395 460 Pa | | `Z` (vdW) | 0.390921 |
| `T` | −146.958 °C (126.192 K) | | `v_D` (Dieterici) | 0.00315279 m³/kg |
| `v_EES` | 0.00353234 m³/kg | | `Z_D` (Dieterici) | 0.285822 |
| `Z_EES` | 0.320230 | | | |

At this near-critical state the Dieterici EOS (`Z_D` = 0.286) is the closest to
the built-in properties (`Z_EES` = 0.320), as in the original example; both
cubic EOS overestimate `v_EES`. `T` = `T_r` × `T_crit` sits 0.9 mK below the
critical temperature, so the built-in `v_EES` is a near-critical property
evaluation (vapour root: `P` < `P_sat(T)`).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![P-h diagram of the cycle](figures/<name>_ph.png)  + one-line caption -->

## Verification

`compare_solution.py nitrogen_cubic_equations.sol <extract>/reference/ees_variables.csv --ees-units`
(converts the K values of `T` and `T_crit` of the EES reference to °C):

```
| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| P | 1.35832e+08 | 3.39546e+06 | 9.75e-01 | **DIFF** |
| P_r | 40 | 0.9999 | 9.75e-01 | **DIFF** (suspect stored value) |
| v | 0.00155916 | 0.0043121 | 6.38e-01 | **DIFF** |
| v_D | 0.00149779 | 0.00315279 | 5.25e-01 | **DIFF** |
| v_EES | 0.00114269 | 0.00353234 | 6.77e-01 | **DIFF** |
| Z | 5.65455 | 0.390921 | 9.31e-01 | **DIFF** |
| Z_D | 5.43198 | 0.285822 | 9.47e-01 | **DIFF** |
| Z_EES | 4.14417 | 0.32023 | 9.23e-01 | **DIFF** |

19 common variables, 8 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 2
```

**Every difference is explained by a stale reference, not by the model.** The
solution stored in the `.eez` is the *last run of a parametric sweep*, at
`P_r = 40`, while the file itself (and CoolSolve) solves at `P_r = 0.9999`;
`ees_extract.py` flags `P_r` as a suspect stored value. Evidence:

- the 11 variables that do not depend on `P_r` (`MW`, `R`, `P_crit`, `T_crit`,
  `T`, `T_r`, `Z_crit`, `a`, `b`, `a_D`, `b_D`) all agree, the largest
  deviation being 1.5·10⁻⁵ (relative) on `R` (CoolSolve `R#` = 8314.462618
  J/kmol-K vs 8314 in EES 2011);
- the 8 differing variables are exactly the 8 that depend on `P_r`
  (`P_r`, `P`, `v`, `v_D`, `v_EES`, `Z`, `Z_D`, `Z_EES`);
- the stored values are self-consistent with both EOS at `P_r = 40`: recomputing
  `P` from the stored `v` and `v_D` gives 135 831 986 Pa (van der Waals) and
  135 831 984 Pa (Dieterici) against 135 832 000 Pa stored (rounding of the
  10-digit stored volumes).

The model results at `P_r = 0.9999` were verified analytically: the van der
Waals cubic solved with `numpy.roots` gives the real root `v` = 0.0043121 m³/kg
and the Dieterici equation solved with a bracketing root finder gives
`v_D` = 0.0031527933730600 m³/kg — both reproduce the CoolSolve values to
1·10⁻¹¹ relative. `P_crit` = 3 395 800 Pa and `T_crit` = 126.192 K match the
EES values; `Z_crit` = 2·e⁻² is exact.

## Source and attribution

EES example *Example 10.1-2 — Dieterici Equation of State* of the F-Chart
Software example set for Klein & Nellis, *Thermodynamics* (Cambridge University
Press, 2011), chapter 10; distributed under MIT by the
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
repository (commit 5c703d0), folder `Case_Study/`; the binary `.eez` companion
([fchartsoftware.com](https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%2010/example%2010.1-2.eez))
holds the EES stored solution used as verification reference.
The original file spells the title "Dioeterici" (sic).

## Conversion log

- **2026-11-25 — import**: extracted with `tools/ees_extract.py` from the binary
  `.EES` file contained in the `.eez` companion (EES X11.913, 19 variables, no
  tables, licence and display tags removed). Unit system of the original:
  `SI MASS RAD PA K J` → converted by hand to CoolSolve's SI-°C-Pa-J: every
  absolute temperature in the equations written as `(T + 273.15)` /
  `(T_crit + 273.15)` (the `R*T` products, the `T_crit^2` terms and the
  exponentials of both EOS); the stored state temperature becomes
  `T = T_r*(T_crit + 273.15) - 273.15`; the property call
  `Volume(F$,T=T,P=P)` keeps °C; `R = R#/MolarMass(F$)` is J/kg-K in both unit
  systems (unchanged); no trigonometric function in the file, so the RAD
  setting needed no conversion. `P_crit` returns Pa in both systems
  (unchanged). Unit annotations updated (no `[-]`); comments kept as in the
  original (translated where needed). The `$ifnot ParametricTable` block is
  kept unchanged (accepted by CoolSolve, sets `P_r = 0.9999`); the stale
  stored solution is not used as guess (the file converges without
  `.initials`). No equation of the original was otherwise modified.
- **Level**: score 0 (equations 20 < 50: 0; largest block 1 ≤ 5: 0; no
  function/array structure: 0; no multi-zone: 0; no semi-empirical physics: 0;
  default guesses suffice: 0) → level 1. The source inventory guessed level 2.
- **2027-01-02 — dashboard** `dashboards/main.html`: compressibility factor Z vs. reduced pressure P_r for the van der Waals and Dieterici EOS with solved points and built-in nitrogen reference, critical-point Z_c comparison bars, state comparison table, and P_r/T_r sliders with presets. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

None. Physical note: the state sits 0.9 mK below the critical temperature
(`T_r` = 1, `T_crit` rounded to 126.192 K), so `v_EES` is a near-critical
property evaluation on the vapour side; the cubic EOS roots at this state are
numerically stiff (three roots of the Dieterici equation lie close together),
but the default guesses converge.

## Related models

None recorded (`related` = []).

## Niche

The library has no other cubic-EOS comparison: this model adds the van der
Waals vs Dieterici comparison at a near-critical reduced state, with the
built-in properties as the third opinion. The nearest library models treat
different physics (the cp-polynomial entropy change of nitrogen `CSL-0399`, the
pseudo-critical point routines `CSL-0317`); none is linked (`related` = []).
