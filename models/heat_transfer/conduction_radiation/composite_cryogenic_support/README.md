# Composite cryogenic support link

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0454`

Steady conduction through the composite support link of a cryogenic fluid
storage vessel: a schedule-5 stainless steel pipe section in series with a
fiberglass tube, between a warm end at 300 K and a cold end at 80 K. The
temperature-dependent thermal conductivity of each material is handled through
its *integrated* conductivity (an EES `FUNCTION` per material), and the model
returns the conduction heat rate and the interface temperature.

| | |
|---|---|
| **Category** | Heat transfer › Conduction and radiation |
| **Fluids** | none (solid conduction only) |
| **Size** | 19 equations (largest block: 7) |
| **Source** | F-Chart example file, Example 2-4 of Barron & Nellis, *Cryogenic Heat Transfer*, 2nd ed., CRC Press 2016 ([raw .eez](https://fchartsoftware.com/ees/examples/examples_cryogenic_heat_transfer_2016/chapter%202/example%202-4.eez)) |
| **Authors** | R. F. Barron, G. F. Nellis |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see verification field) |

## Problem statement

As in the original (Example 2-4): composite support links have been used in
some support systems for cryogenic fluid storage vessels (Price and Lee 1967;
Lee, Payne, and Averill 1991). The composite system of Figure 2-11(a) involves
(1) a schedule 5 stainless steel pipe (D1 = 33.4 mm outside diameter, th1 =
1.65 mm wall thickness, L1 = 914 mm) and (2) a fiberglass tube (D2 = 38.1 mm
outside diameter, th2 = 3.18 mm wall thickness, L2 = 152.4 mm). The thermal
conductivity of the stainless steel is given by the empirical expressions in
the functions. Determine the conduction heat transfer rate through the system
if the warm end is maintained at TH = 300 K and the cold end at TC = 80 K.

## Niche

The nearest library model, CSL-0106 (conduction resistances and shapes), uses
constant or tabulated properties and geometric shape factors; this model adds
a *series composite link with temperature-dependent conductivities integrated
analytically* (stainless: k·dT fitted as `T·ln(T/T₀)−(T−T₀)`; fiberglass:
linear in T), a pattern useful for cryogenic supports where k varies by a
factor of several between 80 K and 300 K.

## Model

Stainless steel (section 1, warm side — arrangement *a* of the original) and
fiberglass (section 2, cold side) are modelled as series thermal resistances:

- integrated conductivities (FUNCTIONs, as in the original):
  `K_1(T) = k_0·(T·ln(T/T_0) − (T − T_0))` with k₀ = 5.08 W/m-K, T₀ = 15.65 K;
  `K_2(T) = a·(1 + b·T/2)·T` with a = 0.2726 W/m-K, b = 6.354e-3 1/K;
- mean conductivity of each section: `k_m = (K(T_hot) − K(T_cold))/(T_hot − T_cold)`;
- annular cross-section areas and shape factors `S = A/L` (units: m);
- resistances `R_1 = 1/(S_1·k_m_1)`, `R_2 = 1/(S_2·k_m_2)`;
- heat rate `Q_dot = (T_H − T_C)/(R_1 + R_2)`;
- interface temperature `T_int_c = T_H − R_1·Q_dot`, closed with
  `T_int = T_int_c` (the implicit loop of the model).

Inputs: geometry (`D_1`, `th_1`, `L_1`, `D_2`, `th_2`, `L_2`), end temperatures
`T_H` = 300 K and `T_C` = 80 K (default run, `$ifnot ParametricTable` branch).
Outputs: `Q_dot` [W], `T_int` [K], `k_m_1`, `k_m_2` [W/m-K], `R_1`, `R_2` [K/W].

**Temperatures are absolute kelvin, by design.** The conductivity integrals
need absolute temperature (including `Ln(T/T_0)`), so `T_H`, `T_C` and `T_int`
are kept in kelvin exactly as in the original EES file (its unit system was
`SI MASS RAD PA K J`); they are *not* shifted to °C and no 273.15 appears in
the model. All other units are SI (m, W, W/m-K, K/W). Note `compare_solution.py
--ees-units` shifts every variable whose name starts with `T` by +273.15
(K → °C) and therefore reports the T-named variables as differing; quote the
comparison without `--ees-units`.

## How to run

```bash
coolsolve ./composite_cryogenic_support.eescode
```

`.initials` carries the guess values that EES stored in the original file for
the implicit block (`T_int` = 150 — the commented guess of the source — plus
`T_int_c`, `k_m_1`, `R_1`, `k_m_2`, `R_2`, `Q_dot`). With CoolSolve's default
guesses the 7-variable block stalls (`LineSearchFailed`, residual ≈ 4.2e3):
`T_int` is a function argument, so its type is not inferred (guess 1.0 K, cf.
`CS-BUG-GUESS-INFER`), and the poorly scaled resistances keep the line search
from making progress; with the EES guesses the solve takes 5 iterations. The
`Ln(T/T_0)` of `K_1` requires `T` > 0: keep the `T_int` guess positive and away
from `T_C` (a `T_int` guess equal to `T_C` makes `k_m_2` divide by zero).

## Results

| Quantity | Symbol | Default run (T_C = 80 K) | EES stored run (T_C = 150 K) |
|---|---|---:|---:|
| Heat transfer rate | `Q_dot` [W] | 0.120269 | 0.0837224 |
| Interface temperature | `T_int` [K] | 254.234 | 268.425 |
| Mean conductivity, stainless | `k_m_1` [W/m-K] | 14.5940 | 14.7256 |
| Mean conductivity, fiberglass | `k_m_2` [W/m-K] | 0.301546 | 0.308838 |
| Resistance, stainless | `R_1` [K/W] | 380.535 | 377.134 |
| Resistance, fiberglass | `R_2` [K/W] | 1448.70 | 1414.50 |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/  + one-line caption -->

## Verification

The stored solution of the original `.eez` file is the **last run of a
parametric study at T_C = 150 K** (the `T_C` record is flagged stale by
`ees_extract.py`: stored 150 vs the equation's default 80; all other records
are consistent with T_C = 150). Two checks were made:

1. **Same conditions as the stored solution** (temporary copy with
   `T_C = 150`, work folder only). `compare_solution.py tc150.sol
   reference/ees_variables.csv` prints: **19 common variables, 0
   differ (rtol=0.001)**; only in EES: 4 (function locals `a`, `b`, `k_0`,
   `T_0`); only in CoolSolve: 1. Maximum relative difference over the 19
   common variables: **3.5e-10** (on `R_2`); on the heat rate
   `Q_dot`: **5.4e-11**. With `--ees-units` exactly 4 variables differ —
   `T_C`, `T_H`, `T_int`, `T_int_c` — i.e. only the variables the tool shifts
   K → °C while this model deliberately keeps kelvin; all non-T variables
   agree.

2. **Default run (T_C = 80 K)** against an exact hand solution of the same
   equations (fixed-point iteration on `T_int`, double precision):
   `Q_dot` = 0.1202685476 W vs CoolSolve 0.1202685475927 W (**2.7e-10** on the
   heat rate), `T_int` = 254.2335544 K vs 254.2335543618 K; maximum relative
   difference 1.2e-08 over `Q_dot`, `T_int`, `k_m_1`, `k_m_2`, `R_1`, `R_2`.

For the record, the default-run comparison against the stale stored CSV is
the one reported by `compare_solution.py composite_cryogenic_support.sol
reference/ees_variables.csv`: 19 common variables, 8 differ (rtol=0.001) —
all eight explained by the T_C = 150 vs 80 difference of the two runs
(`Q_dot` 3.04e-01, `T_C` 4.67e-01 flagged *suspect stored value*, …).

## Source and attribution

Example 2-4 of R. F. Barron and G. F. Nellis, *Cryogenic Heat Transfer*,
2nd ed., CRC Press, 2016 (Chapter 2 examples of F-Chart Software; the binary
example was saved by EES X11.927, licence tag `S.A. Klein, F-Chart Software`).
Source: `~/Nextcloud/thermo_models` mirrors the same F-Chart example set; the
file used here is the plain-text mirror of the EES-Community/ees-examples
collection, `Case_Study/example_2-4.ees`, whose companion binary
`ees-examples-raw/Case_Study/example_2-4.eez` provided the stored solution.
Published under MIT.

## Conversion log

- **2026-11-26 — import**: `unzip` of the companion `.eez` (zip) and
  `ees_extract.py` on the inner `.EES` (EES X11.927, unit system
  `SI MASS RAD PA K J`, 23 variables, no tables). $UnitSystem and $TabStops
  directives removed; the licence/display tags are stripped by the tool.
  **No unit conversion of the temperatures**: `T_H`, `T_C`, `T_int` stay in
  absolute kelvin as in the original (the conductivity integrals, including
  `Ln(T/T_0)`, need absolute K; the card keeps them in K — documented in the
  file header). No trigonometric call, so the RAD setting is irrelevant.
  `Convert(mm,m)`, `pi`, `Ln`, both FUNCTION blocks and the
  `$ifnot ParametricTable` default (`T_C` = 80 K) kept as in the source;
  arrangement *a* only, the arrangement-b equations stay commented as in the
  original. The commented guess `{T_int=150 [K]}` is applied through
  `.initials` together with the other EES guess values of the implicit block
  (default guesses stall the block, see *How to run*). Comments kept in
  English, units added to the trailing comments, no `[-]` written.
- **2026-11-26 — verification**: stored solution of the `.eez` reproduced at
  its own conditions (T_C = 150 K): 19 common variables, 0 differ
  (rtol=0.001), max 3.5e-10 (`R_2`), heat rate 5.4e-11; `--ees-units` shifts
  only the T-named variables (kelvin kept by design). Default run
  (T_C = 80 K) vs exact hand solution: 2.7e-10 on the heat rate, 1.2e-08 max.
- **Level**: equations 19 (< 50 → 0), largest block 7 (6–30 → 1), functions
  present (→ 1), no discretisation (0), no calibration (0), curated guesses
  needed (→ 1); score 3 → **level 2**.
- **2026-12-27 — dashboard** `dashboards/main.html`: the two-material link with its temperature profile, the conductivities and the heat leak against the cold-end temperature for both orders. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- Physical: the empirical conductivity fits are valid for the materials and
  range of the original example; `K_1` needs `T` > 0 (logarithm) and `T_int`
  must stay between the end temperatures for positive mean conductivities.
- No CoolSolve gap blocks the native file (`missing_features` is empty): the
  only numerical care is the `.initials` guess block documented above.
  Observation (not registered, no EES-validity evidence gathered): the Newton
  line search stalls without progress on the 7-variable block when the
  resistances start at the default guess 1.0 while their solution is ~1e3.
