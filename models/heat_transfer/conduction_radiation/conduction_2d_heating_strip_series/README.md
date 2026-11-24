# Two-dimensional conduction with a heating strip (eigenvalue series)

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0391`

Analytical (separation-of-variables) solution of the **steady two-dimensional
conduction equation in a rectangular plate heated by a strip**, written as a
series over `Nterm` = 31 eigenvalues. The face `y = 0` is cooled by
convection, the edge `x = 0` is adiabatic (symmetry plane), the edge `x = W`
is convective and the face `y = H` carries a uniform heat flux over the strip
`0 ≤ x ≤ c` (insulated beyond). The model gives the temperature at any point
`(x, y)` and the series coefficients `C[i]`, from which the whole field can be
reconstructed. The original EES file wrapped this computation in an
alternate-units contour-plot demo; the plot wrapper is not part of the model
(the field figure is regenerated from the CoolSolve solution).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (pure conduction; no property call) |
| **Size** | 200 equations after analysis (largest block: 1) |
| **Source** | [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Plots/contourplot.ees), file `Plots/contourplot.ees` (commit `5c703d0`), inventory row `EEX-426` of `sources/ees_examples/inventory.csv` |
| **Authors** | S. A. Klein / F-Chart Software |
| **License** | MIT — © F-Chart Software / S. A. Klein, MIT via EES-Community/ees-examples |
| **CoolSolve** | 0.5.0 — native file **blocked** by `CS-GAP-NAME-PRIME`; the runnable variant `conduction_2d_heating_strip_series_coolsolve.eescode` is **verified** (see *Verification*) |

## Problem statement

Steady conduction in a rectangle `0 ≤ x ≤ W`, `0 ≤ y ≤ H` of conductivity
`k`, with a uniform heat flux `q''_dot` applied on the face `y = H` over the
strip `0 ≤ x ≤ c` (the *"width of first heating zone"* of the original) and
insulation on `c < x ≤ W`; the face `y = 0` and the edge `x = W` lose heat by
convection to a fluid at `T_infinity` with coefficient `h_bar`; the edge
`x = 0` is adiabatic (the plane through the middle of the heated strip of a
symmetric configuration). Compute the temperature field.

The original file states that the plot *"calculates temperature as a function
of X and Y position using an analytical solution with 31 eigenvalues"*. The
original did not name a textbook; the notation (`q``_dot`, `h_bar`,
`T_infinity`, the eigenvalue bounds) is that of the Nellis & Klein *Heat
Transfer* example collection, of which neighbouring examples of the same
repository are cited companions (e.g. example 10.3-3 of the book, library
model `CSL-0357` *earth_effective_temperature*).

## Model

The solution is expanded on the eigenfunctions `cos(lambda[i]*x)` of the
x-direction problem (adiabatic at `x = 0`, convective at `x = W`), whose
eigenvalues `lambdaW[i] = lambda[i]*W` solve the eigencondition
`tan(lambdaW) = h_bar*W/(k*lambdaW)` — one root per branch
`(i-1)*pi ≤ lambdaW[i] < (i-1/2)*pi`, 31 branches in the original:

| Quantity | Relation | Unit |
|---|---|---|
| eigencondition (per branch `i`) | `tan(lambdaW[i]) = h_bar*W/(k*lambdaW[i])` | – |
| eigenvalue | `lambda[i] = lambdaW[i]/W` | 1/m |
| flux projection | `Integral2[i] = sin(lambda[i]*c)/lambda[i]` | – |
| norm | `Integral1[i] = (cos(lambda[i]*W)*sin(lambda[i]*W) + lambda[i]*W)/(2*lambda[i])` | – |
| series coefficient | `C[i]*(lambda[i]*sinh(lambda[i]*H) + h_bar*cosh(lambda[i]*H)/k)*Integral1[i] = q''_dot*Integral2[i]/k` | °C |
| excess temperature | `theta[i] = cos(lambda[i]*x)*C[i]*(cosh(lambda[i]*y) + h_bar*sinh(lambda[i]*y)/(k*lambda[i]))` | °C |
| temperature | `T = T_infinity + sum(theta[1..Nterm])` | °C |

The `y`-profile `cosh(lambda*y) + h_bar*sinh(lambda*y)/(k*lambda)` satisfies
the convective condition at `y = 0` exactly; the coefficients `C[i]` follow
from projecting the strip flux on the eigenfunctions (orthogonality on
`[0, W]`, with `Integral1[i]` the norm). The model adds an energy-balance
block (not in the original): the heat entering through the strip,
`Q_in = q''_dot*c`, is compared with the convective losses obtained by
integrating the series over the face `y = 0` (`Q_out_y0`) and the edge
`x = W` (`Q_out_xW`).

Inputs: `k` = 30 W/m-K, `W` = 0.04 m, `H` = 0.01 m, `h_bar` = 100 W/m²-K,
`T_infinity` = 20 °C, `c` = 0.01 m, `q''_dot` = 3e4 W/m², evaluation point
`x` = 0.02 m, `y` = 0.005 m, `Nterm` = 31. The original evaluated `T` from a
parametric table over the plot domain; CoolSolve ships one evaluation point
(the centre of the plate); the figure below evaluates the solved series over
the whole domain.

## How to run

```bash
coolsolve ./conduction_2d_heating_strip_series_coolsolve.eescode
```

The **native file** `conduction_2d_heating_strip_series.eescode` is the
faithful transcription of the original (valid EES); it is **blocked** by
`CS-GAP-NAME-PRIME` because CoolSolve refuses the backtick of the original
name `q``_dot` (*"Invalid variable name 'q``_dot': the character '`' is not
allowed in a name"*). The runnable variant
`conduction_2d_heating_strip_series_coolsolve.eescode` differs from it by the
rename `q``_dot` → `q_pp_dot` only (valid EES in both files; every other line
is identical).

