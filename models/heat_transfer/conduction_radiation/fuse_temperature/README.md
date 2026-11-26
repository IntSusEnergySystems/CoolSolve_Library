# Fuse temperature profile

🟢 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0414`

An eleven-node discretisation of a current-carrying fuse element (a thin wire
of length L and diameter D, fixed at 20 °C at both ends, losing heat by
convection and radiation to ambient air and heated by ohmic generation). The
model returns the nodal temperature profile and its maximum T_Max, to be
compared with the melting temperature (Nellis & Klein, *Introduction to
Engineering Heat Transfer*, Cambridge University Press, 2021, Example 3.7).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid conduction and surface exchange) |
| **Size** | 35 equations, largest block 9 (the coupled node balances) |
| **Source** | Nellis & Klein, *Introduction to Engineering Heat Transfer*, Cambridge University Press, 2021, Example 3.7 ([EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_3.7.ees)) |
| **Authors** | G. F. Nellis and S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-INDEX-VAR` (DUPLICATE bounds `i=1,M`, index `T[M]`, array range `T[1..M]`) and `CS-GAP-LINE-CONTINUATION` (trailing `&` of the node balance); the runnable variant is verified (see *Verification*) |

## Problem statement

A fuse element of length L = 0.025 m and diameter D = 0.001136 m carries a
current I_c = 100 A (resistivity rho_e = 1e-7 ohm-m, conductivity
k = 150 W/m-K). Both ends are held at T_end = 20 °C; the air and the
surroundings are at T_infinity = 20 °C, with h_bar = 5 W/m²-K and emissivity
e = 0.9. The wire is discretised into M = 11 nodes and the steady energy
balance of each node is solved; the maximum temperature is compared with the
melting temperature T_melt = 500 °C (the equation forcing T_max = T_melt —
used in the original to solve for the melting current — stays commented, as
in the original).

## Model

Each interior node i = 2…10 balances, per unit node:

- conduction from both neighbours: k·pi·D²·(T[i−1] − T[i])/(4·DELTAx) and
  k·pi·D²·(T[i+1] − T[i])/(4·DELTAx);
- convection to the air: h_bar·pi·D·DELTAx·(T_infinity − T[i]) (temperature
  difference, °C = K);
- radiation to the surroundings: e·sigma#·pi·D·DELTAx·((T_infinity+273.15)⁴ −
  (T[i]+273.15)⁴) — absolute temperatures inside the fourth powers only;
- ohmic generation: 4·rho_e·DELTAx·I_c²/(pi·D²).

End nodes are fixed, T[1] = T[11] = T_end; T_Max = Max(T[1..11]).

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| L / D | 0.025 m / 0.001136 m | DELTAx | 0.0025 m |
| T_infinity / T_end | 20 / 20 °C | T[6] = T_Max | 499.948 °C |
| T_melt | 500 °C | T[5] = T[7] | 481.154 °C |
| I_c | 100 A | T[4] = T[8] | 424.507 °C |
| h_bar / e | 5 W/m²-K / 0.9 | T[3] = T[9] | 329.315 °C |
| k / rho_e | 150 W/m-K / 1e-7 ohm-m | T[2] = T[10] | 194.722 °C |
| M | 11 | x[6] | 0.0125 m (midpoint) |

The profile is symmetric and peaks at the midpoint; at 100 A the fuse runs
just below its melting temperature (499.95 °C < 500 °C), as in the original.

## How to run

The native file `fuse_temperature.eescode` keeps the original EES text
(variable DUPLICATE bounds, `T[M]`, `Max(T[1..M])`, the `&`-continued node
balance); CoolSolve refuses those forms (see *Limitations and CoolSolve
gaps*). Run the runnable variant instead:

```bash
coolsolve ./fuse_temperature_coolsolve.eescode
```

No `.initials` needed: the solver converges in 5 iterations from its default
guesses. The variant is regression-tested as `CSL-0414:coolsolve` against
its `.sol` baseline.

## Results

| Quantity | Value |
|---|---:|
| DELTAx | 0.0025 m |
| T[2] = T[10] | 194.7216 °C |
| T[3] = T[9] | 329.3151 °C |
| T[4] = T[8] | 424.5068 °C |
| T[5] = T[7] | 481.1539 °C |
| T[6] | 499.9481 °C |
| T_Max | 499.9481 °C (vs T_melt = 500 °C: just below melting) |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. the
     temperature profile T[i] vs x[i] of the variant,
     figures/fuse_temperature_profile.png -->

## Verification

