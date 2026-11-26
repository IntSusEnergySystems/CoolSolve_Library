# Gas turbine diffuser with isentropic efficiency

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0451`

Air decelerates in the diffuser at the inlet of a gas turbine engine (300 mph to
60 m/s). Unlike the energy-balance aircraft diffuser (`CSL-0180`), the exit
pressure is not given: it follows from an isentropic efficiency applied to the
pressure recovery of a reversible diffuser (`eta_d = 0.6`). The model computes
the exit state, the entropy generation, the exit-to-inlet area ratio and the
pressure-recovery coefficient.

| | |
|---|---|
| **Category** | Fundamentals › Steady-flow processes |
| **Fluids** | Air (ideal gas) |
| **Size** | 18 equations (largest block: 1) |
| **Source** | Klein & Nellis, *Thermodynamics*, Cambridge University Press 2011, Example 6.6-6 (F-Chart Software example file) |
| **Authors** | S.A. Klein, G.F. Nellis |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — blocked by CS-GAP-NAME-PRIME; runnable variant verified (see verification field) |

## Problem statement

Example 6.6-6 of Klein & Nellis (2011): air enters the diffuser of a gas
turbine engine at 300 mph, −5 °C and 85 kPa, and leaves at 60 m/s. The
diffuser has an isentropic efficiency of 0.6, defined on the pressure
recovery: `P[2] = P[1] + eta_d*(P_s[2] − P[1])`, where `P_s[2]` is the exit
pressure of a reversible diffuser having the same energy balance. As in the
original, the exit velocity is 60 m/s unless the model is run from a
Parametric table (`$ifnot ParametricTable='Table 1'`), and the inactive
`$if ParametricTable='Table 2'` branch of the original is kept.

## Model

Ideal-gas air (`Air`), steady flow, no heat or work:

- inlet state: `h[1]`, `s[1]`, `v[1]` from `Enthalpy`/`Entropy`/`Volume` at
  `T[1] = −5 °C`, `P[1] = 85 kPa`;
- reversible diffuser: `s_s[2] = s[1]`, same energy balance, `P_s[2]` from
  `(s, h)`; actual exit pressure from the efficiency;
- actual diffuser: same energy balance gives `h[2]`, then `s[2]`, `v[2]`;
- entropy generation S\`_dot_gen = s[2] − s[1], area ratio
  `AR = v[2]*Vel[1]/(v[1]*Vel[2])`, pressure-recovery coefficient
  `K_P = (P[2]−P[1])/(Vel[1]^2/(2*v[1]))`.

Inputs: `Vel[1] = 300 mph`, `T[1] = −5 °C`, `P[1] = 85 kPa`, `Vel[2] = 60 m/s`,
`eta_d = 0.6`. Outputs: `P_s[2]`, `P[2]`, `s[2]`, `v[2]`, S\`_dot_gen, `AR`, `K_P`.

## How to run

The native file `gas_turbine_diffuser.eescode` is valid EES but **blocked** in
CoolSolve: the backtick in the variable name S\`_dot_gen is refused
(CS-GAP-NAME-PRIME). The runnable variant renames it `S_dot_gen` (only
change, logged below):

```bash
coolsolve ./gas_turbine_diffuser_coolsolve.eescode
```

No guesses needed (fully explicit, largest block 1).

## Results

Default run of the variant (`Vel[2] = 60 m/s`):

| Variable | Value |
|---|---:|
| `Vel[1]` | 134.112 m/s (300 mph) |
| `P_s[2]` | 93 212 Pa (reversible) |
| `P[2]` | 89 927 Pa |
| `s[2] − s[1]` = `S_dot_gen` | 10.298 J/kg-K |
| `v[2]` | 0.878818 m³/kg |
| `AR` | 2.1692 |
| `K_P` | 0.49613 |

Velocity decreases (134 → 60 m/s), pressure rises (85 → 89.9 kPa), entropy
generation is positive: consistent with an adiabatic diffuser.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![T-s diagram of the diffuser](figures/gas_turbine_diffuser_ts.png)  + one-line caption -->

## Verification

Reference: the EES stored solution of the source file (`ees_variables.csv`,
22 variables). The stored solution is the last run of the file, a
**Parametric-Table-1 run with `Vel[2] = 125 m/s`** (the extraction tool marks
the `Vel[2]` record as a suspect stored value: the equation default is 60).
The variant is shipped with the original default `Vel[2] = 60 m/s`, so state 2
differs from the stored run:

```
$ compare_solution.py gas_turbine_diffuser_coolsolve.sol ees_variables.csv --ees-units
Converted EES reference values: T[1] (K->C), T[2] (K->C), T (K->C)

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| AR | 1.06772 | 2.1692 | 5.08e-01 | **DIFF** |
| h[1] | 268464 | 394547 | 3.20e-01 | **DIFF** |
| h[2] | 269645 | 401740 | 3.29e-01 | **DIFF** |
| h_s[2] | 269645 | 401740 | 3.29e-01 | **DIFF** |
| K_P | 0.0791943 | 0.496131 | 8.40e-01 | **DIFF** |
| P[2] | 85786.5 | 89927 | 4.60e-02 | **DIFF** |
| P_s[2] | 86310.8 | 93211.7 | 7.40e-02 | **DIFF** |
| s[1] | 5639.62 | 3825.12 | 3.22e-01 | **DIFF** |
| s[2] | 5641.37 | 3835.42 | 3.20e-01 | **DIFF** |
| s_s[2] | 5639.62 | 3825.12 | 3.22e-01 | **DIFF** |
| v[2] | 0.901185 | 0.878818 | 2.48e-02 | **DIFF** |
| Vel[2] | 125 | 60 | 5.20e-01 | **DIFF** (suspect stored value) |