The `.initials` file is **required**: it sets the eigenvalue branch guesses
`lambdaW[i] = (i-1)*pi + pi/4` for `i = 1…31` (the values the original passed
to the EES Variable-Information dialog together with the bounds
`(i-1)*pi…(i-1/2)*pi`). Without them every implicit eigencondition converges
to the first root and all `lambda[i]` collapse to `lambda[1]` (observed). The
system is linear in every variable but `lambdaW[i]` and converges in ~250
iterations; the system is square (200 equations, 200 unknowns, largest block
1). The warnings on `C[29]`–`C[31]` (~1e-12) are benign: the coefficients
decay like `exp(-lambda[i]*H)` and the last modes contribute nothing at the
machine precision.

## Results

Default run (`x` = 0.02 m, `y` = 0.005 m):

| Quantity | Value | Unit |
|---|---:|---|
| `lambdaW[1]` / `lambda[1]` | 0.357229 / 8.93073 | rad / 1/m |
| `lambdaW[2]` / `lambdaW[31]` | 3.18345 / 94.2492 | rad |
| `C[1]` / `C[2]` | 62.8349 / 5.93200 | °C |
| `theta` = `T - T_infinity` | 61.6733 | K |
| `T` (at `x` = 0.02 m, `y` = 0.005 m) | 81.6733 | °C |
| `Q_in` (strip, per unit depth) | 300.000 | W/m |
| `Q_out_y0` (face `y = 0`) | 245.7268 | W/m |
| `Q_out_xW` (edge `x = W`) | 54.2730 | W/m |
| `Q_out` = `Q_out_y0` + `Q_out_xW` | 299.9998 | W/m |

