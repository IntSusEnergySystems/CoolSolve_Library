# Soldering tubes: torch power to reach the melt temperature

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0457`

Two pipes are soldered together and the torch must bring the pipe wall at the joint to
the melt temperature. The exposed pipe wall (annular cross-section, length L) loses heat
to the air by convection and is treated as a straight fin of uniform cross-section: the
torch must supply, to each of the two halves of the joint, `q_dot = 2*(T_m - T_infinity)/R_fin`
with the fin resistance built from the efficiency `eta_fin = Tanh(mL)/mL`. The original
file keeps a second part, selected with a string-keyed `$if` on `D$`: with an insulating
sleeve of length `L_ins` and a fixed available torch power of 500 W, the insulated length
is solved from the resistance chain (the branch is kept in the file and skipped).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid pipe, air treated through a constant heat-transfer coefficient) |
| **Size** | 16 equations (largest block: 1) |
| **Source** | [EES example](https://fchartsoftware.com/ees/examples/examples_heat_transfer_2009/chapter%201/example%201.6-1%20soldering%20tubes.eez) of *Heat Transfer*, Example 1.6-1 (plain-text mirror: EES-Community/ees-examples, `Case_Study/example_1.6-1_soldering_tubes.ees`) |
| **Authors** | G.F. Nellis, S.A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see verification field) |

## Problem statement

Example 1.6-1 of *Heat Transfer* (G.F. Nellis and S.A. Klein, Cambridge University Press,
2009): a copper pipe (inner diameter 4.0 inch, thickness 0.375 inch, conductivity
150 W/m-K, exposed length 2.5 ft) is being soldered; the wall at the joint is held at the
melt temperature T_m = 230 °C while the exposed pipe convects to air at T_infinity = 20 °C
with h_bar = 20 W/m^2-K. How much heat must the torch supply? Part (b): the outer portion
of the pipe is insulated and the available propane torch provides 500 W — how long can the
insulated portion be?

## Model

Each half of the joint is an extended surface of uniform cross-section (area
`A_c = pi/4*((D_in+2*th)^2-D_in^2)`, perimeter `per = pi*(D_in+2*th)`), with fin parameter
`mL = Sqrt(h_bar*per/(k*A_c))*L`, efficiency `eta_fin = Tanh(mL)/mL` and resistance
`R_fin = 1/(eta_fin*h_bar*per*L)`, as in the original. The Biot number of the wall
(`Bi = th*h_bar/k`) and the tip area ratio `AR_tip` are computed for information. The two
halves of the joint are in parallel, hence the factor 2 in `q_dot`. Part b (branch
`Part_b` of the `$if`): the bare length `L - L_ins` remains the fin and the sleeve adds
`R_cond_ins = L_ins/(k*A_c)` in series; with `q_dot = 500` [W] imposed, `L_ins` becomes
the unknown (and `L_ins_ft = L_ins*convert(m,ft)` reports it in ft).

Inputs: `D_in`, `th`, `k`, `h_bar`, `T_infinity`, `L`; `D$` selects the branch
(`'Part_a'` by default).
Outputs: `q_dot`; the intermediate results `Bi`, `A_c`, `per`, `AR_tip`, `mL`, `eta_fin`,
`R_fin` are also solved.

## How to run

```
coolsolve ./soldering_tubes.eescode
```

No guesses are needed. With `D$='Part_a'` every compiled equation has one unknown and the
file solves in one pass. To compute part b, change `D$` to `'Part_b'` in the file
(`CoolSolve` compiles only the selected branch). No variants and no `coolsolve.conf`.

## Results

| Quantity | Value | Unit |
|---|---:|---|
| Bi | 0.00127 | dimensionless |
| A_c | 0.003325 | m^2 |
| per | 0.37903 | m |
| mL | 2.9706 | dimensionless |
| eta_fin | 0.3349 | dimensionless |
| R_fin | 0.5170 | K/W |
| q_dot (torch) | 812.4 | W |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/ -->

## Verification

Compared with the solution stored in the original `.eez` file (extracted
`Example 1.6-1 Soldering Tubes.EES`). The stored temperatures are in K (the original
writes the inputs with `ConvertTemp(C,K,…)`), so the comparison uses `--ees-units`,
which converts them to °C:

```
15 common variables, 0 differ (rtol=0.001); only in EES: 4; only in CoolSolve: 2
```

Without `--ees-units` only `T_infinity` and `T_m` differ, by construction (K in the
reference, °C in the model; the difference `T_m - T_infinity` is the same 210 K/°C in
both). The four variables only in EES are `D` (alias record of `D_in`) and the part-b
variables `L_ins`, `L_ins_ft`, `R_cond_ins`, which are not compiled in the `Part_a`
branch; their stored values belong to an earlier part-b run and were hand-checked for
consistency instead (R_cond_ins + R_fin(bare length) = 0.8398 K/W ≈ 2*210/500). Maximum
relative difference taken from the torch heat rate and the fin efficiency: **1.2e-10**
(`eta_fin`, stored 0.3348629749 vs CoolSolve 0.334862974860; `q_dot`: 2.4e-11). The model
is pure algebra (no property calls), so agreement is at rounding level.

## Source and attribution

Example 1.6-1 of *Heat Transfer*, G.F. Nellis and S.A. Klein, Cambridge University Press,
2009; EES file distributed by F-Chart Software with the book examples
(`example%201.6-1%20soldering%20tubes.eez`, which contains the binary
`Example 1.6-1 Soldering Tubes.EES` used here). The plain-text mirror is published under
MIT by the EES-Community/ees-examples repository. Published in the library under MIT.

## Conversion log

- **2026-11-26 — import**: `ees_extract.py` on the `Example 1.6-1 Soldering Tubes.EES`
  extracted from the `.eez` (EES X11.908, 20 variables, no tables; the plain-text mirror
  `example_1.6-1_soldering_tubes.ees` has the same equations and stray bytes after
  `$endif`, which were not copied). Unit system of the original already
  `SI MASS DEG PA C J`; the two `ConvertTemp(C,K,…)` temperature inputs were written in
  °C (`T_infinity = 20`, `T_m = 230`) since both only feed the difference
  `T_m - T_infinity`, so nothing else changes. Removed the `$UnitSystem` and `$Tabstops`
  directives and the source-URL comment (kept in `model.json`/README). Kept as in the
  original: `Convert(inch,m)`, `Convert(ft,m)`, `pi`, `Sqrt`, the hyperbolic `Tanh` (its
  argument is dimensionless; it is *not* a trigonometric function, so no 180/pi factor),
  `D$='Part_a'`, the `$if`/`$elseif`/`$endif` branches and the part-b equations and
  names unchanged. Comments paraphrase the original; all equations unchanged.
- **Niche**: nearest library model is CSL-0450 (`soldering_two_pipes`, Example 3.5 of the
  2021 book, same numbers): there each of the two pipes *is* the fin and part b computes
  the torch power for a *given* sleeve length; here the pipe halves at the joint form the
  fin and part b solves the *insulated length* from a fixed 500 W torch through a
  string-keyed `$if` — an inverse design problem the library did not have.
- **Level**: score of docs/taxonomy.md §3: equations 16 (< 50) → 0; largest block 1 → 0;
  no functions/arrays → 0; no multi-zone → 0; no semi-empirical physics → 0; no curated
  guesses → 0; total 0 → level 1 (the inventory guessed level 2).

## Limitations and CoolSolve gaps

Physical: one-dimensional fin assumption of uniform cross-section on a pipe wall (usual
straight-fin approximation, as in the original); constant properties and h constant. No
CoolSolve gap blocks the native file (`missing_features` empty).

## Related models

CSL-0450 (`soldering_two_pipes`): the same soldering exercise in the 2021 book
(Example 3.5), two-pipe version — see *Niche* above; this model is the 2009-book single
file with the two `$if` branches and the inverse part b, not the two-pipe model.
CSL-0109 (`fin_efficiency_and_wall_factors`): fin efficiency of annular (circular) fins
with Bessel functions — a different fin model, quoted by the inventory as the closest
library fin model.
