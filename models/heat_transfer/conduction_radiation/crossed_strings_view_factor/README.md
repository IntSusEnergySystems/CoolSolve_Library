# Crossed and uncrossed strings view factors in a cavity

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0428`

Example 10.3-1 of Nellis & Klein, *Heat Transfer* (Cambridge University Press,
2009): a plate of width `H_3` (surface 2) sits inside a square cavity of depth
`H_1` at a distance `H_4` from the opening. Surface 1 is the two side walls and
the opening plane taken together; the plate and the cavity are long in the
third direction, so all quantities are per unit length `W`. The crossed and
uncrossed strings method gives the view factor `F[2,1]`; `F[1,1]`, `F[1,2]` and
`F[1,3]` follow from reciprocity and the enclosure sum rule.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none |
| **Size** | 15 equations (largest block: 1) |
| **Source** | F-Chart EES example set, `Case_Study/example_10.3-1_crossed_and_uncrossed_strings_method.ees` (EES-Community/ees-examples, MIT) |
| **Authors** | G.F. Nellis, S.A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified (see verification field) |

## Problem statement
As in the original: a partial-width plate inside a square cavity; compute the
view factors of the two-surface enclosure by the crossed and uncrossed strings
method (Hottel's crossed-strings rule) applied to the per-unit-length geometry.

## Model
Inputs: `H_1 = 1.0 m` (cavity depth), `H_2 = 1.0 m` (cavity width),
`H_3 = 0.75 m` (plate width), `H_4 = 0.5 m` (plate-to-opening distance),
`W = 1 m` (per unit length). Areas `A[1]`, `A[2]` [m²] and the four string
lengths `L_ac`, `L_bd`, `L_ad`, `L_bc` [m] follow from the geometry; then

- crossed/uncrossed strings: `A[2]*F[2,1] = W*((L_ac+L_bc)-(L_ad+L_bc))/2`
  — as in the original file, the string `L_bc` is named twice, so `L_bc`
  cancels and the right-hand side is `W*(L_ac-L_ad)/2` (the textbook form
  would use `L_bd` in place of the second `L_bc`; the stored EES solution
  confirms the file's own form, `F[2,1] = 0.098727`);
- reciprocity: `A[1]*F[1,2] = A[2]*F[2,1]`;
- sum rule on surface 1: `F[1,1] = 1 - W*H_2/A[1]` and
  `F[1,3] = 1 - F[1,1] - F[1,2]`.

`L_bd` is computed but not used by the view-factor equation, as in the original.

## How to run
```
coolsolve ./crossed_strings_view_factor.eescode
```
No guesses needed (`.initials` not required: the system is fully explicit apart
from the four view factors, each a single-equation block).

## Results

| Variable | Value | Unit |
|---|---:|---|
| `A[1]` | 2.23607 | m² |
| `A[2]` | 0.75 | m² |
| `L_ac` | 0.707107 | m |
| `L_bd` | 1.34629 | m |
| `L_ad` | 0.559017 | m |
| `F[2,1]` | 0.0987265 | – |
| `F[1,2]` | 0.0331139 | – |
| `F[1,1]` | 0.552786 | – |
| `F[1,3]` | 0.414100 | – |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![View factors](figures/crossed_strings_view_factor_<type>.png)  + one-line caption -->

## Verification
Compared with the solution stored in the original `.eez` binary
(`ees_variables.csv`, extracted with `tools/ees_extract.py`), with
`compare_solution.py --ees-units`:

```
15 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0
```

Maximum relative difference 2.2e-10 (on `A[1]`; the stored EES values carry 10
significant digits, which explains the residual gap). The stored solution is
consistent with the equations (checked by hand on the explicit ones), so it is
not stale.

## Source and attribution
Original model: Example 10.3-1 of G.F. Nellis and S.A. Klein, *Heat Transfer*,
Cambridge University Press, 2009; EES file distributed by F-Chart Software in
the EES-Community/ees-examples collection (commit 5c703d0, MIT licence).
Source file (plain-text equations):
`/tmp/opencode/ees-examples/Case_Study/example_10.3-1_crossed_and_uncrossed_strings_method.ees`;
binary original with the stored solution is the `.eez` companion of that file.
Statement paraphrased (© Cambridge University Press).

## Conversion log
- **2026-11-26 — import**: binary `.eez` extracted from `ees-examples-raw.zip`,
  then `tools/ees_extract.py` (EES 11.912, 15 variables with stored solution, no
  tables, no missing functions). Original unit system `$UnitSystem SI MASS RAD
  PA K J`: no conversion was needed — the model contains no trigonometric call
  and no temperature or energy, and every length is already in metres; the
  `$UnitSystem` and `$Tabstops` directives were deleted. Comments kept from the
  original (units added); equations unchanged, including the `F[2,1]` formula
  that names `L_bc` twice.
- **Level**: equations 15 (<50 → 0), largest block 1 (≤5 → 0), no functions or
  discretisation (0), no multi-zone (0), no calibration/off-design (0), default
  numerics (0); score 0 → level 1.

## Limitations and CoolSolve gaps
None: the model runs in CoolSolve as extracted.

## Related models
The radiation-flux function library `CSL-0107` covers grey-surface exchange
fluxes, not view-factor geometry; no library model shares this system
(`related` stays empty).