The plate is hottest at the symmetry corner `(0, H)` (95.69 °C) above the
strip and coldest at the far corner `(W, 0)`…`(W, H)` (73.68 °C); the field
is smooth, as expected for a distributed heat source. The energy balance
closes: `Q_out` differs from `Q_in` by **1.8e-3 W** (relative residual
6e-6), which is the truncation residual of the 31-term series — it drops to
9.9e-6 W (3.3e-8 relative) with `Nterm` = 61.

![Temperature field of the plate, evaluated from the CoolSolve series solution](figures/conduction_2d_heating_strip_series_contour.png)

Temperature field `T(x, y)` reconstructed from the CoolSolve solution
(`lambda[i]`, `C[i]`, `Nterm` = 31): hottest above the strip near the
symmetry edge, cooled through the face `y = 0` and the edge `x = W`.

## Verification

No stored solution exists for this file (plain-text EES example, no `.eez`
companion). Three independent checks were run instead (on the runnable
variant):

1. **Independent finite-difference solution** (hand-coded node-centred
   finite-volume solver in Python, second-order, sparse direct solve) of the
   same problem and boundary conditions. Maximum deviation over 12 points
   spanning the domain (corners, centre, strip edge): **4.4e-3 °C**, with the
   same level on a 201×51 and a 401×101 grid (maximum relative deviation
   4.9e-5). The FD energy balance closes to 6e-10 W
   (in 300.0000 W/m, out 245.7268 + 54.2732 W/m).
2. **Energy balance of the series itself** (above): 6e-6 relative with 31
   terms, improving to 3.3e-8 with 61 terms — the truncation behaviour
   expected of the projection solution.
3. **Series convergence and eigencondition**: raising `Nterm` from 31 to 61
   changes the evaluation-point temperature by 9.6e-8 °C
   (81.67330095 → 81.67330094 °C); the solved eigenvalues satisfy
   `tan(lambdaW[i]) = h_bar*W/(k*lambdaW[i])` to a maximum residual of
   1.3e-10.

The comparison with the finite-difference field of `CSL-0341` suggested by
the task card was not possible: that model solves a different boundary-value
problem (Dirichlet edges, no strip flux, no convection), so no geometry
match exists.

## Source and attribution

Source: [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples),
file `Plots/contourplot.ees`, commit `5c703d0` (MIT licence), inventory row
`EEX-426`. The file header credits the EES contour-plot documentation of
F-Chart Software. Authors: **S. A. Klein / F-Chart Software** (the `$ID$`
licence stamp is absent from the plain-text file; the collection is the
F-Chart example set distributed by the EES-Community repository).

> © F-Chart Software / S. A. Klein, MIT via EES-Community/ees-examples

The model is published under the CoolSolve Library MIT licence.

## Conversion log

- **2026-11-22 — import (T-IMPORT card C-519, candidate `EEX-426`).**
  Plain-text `.ees` source (no binary extraction needed): no lookup table, no
  parametric table, no called function, no stored solution. The alternate
  units of the demo (`X [cm]`, `T [K]`) are plot cosmetics; the physics is
  kept in SI.
- **Unit conversion by hand** (`$UnitSystem SI MASS RAD PA K J` → CoolSolve
  SI-°C): the **RAD** trigonometric setting is converted by writing every
  `Sin`/`Cos`/`Tan` argument as `argument*180/pi` (the hyperbolic functions
  are untouched, as in EES); temperatures: `T_infinity = ConvertTemp(C,K,20[C])`
  → `T_infinity = 20` °C (`theta` is a temperature difference, unchanged);
  lengths: `4 [cm]*Convert(cm,m)` → `W = 0.04` m, same for `H` and `c`
  (original value in each comment); the `Convert`/`ConvertTemp` calls are
  gone, as is the `$UnitSystem` directive.
- **Plot/demo parts dropped** (as directed by the task card):
  `$RequiredVersion Professional`, `$TabStops`, the `$ShowWindow Plot` line,
  and the dead helpers `x_bar = x/W`, `y_bar = y/H` (plot coordinates).