17 common variables, 12 differ (rtol=0.001); only in EES: 5; only in CoolSolve: 1
Only in EES reference: h, P, s, T, T[2]
```

`h` and `s` carry the constant Air reference offsets between EES and CoolProp
(h: +126 083 J/kg; s: −1814.5 J/kg-K, identical on states 1 and 2); `P`, `T`,
`s`, `h` (no index) belong to the inactive Table-2 branch, `T[2]` is not
computed by the equations. The remaining differences all follow from the
different `Vel[2]` input. To verify the physics at the stored operating point,
the variant was re-solved with `Vel[2] = 125 m/s`: it then reproduces the
stored solution exactly within the tool tolerance (all variables agree,
rtol = 0.001; the largest relative differences over the pressures, the
velocities and the area ratio are `P_s[2]` 7.5e-08, `P[2]` 4.5e-08, `AR`
2.3e-08, `K_P` 2.7e-08, `v[2]` 4.9e-06), and `S_dot_gen = s[2] − s[1] =
1.749066 J/kg-K` matches `s[2] − s[1]` of the stored run to 7 digits. The
verification therefore concerns the variant.

## Source and attribution

S.A. Klein and G.F. Nellis, *Thermodynamics*, Cambridge University Press,
2011, Example 6.6-6; EES file distributed by F-Chart Software
(https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/, file
`example 6.6-6.eez`, EES X11.912). Source of this import:
`/tmp/opencode/ees-examples-raw/Case_Study/example_6.6-6.eez` (collection of
the CoolSolve Library inventory `ees_examples`, row EEX-259).

## Conversion log

- **2026-11-26 — import**: `ees_extract.py` on the inner `.EES` of the `.eez`
  (zip); unit system `SI MASS RAD PA K J` converted by hand to the fixed
  CoolSolve system: `T[1] = ConvertTemp(C,K,−5 [C])` becomes `T[1] = −5 [C]`,
  passed as °C to `Enthalpy`, `Entropy` and `Volume` (the original ran in K);
  `85 [kPa]*Convert(kPa,Pa)` and `300 [mph]*Convert(mph,m/s)` kept. The
  pressure-recovery equation wrote `p[2]`, `p[1]`: rewritten `P[2]`, `P[1]`
  (EES names are case-insensitive, CoolSolve not — `p[1]` would be a second,
  unbound array). `eta_d = 0.6` comment kept without the `[-]` annotation.
  Comments kept as in the original, SI units added. `Convert` with unquoted
  unit names and the `$ifnot ParametricTable='Table 1'` default are accepted
  by CoolSolve (only a harmless warning on the inactive `$ShowWindow`).
- **2026-11-26 — variant `gas_turbine_diffuser_coolsolve.eescode`**: only
  change forced by CS-GAP-NAME-PRIME: S\`_dot_gen renamed `S_dot_gen`
  (a rename is valid EES; no CoolSolve-only syntax). Everything else is
  byte-identical to the native file.
- **Level**: 18 equations (0), largest block 1 (0), no
  functions/arrays/DUPLICATE (0), single component (0), no calibration (0),
  no curated guesses (0) → score 0 → level 1.

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME` (registered in CoolSolve `docs/model_library_support.md`):
  CoolSolve refuses the backtick in the variable name S\`_dot_gen
  (*"Line 43: Invalid variable name 'S\`_dot_gen': the character '\`' is not
  allowed in a name"*), valid EES; the native file cannot run. Blocked until
  the gap closes; the runnable variant ships beside it.
- Physics: constant `eta_d` on the pressure recovery, as in the original; no
  `T[2]` output (the original defines the exit state through `h`, `s`, `v`).

## Related models

- `CSL-0180` (`aircraft_engine_diffuser`): energy-balance aircraft diffuser —
  exit pressure imposed, mass flow and exit temperature computed; this model
  closes on the exit pressure through an isentropic efficiency and adds the
  area ratio and pressure-recovery coefficient. Kept out of `model.json`
  `related` (import decision, see inventory note).
