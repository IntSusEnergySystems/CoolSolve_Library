# Crossed and uncrossed strings view factors in a cavity

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0428`

Example 10.3-1 of Nellis & Klein, *Heat Transfer* (Cambridge University Press,
2009): a plate of width `H_3` (surface 2) faces the opening of a V-shaped cavity
of depth `H_1`, at a distance `H_4` from it. Surface 1 is the two walls of the
cavity, surface 3 the surroundings; the plate and the cavity are long in the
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
| **CoolSolve** | 0.6.0 — verified (see verification field) |

## Problem statement
A plate faces a V-shaped cavity, with one edge above the middle of the opening;
compute the view factors between the cavity, the plate and the surroundings by the crossed and uncrossed strings
method (Hottel's crossed-strings rule) applied to the per-unit-length geometry.

## Model
Inputs: `H_1 = 1.0 m` (cavity depth), `H_2 = 1.0 m` (cavity width),
`H_3 = 0.75 m` (plate width), `H_4 = 0.5 m` (plate-to-opening distance),
`W = 1 m` (per unit length). Areas `A[1]`, `A[2]` [m²] and the four string
lengths `L_ac`, `L_bd`, `L_ad`, `L_bc` [m] follow from the geometry (a, b: edges
of the opening; c, d: edges of the plate, c above the middle of the opening); then

- crossed minus uncrossed strings: `A[2]*F[2,1] = W*((L_ac+L_bd)-(L_ad+L_bc))/2`
  (corrected, see *Conversion log*: the original file has `L_bc` in the place of
  `L_bd`);
- reciprocity: `A[1]*F[1,2] = A[2]*F[2,1]`;
- sum rule on surface 1: `F[1,1] = 1 - W*H_2/A[1]` and
  `F[1,3] = 1 - F[1,1] - F[1,2]`.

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
| `F[2,1]` | 0.524849 | – |
| `F[1,2]` | 0.176040 | – |
| `F[1,1]` | 0.552786 | – |
| `F[1,3]` | 0.271174 | – |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![View factors](figures/crossed_strings_view_factor_<type>.png)  + one-line caption -->

## Verification
**Analytical.** `F[2,1]` was computed without strings (2026-12-27):

| Method | `F[2,1]` |
|---|---:|
| this model | 0.5248495 |
| view factor of a plate element towards the opening, integrated over the plate (200 000 steps) | 0.5248495 |
| ray tracing, cosine law, 2 million rays | 0.5255 |

Limit: with the plate in the plane of the opening (`H_4` → 0) the rule gives
0.667, the share of the plate that covers the opening (0.5 m of 0.75 m).

**Original file.** Before the correction, all 15 variables agreed with the solution
stored in the `.eez` file (largest relative difference 2.2e-10), which has the
wrong string too (`F[2,1]` = 0.0987). The 12 variables that the correction does
not touch still agree; `F[2,1]`, `F[1,2]` and `F[1,3]` differ on purpose.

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
- **2026-12-27 — correction of `F[2,1]`**. The original file has
  `((L_ac+L_bc)-(L_ad+L_bc))/2`: the uncrossed string `L_bc` stands where the
  crossed string `L_bd` belongs, and `L_bd` is computed but never used. Now
  `((L_ac+L_bd)-(L_ad+L_bc))/2`. `F[2,1]` goes from 0.0987 to 0.5248, `F[1,2]`
  from 0.0331 to 0.1760, `F[1,3]` from 0.4141 to 0.2712; the 12 other variables
  do not change. The texts said *square cavity*: `A[1]` is the area of the two
  walls of a V. `.sol` renewed with CoolSolve 0.6.0.
- **2026-12-27 — dashboard** `dashboards/main.html`: the plate, the cavity and the crossed and uncrossed strings to scale, where the radiation of the cavity and of the plate goes, and `F[2,1]` against the distance. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps
None.

## Related models
The radiation-flux function library `CSL-0107` covers grey-surface exchange
fluxes, not view-factor geometry; no library model shares this system
(`related` stays empty).
