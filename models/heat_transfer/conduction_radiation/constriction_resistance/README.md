# Constriction resistance of a strip of applied heat flux

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0445`

Steady two-dimensional conduction in a rectangular solid with a uniform heat
flux applied over a narrow strip of one face. The temperature rise at a point
of the solid is computed as the truncated separation-of-variables series over
400 eigenvalues, and compared with the average rise of the one-dimensional
estimate in which the same flux is spread over the whole face — the
constriction (spreading) effect of textbook Example 2.2-2 of Nellis & Klein.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid conduction, algebraic model) |
| **Size** | 812 equations (largest block: 1) |
| **Source** | EES example of F-Chart Software (Nellis & Klein, *Heat Transfer*, Cambridge University Press, 2009, Example 2.2-2) — [raw .eez](https://fchartsoftware.com/ees/examples/examples_heat_transfer_2009/chapter%202/example%202.2-2%20constriction%20resistance.eez) |
| **Authors** | G. F. Nellis, S. A. Klein (University of Wisconsin-Madison) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see verification field) |

## Problem statement
A rectangular solid of length `a` and width `b` (per unit depth) is insulated
on all faces except one, where a uniform heat flux `q_dot_flux` is applied
over a strip of width `c` centred at mid-width. The model gives the
temperature rise `T` at the point `(x, y)` (fractions `x_bar` of `b` and
`y_bar` of `a`) and `DeltaT_nc`, the average temperature rise obtained when
the same total flux is applied uniformly over the whole face ("without
constriction"). Default evaluation point (from the `$ifnot ParametricTable`
defaults of the original): `x_bar = 0.75`, `y_bar = 1`.

## Model
Separation of variables with insulated boundaries gives the eigenvalues
`lambda[i] = i*pi/b` and the series (as in the original; the term is written
here with `Exp`, see the conversion log):

    T[i] = (2*q_dot_flux*Sin(lambda[i]*c)/(k*lambda[i]^2*b))*Cos(lambda[i]*x)
           *Sinh(lambda[i]*y)/Cosh(lambda[i]*a)          (original form)
    T    = q_dot_flux*c*y/(k*b) + Sum(T[1..N]),  N = 400
    DeltaT_nc = a*q_dot_flux*c/(b*k)

Inputs: `q_dot_flux` = 10 000 W/m², `k` = 50 W/m-K, `c` = 1.5 cm, `a` = 10 cm,
`b` = 5 cm, `x_bar`, `y_bar`, `N`. Outputs: `T` [K], `DeltaT_nc` [K].

## How to run

    coolsolve ./constriction_resistance.eescode

Solves from the default guesses (0 iterations, no `.initials` needed).

## Results

| Quantity | Value |
|---|---|
| `T` at (x_bar = 0.75, y_bar = 1) | 4.9132 K |
| `DeltaT_nc` (no constriction) | 6 K |

The local rise at the evaluated point is about 18 % below the one-dimensional
average — the constriction effect quantified by the series. (`DeltaT_nc` by
hand: 0.1·10000·0.015/(0.05·50) = 6 K.)

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![Series convergence or T vs x_bar](figures/constriction_resistance_T.png)  + one-line caption -->

## Verification
Compared with the EES solution stored in the `.eez` companion of the source
file (extracted with `tools/ees_extract.py`, EES X11.909). `compare_solution.py
constriction_resistance.sol reference/ees_variables.csv` prints:

    812 common variables, 0 differ (rtol=0.001); only in EES: 79; only in CoolSolve: 1

`T` = 4.913222850115 against 4.91322285 in EES; `DeltaT_nc` = 6 exactly. The
79 variables only in EES are the series coefficients `C[i]`, no longer
variables of the model (conversion log); the one variable only in CoolSolve is
the built-in constant `pi`. `T` and `T[i]` are temperature *rises* stored with
the unit K by EES; `compare_solution.py --ees-units` therefore shifts them by
−273.15 (its K→°C rule keys on names starting with T) and prints "812 common
variables, 401 differ (rtol=0.001)" — false differences; the unconverted
comparison above is the authoritative one (the model is pure algebra, no
property call). The tool prints no per-variable table (nothing differs); the
largest relative difference over the variables of magnitude above 1e-6 is
2.4e-07 (`T[24]`, a near-truncation term of ~1e-6 K).

## Source and attribution
Nellis, G. F., and S. A. Klein, *Heat Transfer*, Cambridge University Press,
2009, Example 2.2-2 (§2.2, constriction resistance). EES example distributed
by F-Chart Software with the book examples (MIT, via the
EES-Community/ees-examples collection). Source file referenced in `model.json`
(`Case_Study/example_2.2-2_constriction_resistance.ees` and its `.eez`
companion); the file carries no personal data.

## Conversion log
- **2026-11-26 — import**: `tools/ees_extract.py` on the `.EES` file extracted
  from the `.eez` zip companion (EES X11.909, 894 variable records). Unit
  system `SI MASS RAD PA C J` → CoolSolve SI-°C-Pa-J: the arguments of `Sin`
  and `Cos` are multiplied by `180/pi`; the input values (10 000 W/m², 50
  W/m-K, cm dimensions through `Convert(cm, m)`), the `$ifnot
  ParametricTable` defaults, `N = 400` and `Sum(T[1..N])` are unchanged;
  comments kept in English.
- **2026-11-26 — series term rewritten (numerical, same term)**: the original
  evaluates each term through a coefficient `C[i]` (`k*C[i]*lambda[i]*
  Cosh(lambda[i]*a)*b/2 = q_dot_flux*Sin(lambda[i]*c)/lambda[i]`, then
  `T[i] = C[i]*Cos(lambda[i]*x)*Sinh(lambda[i]*y)`). For `i` above ≈112,
  `Cosh(lambda[i]*a)` exceeds the double range (λ·a > 709.8) and the equation
  cannot be solved (residual inf; EES, working in 80-bit Extended, stores
  those `C[i]` as exactly 0 — the tail contributes nothing at double
  precision). The term is therefore written as the algebraically identical
  expression with the hyperbolic quotient replaced by exponentials,
  `Sinh(λy)/Cosh(λa) = Exp(λ(y-a))*(1-Exp(-2*λy))/(1+Exp(-2*λa))`, and the
  `C[i]` equation is dropped (`C[i]` is no longer a variable; the 79
  reference-only `C[i]` of the comparison come from this). Only the large
  positive exponentials cancel: every remaining `Exp` argument is ≤ 0, so no
  overflow occurs. Impact on the results: none (`T` agrees with EES to
  2.3e-11; EES's own tail coefficients are 0).
- **Level**: equations 812 → 2; largest block 1 → 0; `DUPLICATE`/arrays
  present → 1; discretised/multi-zone no → 0; semi-empirical no → 0; curated
  guesses no → 0. Score 3 → **level 2**.

## Limitations and CoolSolve gaps
- The rewritten term is bounded by the double-precision evaluation: terms
  below about 1e-308 evaluate as 0 (as EES's stored solution, which truncates
  the tail to 0 exactly). The truncated series (N = 400) is the original's own
  model.
- No CoolSolve gap blocks this model (`missing_features` empty).

## Related models
None (`related` empty). Nearest library models: `CSL-0106`
`conduction_resistances_and_shapes` (shape-factor collection — this model is
the flux-strip series, not a shape factor) and `CSL-0391`
`conduction_2d_heating_strip_series` (heating strip with convective boundary
and 31-term series). An entry in `CSL-0106`'s related list is left to its own
card; no back-link added.