- **Bounds/guess arrays dropped**: `lowerlimit[i]`, `upperlimit[i]`,
  `guess[i]` are dead equations — in EES they fed the Variable-Information
  dialog of `lambdaW[i]` (bounds + guess per branch). CoolSolve takes the
  guesses from `.initials` (`lambdaW[i] = (i-1)*pi + pi/4`, the original
  guess formula); the bounds are not needed, each branch holds exactly one
  root near the guess. CoolSolve bounds are a separate known limitation
  (`CS-GAP-BOUNDS`); they are not needed here.
- **Added**: the energy-balance post-processing block `Q_in`, `Q_out_y0`,
  `Q_out_xW`, `Q_out` (integration of the solved series over the convective
  faces — verification only, no physics changed); default values for `x`, `y`
  (the original sweeped them from its parametric table).
- **Kept as in the original**: the scalar/array pair `theta` / `theta[i]` and
  the `Sum(theta[1..Nterm])` form work in CoolSolve as in EES; `DUPLICATE`
  loops with the variable bound `Nterm`; the `q``_dot` name in the native
  file.
- **Runnable variant**: `q``_dot` renamed `q_pp_dot` (`CS-GAP-NAME-PRIME`,
  CoolSolve refuses a backtick in a name); the variant is valid EES and is
  otherwise identical to the native file (its `.sol` is the regression
  baseline, tested as `CSL-0391:coolsolve`).
- **Level**: equations 200 → 1 point (50–300); largest block 1 → 0 points
  (≤ 5); `DUPLICATE`/arrays → 1 point; discretised → 0 (analytical series);
  semi-empirical/off-design/dynamics → 0; numerics → 1 point (the branch
  guesses of `.initials` are essential — without them the eigenvalues
  collapse to the first root). Score 3 → **level 2** (the inventory guess was
  level 3; the analytical structure and the single-block algebra place it at
  the intermediate level).

## Limitations and CoolSolve gaps

- **`CS-GAP-NAME-PRIME`** (already registered): CoolSolve refuses a backtick
  in a variable name (valid EES: the original uses `q``_dot`, and EES accepts
  any keyboard character except `( ) * / + - ^ { } ;`). This gap blocks the
  native file; the runnable variant renames the variable.
- The strip flux is uniform on `0 ≤ x ≤ c` and the expansion satisfies the
  flux condition in the projection (least-squares) sense: the local flux at
  the strip edges converges slowly (Gibbs-like), while the temperature field
  and the integrated balance converge quickly (6e-6 with 31 terms).
- The evaluation point `(x, y)` is a single input pair; the original produced
  the field from a parametric table sweep. Sweep `x`, `y` or read `lambda[i]`,
  `C[i]` from the `.sol` to rebuild the field (as done for the figure).
- One-dimensional limit: for `W >> H` the series reduces to the familiar
  1-D fin/base behaviour; no limit case is coded.

## Niche

- **`CSL-0341`** *conduction_2d_square_plate* is the other two-dimensional
  conduction model of the library: a **finite-difference** field on a square
  plate with Dirichlet and insulated edges. This model adds the
  **eigenvalue-series closure** for a rectangle with a **strip heat flux**
  and **convective boundaries** — a different mathematical system (implicit
  transcendental eigencondition, series coefficients from flux projection)
  for a different boundary-value problem. Together the two models show the
  two standard ways of solving 2-D conduction (discretisation vs separation
  of variables) on comparable examples.
- **`CSL-0106`** *conduction_resistances_and_shapes* gives conduction
  resistances and shape factors — scalar quantities; neither it nor any other
  library model gives an analytical series solution of a 2-D conduction
  problem with a distributed heat flux.
- The library has no other eigenvalue-series conduction model.

## Related models

- `CSL-0341` *conduction_2d_square_plate*: the finite-difference 2-D
  conduction counterpart of this eigenvalue-series model (different closure
  and boundary conditions for the same governing equation).
