# Zero-order double-effect LiBr absorption cycle (property-free)

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0388`

A **zero-order** (endoreversible, property-free) model of a double-effect LiBr
absorption cycle, from Herold, Radermacher & Klein, *Absorption Chillers and
Heat Pumps* (CRC Press, 2nd ed. 2015), Example 7.2. The three external heat
reservoirs (generator, condenser, evaporator) exchange heat through finite
conductances with an internal reversible cycle whose three temperatures are
linked by the second-law closure of the book's Chapter 2 — no working-fluid
properties are ever called. With the balanced conductance design of the
example, the computed COP equals the book's Table 2.2 recipe `2·T_e/T_h`.
The folder ships the **single-effect counterpart with total-area allocation**
(Example 2.2) as a variant file.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | none (property-free zero-order model; LiBr/water machine) |
| **Size** | main 18 equations (largest block 6); variant 23 equations (largest block 6) |
| **Source** | [ees-examples @5c703d0](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex7_2.ees) `Case_Study/ex7_2.ees` and `Case_Study/ex2_2.ees` (F-Chart Software) |
| **Authors** | K. E. Herold, R. Radermacher, S. A. Klein (book); S. A. Klein / F-Chart Software (EES files) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified against the EES stored solutions (see *Verification*) |

## Problem statement

*Example 7.2* (paraphrased): for the double-effect zero-order model with the
balanced conductance design `UA_h = 1`, `UA_c = 3`, `UA_e = 2` kW/K and
reservoir temperatures 150/30/12 °C, compute the heat rates, the internal
cycle temperatures and the COP, and compare with the reversible COP and the
Table 2.2 recipe. *Example 2.2* (paraphrased, variant file): a single-effect
zero-order cycle with a total heat-exchanger area of 10 m² shared between
generator, condenser and evaporator (`U` = 0.5 kW/m²-K, reservoirs
200/50/−20 °C); the original is solved in EES with the Min/Max command.

## Model

Heat reservoirs `T_h`, `T_c`, `T_e` (K); internal endoreversible cycle
temperatures `T_h_i`, `T_c_i`, `T_e_i`; conductances `UA` with resistances
`R = 1/UA` (main file, balanced design):

- `Q_dot_h = (T_h − T_h_i)/R_h`, `Q_dot_c = (T_c_i − T_c)/R_c`,
  `Q_dot_e = (T_e − T_e_i)/R_e` (Eqns 2.17–2.19);
- overall energy balance `Q_dot_h + Q_dot_e = Q_dot_c` (Eqn 2.20);
- second-law (reversible) closure
  `Q_dot_e/Q_dot_h = [T_e_i/T_h_i]·[(T_h_i − T_c_i)/(T_c_i − T_e_i)]`
  (Eqn 2.21) with the effect specific-temperature relation: double effect
  `T_h_i − T_c_i = 2·(T_c_i − T_e_i)` (Eqn 2.22 with the factor 2; single
  effect in the variant, factor 1);
- results: `COP = Q_dot_e/Q_dot_h`, reversible `COP_rev =
  [T_e/T_h]·[(T_h − T_c)/(T_c − T_e)]`, recipe `COP_chk = 2·T_e/T_h`.

Variant file: `U`, `A_tot` and the area split `A_h`, `A_c` (free under EES
Min/Max), `A_e = A_tot − A_h − A_c`, `UA = A·U = 1/R`, plus `CAP = Q_dot_e`
and the Carnot COP; the single-effect relation has no factor 2.

| Inputs (main) | Value | Outputs | Value |
|---|---|---|---|
| `T_h` / `T_c` / `T_e` | 423.15 / 303.15 / 285.15 K (150/30/12 °C) | `Q_dot_h` / `Q_dot_c` / `Q_dot_e` | 17 889 / 42 000 / 24 111 W |
| `UA_h` / `UA_c` / `UA_e` | 1 / 3 / 2 kW/K | `T_h_i` / `T_c_i` / `T_e_i` | 405.26 / 317.15 / 273.09 K |
| | | `COP` / `COP_rev` / `COP_chk` | 1.3477 / 4.4925 / 1.3477 |

| Inputs (variant) | Value | Outputs (stored allocation) | Value |
|---|---|---|---|
| `T_h` / `T_c` / `T_e` | 473.15 / 323.15 / 253.15 K (200/50/−20 °C) | `CAP = Q_dot_e` | 14 652 W |
| `U` / `A_tot` | 500 W/m²-K (0.5 kW/m²-K) / 10 m² | `COP` / `COP_Carnot` | 0.5299 / 1.1465 |
| `A_h` / `A_c` / `A_e` | 4 / 3 / 3 m² (stored run) | `UA_h` / `UA_c` / `UA_e` | 2 000 / 1 500 / 1 500 W/K |

## How to run

```bash
coolsolve ./absorption_zero_order_double_effect.eescode           # main model
coolsolve ./absorption_zero_order_double_effect_single_effect.eescode  # single-effect variant
```

Both files are square and solve in ~100 iterations; `.initials` (the stored
EES values) are needed — from default guesses the implicit 6-equation block
stops on a singular Jacobian. In the variant, CoolSolve evaluates
`$ifnot MinMax` with `MinMax = false` (it has no optimiser), so the
non-optimised branch (`A_h = 4`, `A_c = 3`, exactly the stored EES run)
applies; the `A_h`/`A_c` allocation study below replaces the EES Min/Max.

## Results

The double-effect COP (1.3477) equals the Table 2.2 recipe `2·T_e/T_h`
(1.347749025 vs 1.347749102, 5.7·10⁻⁸ relative) — the point of the balanced
conductance design: with `UA_c = UA_h + UA_e` the internal heat rates match
the recipe. The reversible COP bound is 4.4925. In the single-effect variant
the COP (0.5299) is 46 % of its Carnot bound (1.1465).

### Area allocation of the variant (sweep of 294 CoolSolve runs)

The original EES file is solved with the *Min/Max* command (F4), whose setup
(objective, decision variables) lives in the GUI and is **not stored in the
file**; the file comment announces the *minimum heat input temperature*, and
the stored solution is the `A_h = 4`, `A_c = 3` run. The CoolSolve sweep
maps the capacity over the allocation triangle (`A_h` 1.5–5 m², `A_c`
1–6 m², `A_e = 10 − A_h − A_c` ≥ 0.5 m²): CAP is maximal — **17 484 W at
`A_h` = 2.75, `A_c` = 5.0, `A_e` = 2.25 m²** (+19.3 % over the stored
allocation) — on a flat plateau (17.4 kW within ±0.25 m²), and decreases
toward every edge of the triangle. On the `A_c` = 3 slice through the stored
point the maximum sits at `A_h` = 3.8 m² (14 668 W, only +0.11 %). The stored
allocation is therefore not the capacity optimum: the lost Min/Max setup
must have targeted something else (per the file comment, the minimum heat
input temperature).

![Capacity vs area allocation of the single-effect variant: CoolSolve sweep (294 runs), stored EES allocation and sweep maximum](figures/absorption_zero_order_double_effect_area_allocation.png)

## Verification

Both files were solved and compared with the **stored solutions of the .eez
companions** of the two source files (EES 11.926), hand-converted to SI
(kW/K → W/K, K/kW → K/W, kW → W; temperatures kept in K):

- **Main file**: `18 common variables, 0 differ (rtol=0.001)`; at
  `--rtol 1e-9` the maximum relative deviation is **5.70e-08 on `COP`**
  (3.3e-08 on `Q_dot_h`, 1.4e-09 on `T_h_i`) — machine precision (explicit
  algebra only).
- **Variant**: `23 common variables, 0 differ (rtol=1e-09)`.
- **Analytical check**: the computed double-effect COP equals the Table 2.2
  recipe `COP_chk = 2·T_e/T_h` within 5.7·10⁻⁸ relative, as the textbook
  predicts for the balanced conductance design.

The reference CSV kept a spurious record named `SI` (only in EES), excluded
from the comparison.

## Source and attribution

EES examples `Case_Study/ex7_2.ees` and `Case_Study/ex2_2.ees` from the
[F-Chart Software EES distribution](https://fchartsoftware.com/ees/examples/examples_achp_2015/),
MIT licence, cited via
[ees-examples @5c703d0](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex7_2.ees)
(inventory rows EEX-106 and EEX-085; the stored solutions come from the
repository's `.eez` companions). They accompany **Herold, Radermacher &
Klein, *Absorption Chillers and Heat Pumps*, CRC Press, 2nd edition, 2015**,
Examples 7.2 and 2.2 and Eqns 2.17–2.22 of Chapter 2 (the equations section
of the book is the model itself; the problem statements above are
paraphrases). `{$ID$}` stamp: EES licence #0002, S. A. Klein, F-Chart
Software.

## Conversion log

- **2026-11-22 — import** (`tools/ees_extract.py` on the `.eez` companions):
  unit system `SI MASS DEG KPA C KJ` converted **by hand** to SI-Pa-J:
  `UA_h/UA_c/UA_e` 1/3/2 kW/K → 1000/3000/2000 W/K (variant `U`
  0.5 kW/m²-K → 500 W/m²-K); the `R = 1/UA` and `Q_dot = ΔT/R` equations
  carry no numeric factor and return W; `ConvertTemp(C,K,150)` etc. are
  replaced by `T_h = 423.15 [K] "150 °C in the original"` — **temperatures
  are kept in K, as in the original** (its own variables hold K values and
  every relation of the zero-order closure needs absolute temperatures; the
  °C inputs stay in the comments). COP variables are dimensionless.
- **2026-11-22 — clean-up**: `$TabStops` and the `{Press F2 to solve}` /
  download-link comments dropped (GUI helpers); the comment `Single effect,
  Eqn 2.22` on the factor-2 relation of ex7_2 is a copy-paste slip and was
  corrected to *double effect* (no equation change); English comments kept.
- **2026-11-22 — guesses**: `.initials` from the stored solutions; without
  them the 6-variable implicit block fails (SingularJacobian from default
  guesses) in both files.
- **2026-11-22 — optimisation policy (variant)**: EES solves ex2_2 with the
  Min/Max command (F4, GUI-only settings, not stored in the file). The
  native file is kept faithful with its `$ifnot MinMax … $endif` block;
  CoolSolve (no optimiser, `CS-GAP-OPTIM`) evaluates the directive with
  `MinMax = false` and solves the non-optimised branch, which is exactly the
  stored EES run (23/23 variables agree) — **no blocked file, no
  `_coolsolve` variant needed**. The Min/Max study is replaced by the 294-run
  allocation sweep documented above; it shows the stored `A_h = 4, A_c = 3`
  allocation is not the CAP optimum (2.75/5.0 m² is, +19.3 %).
- **2026-11-22 — triage of the two rows**: EEX-106 (`ex7_2.ees`) is `added`
  as CSL-0388; EEX-085 (`ex2_2.ees`) is the single-effect counterpart of the
  same zero-order closure (Eqns 2.17–2.21 identical, factor 1 in Eqn 2.22,
  area allocation instead of fixed conductances) and is `merged` into this
  model as the variant file. Nearest library models: CSL-0043,
  CSL-0368 (property-based absorption cycles) — see *Niche*.
- **Level**: equations 18 (0), largest block 6 (1), no functions/arrays
  (0), three coupled heat exchangers (1), no calibration/off-design (0),
  curated guesses needed (1) → score 3 → level 2 (as guessed in the
  inventory).

## Niche

The **first property-free (zero-order) absorption model of the library**:
every other absorption model (e.g. `CSL-0043` *libr_water_absorption_chiller*,
single-effect LiBr/water with UA-limited exchangers, or `CSL-0368`
*libr_double_effect_parallel_flow*, property-based double-effect) computes
state points with fluid property calls, while this model closes the cycle
with reservoir temperatures, conductances and the reversible requirement
only — it is the analytical skeleton of Chapter 2 of Herold et al. and makes
the COP recipes (`2·T_e/T_h` for a balanced double-effect design) checkable
to machine precision. The endoreversible methodology (internal reversible
machine between finite-conductance reservoirs) is shared with `CSL-0350`
*curzon_ahlborn_max_power*, which is a **heat engine** at maximum power;
here it is a refrigerator/chiller with a second-law closure and an area
allocation. The double-effect vs single-effect pair quantifies the COP
gain of the second generator (1.35 vs 0.53 at their respective operating
points).

## Limitations and CoolSolve gaps

- Zero-order model: no properties, no actual solution concentrations, no
  heat-exchanger pinch constraints beyond the endoreversible closure;
  results are upper bounds / textbook recipe checks, not component ratings.
- `CS-GAP-OPTIM`: the Min/Max command of the original variant file cannot be
  reproduced (registered gap, referenced not re-reported). It does **not**
  block the shipped files — CoolSolve takes the non-optimised branch, which
  is the stored EES run — but the allocation optimum had to be mapped by the
  sweep instead.

## Related models

- `CSL-0043` *libr_water_absorption_chiller*: single-effect LiBr/water
  chiller with UA-limited heat exchangers — the property-based counterpart
  of the single-effect variant.
- `CSL-0368` *libr_double_effect_parallel_flow*: property-based double-effect
  LiBr cycle (parallel flow) — the property-based counterpart of the main
  model.
- `CSL-0350` *curzon_ahlborn_max_power*: endoreversible heat engine between
  finite-conductance reservoirs — the same zero-order methodology applied to
  power generation instead of cooling.
