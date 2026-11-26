# Speed of sound of carbon dioxide from the Redlich-Kwong-Soave EOS

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0430`

<!-- Badges (copy exactly, see docs/taxonomy.md):
  🟢 **Level 1 · Introductory** | 🔵 **Level 2 · Intermediate** | 🟠 **Level 3 · Advanced** | 🔴 **Level 4 · Research**
  ⚙️ **Steady-state** | ⏱️ **Dynamic** | 🎯 **Optimisation** | 🧩 **Function library**
  ✅ **Verified** | ⚠️ **Runs (modified)** | ⛔ **Blocked** | ❌ **Failing** | 📄 **Documented only**
-->

The speed of sound of carbon dioxide at 350 K, 100 kPa is computed from the
Redlich-Kwong-Soave (RKS) equation of state and its derivatives, with the Soave
temperature function `alpha` and with `c_P`/`c_v` from the built-in properties,
and compared with the built-in `SoundSpeed` function. Textbook example 10.3-2
of Klein & Nellis, *Thermodynamics* (Cambridge University Press, 2011).

| | |
|---|---|
| **Category** | Fundamentals › Properties |
| **Fluids** | CarbonDioxide |
| **Size** | 18 equations (largest block: 1) |
| **Source** | [EES example `Case_Study/example_10.3-2.ees`](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_10.3-2.ees) (F-Chart Software; `.eez` companion with the stored solution) |
| **Authors** | S. A. Klein, G. F. Nellis (University of Wisconsin-Madison) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — blocked by `CS-BUG-UNARY-POW` (native file); the runnable variant `carbon_dioxide_sound_speed_coolsolve.eescode` is verified (see [Verification](#verification)) |

## Problem statement

Compute the speed of sound of carbon dioxide at 350 K, 100 kPa (a) from the
RKS equation of state, as `ss = sqrt(-v^2*(dP/dv)_T/c_v)` with
`(dP/dv)_T` from the EOS and `c_v` from the built-in properties, and (b) from
the built-in `SoundSpeed` function; compare the two.

## Model

RKS EOS with the Soave alpha function:

- `a = 0.42747*alpha*R^2*T_crit^2/P_crit`, `b = 0.08664*R*T_crit/P_crit`;
- `alpha^0.5 = 1 + m*(1 - sqrt(T_r))` with `m = 0.480 + 1.574*omega - 0.176*omega^2`
  (`omega` = acentric factor; the compound assignment `alpha^0.5 = …` is kept
  as in the original: CoolSolve solves it for `alpha`, no second equation);
- `P = R*T/(v - b) - a/(v*(v + b))`;
- `ss = sqrt(-v^2*c_P*(dP/dv)_T/c_v)` with `(dP/dv)_T = -R*T/(v-b)^2 + a/(v^2*(v+b)) + a/(v*(v+b)^2)`.

`R = R#/MolarMass(F$)` = 188.923 J/kg-K. Temperatures are stored in °C and every
absolute temperature in the equations is written `(T + 273.15)` / `(T_crit + 273.15)`
(CoolSolve returns `T_crit` in °C; the original file ran in K). The
`$ifnot ParametricTable` block is kept unchanged: it sets the default state
`T = 76.85 °C` (350 K in the original) and `P_kPa = 100 kPa` when the file is
solved directly, and only shows the plot window in EES.

| Variable | Meaning | Unit |
|---|---|---|
| `T`, `P_kPa`, `P` | state (350 K, 100 kPa) | °C, kPa, Pa |
| `a`, `b`, `alpha`, `m` | RKS parameters | J·m³/kg², m³/kg, –, – |
| `v` | specific volume (EOS root) | m³/kg |
| `c_P`, `c_v` | heat capacities, built-in properties | J/kg-K |
| `ss` | speed of sound from the RKS EOS | m/s |
| `ss_EES` | speed of sound, built-in `SoundSpeed` | m/s |

## How to run

```bash
coolsolve ./carbon_dioxide_sound_speed_coolsolve.eescode   # runnable variant
coolsolve ./carbon_dioxide_sound_speed.eescode             # native: ss = NaN, CS-BUG-UNARY-POW
```

