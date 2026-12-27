# Composite wall in series or parallel

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0413`

A composite wall made of two layers (A and B) of equal thickness and
cross-sectional area, modelled as a thermal resistance network. The string
variable `Arrangement$` selects the topology — `'Series'` (layers one after
the other) or `'Parallel'` (layers side by side) — and the model computes the
equivalent resistance, the heat rate through the wall and, in the series
case, the interface temperature. Textbook Example 2.4 of Nellis & Klein
(2021), kept as the minimal series/parallel counterpart of the composite-wall
models of the library.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none |
| **Size** | 12 equations, all explicit (largest block: 1) |
| **Source** | EES example set of F-Chart Software — Example 2.4 of Nellis & Klein, *Introduction to Engineering Heat Transfer* (CUP, 2021) |
| **Authors** | G. F. Nellis, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — runs; import verified against the EES stored solution (see *Verification*) |

## Problem statement

Two materials, A (k = 10 W/m-K) and B (k = 1 W/m-K), each 0.1 m thick with
cross-sectional area 1 m², separate temperatures T_H = 300 K and T_C = 100 K
(converted here to 26.85 °C and −173.15 °C). Determine the equivalent
resistance of the network, the rate of heat transfer and (series arrangement)
the interface temperature, for the series and for the parallel arrangement.

## Model

Plane-wall conduction resistances `R_pw_A = L/(k_A*A_c)` and
`R_pw_B = L/(k_B*A_c)` [K/W]. The `$if Arrangement$='Series'` directive
selects the branch:

- **Series**: `R_eq = R_pw_A + R_pw_B`, `q_dot = (T_H - T_C)/R_eq`,
  `T_int = T_H - q_dot*R_pw_A` (temperature at the A/B interface).
- **Parallel**: `R_eq = (1/R_pw_A + 1/R_pw_B)^(-1)`, same heat-rate equation.

Both branches are kept, as in the original; `Arrangement$ = 'Series'` is a
constant, so the series branch is the one that executes in the default run.

| Inputs | Value | Outputs (series) | Value |
|---|---|---|---|
| `L` layer thickness | 0.1 m | `R_eq` equivalent resistance | 0.11 K/W |
| `k_A` / `k_B` conductivities | 10 / 1 W/m-K | `q_dot` heat rate | 1818.18 W |
| `A_c` cross-sectional area | 1 m² | `T_int` interface temperature | 8.67 °C |
| `T_H` / `T_C` boundary temperatures | 26.85 / −173.15 °C | | |

## How to run

```bash
coolsolve ./composite_wall_series_parallel.eescode
```

Change `Arrangement$` to `'Parallel'` to select the other branch. With the
parallel network the equivalent resistance is 1/110 = 0.009091 K/W and the
heat rate 22 000 W (hand calculation).

## Results

| Quantity | EES (stored, K) | CoolSolve (°C) |
|---|---:|---:|
| `R_pw_A` [K/W] | 0.01 | 0.01 |
| `R_pw_B` [K/W] | 0.1 | 0.1 |
| `R_eq` [K/W] | 0.11 | 0.11 |
| `q_dot` [W] | 1818.18 | 1818.18 |
| `T_int` | 281.8182 K | 8.6682 °C |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a parametric plot of
     q_dot vs k_B for the two arrangements, figures/composite_wall_series_parallel_*.png -->

## Verification

Compared with the solution stored in the inner `Example 2.4.EES` of the
`.eez` of the source (extracted with `tools/ees_extract.py`, EES X11.917).
Output of `compare_solution.py composite_wall_series_parallel.sol
reference/ees_variables.csv --ees-units`:

```
Converted EES reference values: T_H (K->C), T_C (K->C), T_int (K->C)

11 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1
```

The only-in-CoolSolve variable is the string `Arrangement$`, which EES does
not export to the variable list. All explicit equations (resistances, heat
rate, interface temperature) were additionally recomputed by hand; they agree
exactly.

## Source and attribution

Example 2.4 of **G. F. Nellis and S. A. Klein**, *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021, from the EES example set of
F-Chart Software.

Source files:
plain-text mirror
`https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_2.4.ees`
(inventory candidate `EEX-184`); binary example with the stored solution:
`ees-examples-raw/Case_Study/example_2.4.eez` of the same repository (the
inner `Example 2.4.EES` was extracted before running `ees_extract.py`).

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the inner `.EES` of the
  `.eez`): EES X11.917, unit system `SI MASS DEG PA K J` → converted by hand
  to °C: `T_H = 26.85 °C "300 K in the original"`,
  `T_C = -173.15 °C "100 K in the original"`. Every temperature relation of
  the model is a difference or a difference added to/subtracted from `T_H`
  (`q_dot`, `T_int`), so no 273.15 term was added and `R_eq`, `R_pw_A`,
  `R_pw_B`, `q_dot` are unchanged; `T_int` is now in °C. The `$UnitSystem`
  and `$TabStops` directives were removed. The stray bytes following `$endif`
  in the plain-text mirror (a corrupted stamp of the `.ees` text file, not
  part of the equations stored in the binary) were not copied. The download
  note of the mirror and the EES GUI tags (`{$ID$…}`, `{$PX$…}`, `{$ST$ON}`)
  were removed. Comments paraphrased from the original, in English.
- The `Convert` function was not used (no unit conversion inside the
  equations).
- **Level**: score 0 of docs/taxonomy.md §3 (< 50 equations, all explicit,
  no function/array, single zone, no calibration or tuning) → level 1.
- **2026-12-27 — dashboard** `dashboards/main.html`: the two layers in series or in parallel with their resistance circuit, the temperature through the wall and the heat rate against the conductivity of B. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- None: the native file runs in CoolSolve as is (`$if` on a constant string
  is supported).
- Physical limitation, as in the original: one-dimensional conduction,
  constant conductivities, identical thickness and area for both layers; no
  contact resistance or surface convection/radiation (Example 2.6 of the same
  chapter extends the network).

## Related models

- `CSL-0409` *composite_wall_contact*: Example 2.6 of the same chapter — the
  composite-wall network extended with a contact resistance and a linearised
  radiation resistance (imported in parallel with this card, C-519).
- `CSL-0392` *variable_conductivity_wall* and the other models of
  `heat_transfer/conduction_radiation` treat conduction with more detailed
  closures; this model is the minimal series/parallel resistance example.