The verification concerns the **runnable variant** (the native file does not
parse in CoolSolve). Reference: the solution stored in the binary example
inside `ees-examples-raw/Case_Study/example_3.7.eez` (zip), whose inner
`Example 3.7.EES` was extracted with `tools/ees_extract.py` (EES X11.917;
1016 decoded variable records, no tables).

`compare_solution.py fuse_temperature_coolsolve.sol reference/ees_variables.csv
--ees-units` (which converts the K-stored temperatures — including the array
elements `T[i]` and `T_Max` — to °C): *"35 common variables, 0 differ
(rtol=0.001); only in EES: 981; only in CoolSolve: 2"*. The 981 only-in-EES
records are stale leftovers of earlier runs with a finer grid (e.g.
`T[12..500]`, `x[12..1014]`, the peak `T[251]` = 773.32 K of a 500-node run),
the leftover variable `current` (older name of `I_c`, absent from the
equations) and the loop index `i` (stored value inf); the 2 only-in-CoolSolve
names are the built-in constants `pi` and `sigma#`. Maximum relative
difference over the 35 common variables: **1.1e-08** (on `T[6]`, truncation
of the stored value: 499.9481283 stored against 499.9481231 computed); every
other variable agrees to better than 1e-9.

Plausibility: the profile is symmetric with its maximum at the midpoint, and
at I_c = 100 A the fuse runs 0.05 °C below its melting temperature — the
point of the example.

## Source and attribution

Example 3.7 of **G. F. Nellis and S. A. Klein**, *Introduction to
Engineering Heat Transfer*, Cambridge University Press, 2021, from the EES
example set of F-Chart Software (MIT licence). Plain-text mirror published by
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_3.7.ees);
the binary example (`example_3.7.eez`) of the same repository holds the
stored solution (inventory candidate `EEX-208`).

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py`, CoolSolve repository):
  - Unit conversion by hand (§6 of CoolSolve `docs/ees_import.md`): the
    original is `$UnitSystem SI K Pa J` (the stored binary reports
    `…RAD PA K J`; no trigonometric function in the equations, so no impact).
    Temperatures converted K → °C: `T_infinity = 20 [°C]` (293.15 K),
    `T_end = 20 [°C]` (293.15 K), `T_melt = 500 [°C]` (773.15 K); the
    `ConvertTemp` and `Convert` calls of the original are replaced by the
    converted values with the original in the comment. Conduction, convection
    and the generation term use temperature differences (unchanged). The
    radiation term needs absolute temperatures: 273.15 added to `T_infinity`
    and to `T[i]` inside the fourth powers only. `L = 0.025 m` (2.5 cm),
    `D = 0.001136 m` (1.136 mm); no other unit-dependent quantity.
  - The stored binary also holds a variable record for a name `current`
    (guess 1, value 100) that appears nowhere in the equations — an older
    name of `I_c` from an earlier version of the example; it is ignored.
  - The EES licence and display tags were removed; comments kept as in the
    original (English already), section titles added; the `[-]` unit
    annotations of `e` and `M` dropped (dimensionless).
  - Level: 35 equations (largest block 9, the node balances), DUPLICATE
    arrays and a discretised model, no property call, converges from default
    guesses — score 0+1+1+1+0+0 = 3 → level 2 (as the inventory guessed).
- **2026-11-25 — runnable variant** `fuse_temperature_coolsolve.eescode`:
  the changes forced by `CS-GAP-INDEX-VAR` and `CS-GAP-LINE-CONTINUATION`
  are, and only are: `DUPLICATE i=1,M` → `i=1,11`, `DUPLICATE i=2,(M-1)` →
  `i=2,10`, `T[M]=T_end` → `T[11]=T_end`, `Max(T[1..M])` → `Max(T[1..11])`
  (M stays 11 and is still used in `(M-1)`, which is plain arithmetic), and
  the node balance written on one line (the two `&` continuations joined).
  Every variable keeps its name; valid EES, no CoolSolve-only syntax.

## Limitations and CoolSolve gaps

- `CS-GAP-INDEX-VAR`: CoolSolve refuses an array index or range bounded by a
  main-program variable (`DUPLICATE i=1,M`, `T[M]`, `Max(T[1..M])`), so the
  native file — kept in valid EES — does not run. The runnable variant writes
  the constant value 11.
- `CS-GAP-LINE-CONTINUATION`: CoolSolve refuses the trailing `&` that
  continues the node balance over three lines (valid EES); the variant joins
  them.
- The melting condition `{T_max=T_melt}` stays commented, as in the original
  (activating it turns the model into a one-point iteration for the melting
  current).

## Related models

- (none yet: first discretised electrical-heating model in the library;
  `composite_wall_contact` `CSL-0409` and `composite_wall_series_parallel`
  `CSL-0413` are resistance-network models of the same source chapter.)