No `.initials` needed: both files converge from the default guesses in 11
iterations. **Native file**: it solves (`Solver: SUCCESS`, 17 of 18 equations
verified) but the `ss` equation evaluates to NaN — see
[Limitations](#limitations-and-coolsolve-gaps). The variant changes one line
(logged below) and runs cleanly.

## Results

Variant solution at 350 K, 100 kPa (solve of 2026-11-26):

| Variable | Value | | Variable | Value |
|---|---:|---|---|---:|
| `T_crit` | 30.978 °C (304.128 K) | | `v` | 0.659347 m³/kg |
| `P_crit` | 7 377 298 Pa | | `c_P` | 899.032 J/kg-K |
| `omega` | 0.22394 | | `c_v` | 707.431 J/kg-K |
| `alpha` | 0.883721 | | `ss` (RKS) | 289.0561 m/s |
| `a` | 169.047 J·m³/kg² | | `ss_EES` (built-in) | 289.0408 m/s |
| `b` | 6.7478e-04 m³/kg | | | |

The RKS speed of sound agrees with the built-in `SoundSpeed` to 5.3e-05
relative at this state — the comparison the exercise makes.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![P-h diagram of the cycle](figures/<name>_ph.png)  + one-line caption -->

## Verification

**The solution stored in the `.eez` companion is stale**: it is the last run of
a parametric sweep at `T = 450 K`, `P_kPa = 10000` (10 MPa) — `ees_extract.py`
flags `T` and `P_kPa` as suspect stored values. The shipped file solves the
exercise default 350 K / 100 kPa. Evidence and checks:

1. **Copy at the stored point** (`T = 176.85 °C`, `P_kPa = 10000`), variant code,
   against the EES reference
   (`compare_solution.py verify_stored_point.sol reference/ees_variables.csv --ees-units`):
   17 common variables, 3 differ (rtol=0.001): `omega` (4.3e-03) and `m`
   (1.8e-03) differ by the acentric factor of the property backend (CoolProp
   0.22394 vs EES 0.224916), and `P_kPa` (a kPa-denominated helper; the tool
   compares it against the converted Pa value — `P` itself agrees). All other
   14 variables, including `T`, `P`, `v`, `ss` and `ss_EES`, agree.
2. **Analytical recompute** of the shipped state: the RKS formula evaluated in
   Python with the CoolSolve solution values gives `ss` = 289.05610954 m/s —
   equal to the variant `.sol` value to 3e-13 relative; the negative-under-sqrt
   parsing question is settled by the EES semantics of `-x^2` (see below).
3. **Native file**: expected to fail on `ss` only; 17 of 18 equations verify
   (max relative error 2.0e-12 on `alpha^0.5`).

Shipped state vs the stale reference
(`compare_solution.py carbon_dioxide_sound_speed_coolsolve.sol reference/ees_variables.csv --ees-units`):
17 common variables, 13 differ (rtol=0.001) — exactly the state-dependent
variables plus the backend `omega`/`m`; the four state-independent `b`, `P_crit`,
`R`, `T_crit` agree (largest deviation 2.0e-05 relative on `b`, from
`R#` = 8314.46 vs 8314 in EES 2011).

## Source and attribution

EES example *Example 10.3-2 — Speed of sound of carbon dioxide* of the F-Chart
Software example set for Klein & Nellis, *Thermodynamics* (Cambridge University
Press, 2011), chapter 10; distributed under MIT by the
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
repository, folder `Case_Study/`; the binary `.eez` companion
([fchartsoftware.com](https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%2010/example%2010.3-2.eez))
holds the EES stored solution used as verification reference.

## Conversion log

- **2026-11-26 — import**: extracted with `tools/ees_extract.py` from the binary
  `.EES` file contained in the `.eez` companion (EES X11.913, 18 variables, no
  tables, licence and display tags removed). Unit system of the original:
  `SI MASS DEG PA K J` → converted by hand to CoolSolve's SI-°C-Pa-J: the state
  temperature becomes `T = 76.85` (350 K in the original, kept inside the
  `$ifnot ParametricTable` block); `T_crit` returns °C, so the reduced
  temperature is `(T + 273.15)/(T_crit + 273.15)` and every `R*T`, `T_crit` in
  `b` and `T_crit^2` in `a` uses `+273.15`; `R = R#/MolarMass(F$)` is J/kg-K in
  both unit systems (unchanged, no factor 1000); `P = P_kPa*Convert(kPa, Pa)`
  kept (pressures were already Pa). The compound assignment
  `alpha^0.5 = 1+m*(1-Sqrt(T_r))` is kept as written (CoolSolve solves it for
  `alpha`). Unit annotations updated (no `[-]`); comments paraphrase the
  original. The `$TabStops` display directive and the stray bytes after the
  last equation of the text copy are dropped. No equation was otherwise
  modified.
- **2026-11-26 — runnable variant** (`carbon_dioxide_sound_speed_coolsolve.eescode`):
  one change, forced by `CS-BUG-UNARY-POW` (CoolSolve reads `-v^2` as `(-v)^2`,
  which made the `ss` equation NaN): the first factor of the speed-of-sound
  formula is written `-(v^2)`, which is also valid EES and evaluates
  identically in EES (at the stored point it reproduces the stored `ss` to 10
  digits). No CoolSolve-only syntax. Everything else identical to the native
  file.
- **Level**: score 0 (equations 18 < 50: 0; largest block 1 ≤ 5: 0; no
  function/array structure: 0; no multi-zone: 0; no semi-empirical physics: 0;
  default guesses suffice: 0) → level 1. The source inventory guessed level 2.

## Limitations and CoolSolve gaps

- `CS-BUG-UNARY-POW` (registered in CoolSolve `docs/model_library_support.md`):
  `-v^2` is evaluated as `(-v)^2`, so the native `ss` equation takes the square
  root of a negative number and yields NaN (silent: the solver reports
  SUCCESS). EES applies the power first: at the stored point the `-(v^2)`
  reading reproduces the file's own stored `ss` = 323.2596201 m/s to 10 digits,
  while the `(-v)^2` reading gives sqrt of a negative number. The native file
  keeps the original line; the variant writes `-(v^2)`.
- The acentric factor of CO2 differs between backends (CoolProp 0.22394 vs EES
  0.224916), which moves `m` by 1.8e-03 relative and `alpha`, `a`, `v`, `ss` by
  less than that.

## Related models

None recorded (`related` = []). Not linked: the pseudo-critical-point routines
`CSL-0317` and the nitrogen cubic-EOS compressibility `CSL-0418` treat
different physics.
