# Magnetic-ablation thermoseed: spherical conduction with heat generation

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0369`

Analytical steady conduction around a spherical magnetic thermoseed that
generates heat inside living tissue: a parabolic temperature profile inside
the seed, a 1/r profile in the tissue, continuity of temperature and heat
flux at the seed surface, and the radius at which the tissue reaches the
50 °C lethal isotherm (the extent of the lesion).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid conduction, constant properties) |
| **Size** | 21 equations (largest block: 1) |
| **Source** | Nellis & Klein, *Heat Transfer*, Cambridge University Press, 2009, example 1.3-1 ([EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.3-1_magnetic_ablation.ees)) |
| **Authors** | G. F. Nellis and S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-NAME-PRIME` and `CS-BUG-UNARY-POW`; the runnable variant is verified (see *Verification*) |

## Problem statement

A spherical thermoseed of radius r_ts = 1 mm (k_ts = 10 W/m-K) implanted in
tissue (k_t = 0.5 W/m-K, body temperature T_b = 37 °C) dissipates a total of
g_dot_ts = 1 W of thermal energy generated uniformly inside it (e.g. by an
alternating magnetic field). Find the temperature distribution in the seed
and in the surrounding tissue, the maximum tissue temperature at the seed
surface, and the radius of the lesion — the tissue volume in which the
temperature reaches the 50 °C lethal isotherm for cell death. Paraphrased
from the textbook exercise; the original text is not reproduced.

## Model

- Volumetric generation in the seed g_dot_vol_ts = 3·g_dot_ts/(4π·r_ts³)
  [W/m³] (uniform).
- Seed (0 ≤ r ≤ r_ts): steady conduction with uniform generation, so the
  profile is parabolic, T_ts(r) = −r²·g_dot_vol_ts/(6·k_ts) + C_1/r + C_2
  [K]; C_1 = 0 keeps the centre temperature finite.
- Tissue (r ≥ r_ts): no generation, T_t(r) = C_3/r + C_4 [K]; C_4 = T_b
  imposes the body temperature far from the seed.
- Interface at r = r_ts: continuity of temperature
  (−r_ts²·g_dot_vol_ts/(6·k_ts) + C_2 = C_3/r_ts + C_4) and continuity of
  heat flux (−k_ts·(−r_ts·g_dot_vol_ts/(3·k_ts)) = −k_t·(−C_3/r_ts²)),
  which determine C_2 and C_3.
- Outputs: T_ts, T_t at the plotting radius r (= r_mm = 1 mm, the original's
  plot input), T_t_max = C_3/r_ts + T_b, and the lesion radius from
  T_lethal = 50 °C = C_3/r_lesion + C_4.
- Temperatures are computed in K and converted at the outputs with
  `ConvertTemp` (as in the original); no fluid and no property calls.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| r_ts / k_ts | 1 mm / 10 W/m-K | C_2 / C_3 | 473.2838167 K / 0.1591549431 K-m |
| g_dot_ts | 1 W | g_dot_vol_ts | 2.387324146378e8 W/m³ |
| T_b / k_t | 37 °C / 0.5 W/m-K | T_t_max | 469.3049431 K (196.1549431 °C) |
| r_mm (plot radius) | 1 mm | r_lesion | 12.2427 mm |
| T_lethal | 50 °C | T at r = r_mm | 196.1549431 °C (seed centre: 200.13 °C) |

## How to run

The native file `thermoseed_ablation_sphere.eescode` keeps the original EES
text (the name `g```_dot_ts` and the unparenthesised power `-r_ts^2*…`);
CoolSolve cannot parse it (see *Limitations and CoolSolve gaps*). Run the
runnable variant instead:

```bash
coolsolve ./thermoseed_ablation_sphere_coolsolve.eescode
```

No `.initials` needed: the system is linear in the integration constants and
converges from the default guesses (25 iterations). The variant is
regression-tested as `CSL-0369:coolsolve` against its `.sol` baseline.

## Results

| Quantity | Value |
|---|---:|
| Seed-centre temperature | 200.13 °C |
| Seed-surface / maximum tissue temperature T_t_max | 196.1549431 °C |
| Lesion radius r_lesion (50 °C isotherm) | 12.2427 mm |
| Heat generated in the seed | 1 W |
| Heat conducted away at the interface (4π·k_t·C_3) | 1.000000000000 W |

The seed is hotter than the tissue everywhere (parabola above the 1/r curve),
the tissue falls to the 37 °C body temperature asymptotically, and the
50 °C isotherm sits 12.24 mm from the centre.

![Temperature profile of the thermoseed and the tissue](figures/thermoseed_ablation_sphere_profile.png)
Temperature profile from the solved integration constants (blue: seed,
red: tissue); the dashed line is the 50 °C lethal isotherm and the dotted
lines mark r_ts and the lesion radius.

## Verification

The verification concerns the **runnable variant** (the native file does not
parse in CoolSolve). Reference: the solution stored in the binary example
`ees-examples-raw/Case_Study/example_1.3-1_magnetic_ablation.eez`, extracted
with `tools/ees_extract.py` (EES X11.908, 20 variables, no tables).

1. **Full stored CSV** (`compare_solution.py thermoseed_ablation_sphere_coolsolve.sol
   reference/ees_variables.csv`): *"20 common variables, 0 differ
   (rtol=0.001); only in EES: 0; only in CoolSolve: 2"*. The two
   only-in-CoolSolve variables are `g_dot_vol_ts` (the EES name
   `g```_dot_ts` has no stored record — the extractor skips names with
   characters outside `[A-Za-z0-9_]`, `CS-BUG-EXTRACT-NAME-CHARS`) and `pi`.
   Maximum relative difference over the 20 common variables: **1.5e-06**
   (on `r_lesion`/`r_lesion_mm`); every other variable below 6.6e-11.
2. The `r_lesion` deviation is a stale stored record, not a model
   difference: the stored `C_3`, `T_lethal` and `C_4` inserted in the model's
   own equation give 0.01224268793014 m, i.e. the CoolSolve value, while the
   stored record reads 0.01224270569 m (1.5e-06 off, consistent with none of
   the other stored values). `C_3` itself agrees to 5.1e-11.
3. **Energy balance**: the heat conducted into the tissue at the interface,
   4π·k_t·C_3, equals the total generation g_dot_ts = 1 W
   (1.0000000000000293 W, relative deviation 2.9e-14).
4. **Hand checks**: the flux-continuity equation with C_1 = 0 gives
   C_3 = r_ts³·g_dot_vol_ts/(3·k_t) = g_dot_ts/(4π·k_t) =
   0.1591549431 K-m (agreeing with the solve to 5.1e-11), and the lesion
   radius r_lesion = C_3/(T_lethal − T_b) = 0.1591549431/13 = 12.2427 mm —
   the same numbers that close the energy balance of item 3.

## Source and attribution

Example 1.3-1 of **G. F. Nellis and S. A. Klein**, *Heat Transfer*,
Cambridge University Press, 2009, distributed as an EES example by
F-Chart Software. The plain-text mirror of the file is published under MIT
by [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.3-1_magnetic_ablation.ees)
(commit 5c703d0, file `Case_Study/example_1.3-1_magnetic_ablation.ees`, also
the inventory candidate `EEX-374`); the binary `.eez` with the stored
solution is `ees-examples-raw/Case_Study/example_1.3-1_magnetic_ablation.eez`
of the same repository (licence tag `{$ID$ … S.A. Klein, F-Chart Software}`:
licence holder, not authorship).

## Conversion log

- **2026-11-21 — import** (`tools/ees_extract.py` on the `.eez`): EES
  X11.908, unit system `SI MASS RAD PA K J`. **No unit conversion**: the
  model holds its temperatures in K and converts at the outputs with
  `ConvertTemp(K,C,·)` / `ConvertTemp(C,K,·)`; the `Convert`/`ConvertTemp`
  calls are kept as in the original and the numbers stay unit-agnostic in
  CoolSolve (the RAD setting is irrelevant: no trigonometric function is
  used). The `$UnitSystem` directive and the display-only `$Tabstops`
  directive were deleted (library rule, `CS-GAP-UNITSYSTEM`); `{$ID$}`,
  `{$PX$}`, `{$ST$}` tags removed by the extractor. No lookup or parametric
  tables; the three `$ifnot ParametricTable…` blocks are the branches EES
  uses in a normal run (CoolSolve evaluates `PARAMETRICTABLE` as false and
  keeps them: `g_dot_ts` and `r_mm` are present). No `.initials`: linear
  system, converges from the default guesses.
- **2026-11-21 — native file blocked** by two CoolSolve issues:
  `CS-GAP-NAME-PRIME` (*"Invalid variable name 'g```_dot_ts': the character
  '`' is not allowed in a name"*, four occurrences) and
  `CS-BUG-UNARY-POW` (with the first worked around, the solve runs but
  CoolSolve reads `-r_ts^2*…` as `(-r_ts)^2*…`: `C_2` = 465.326 K against
  473.2838167 K in EES, 1.68e-02 relative, and the profile sign of that
  term flips; reproducer `x = 3` ⏎ `y = -x^2` gives y = 9 in CoolSolve 0.5.0,
  y = −9 in EES).
- **2026-11-21 — runnable variant** `thermoseed_ablation_sphere_coolsolve.eescode`,
  two changes forced by the gaps, physics and variable roles unchanged
  (valid EES, no CoolSolve-only syntax): the EES name `g```_dot_ts` renamed
  `g_dot_vol_ts` (`g_dot_ts` is already the total generation in W;
  `CS-GAP-NAME-PRIME`), and the two powers parenthesised,
  `-r_ts^2*g_dot_vol_ts/(6*k_ts)` → `-(r_ts^2*g_dot_vol_ts/(6*k_ts))` and
  likewise in `T_ts` (`CS-BUG-UNARY-POW`; EES reads both forms as
  `-(…)`). Solved with CoolSolve 0.5.0: SUCCESS (25 iterations), system
  square (21 equations, 21 unknowns).
- **Level**: equations 21 → 0; largest block 1 → 0; no functions/procedures
  or arrays → 0; not multi-zone/discretised → 0; no semi-empirical or
  off-design physics → 0; no curated guesses → 0. Score 0 → **level 1**.

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME`: CoolSolve refuses the character `` ` `` in variable
  names (the EES prime/derivative notation), the native file uses it in
  `g```_dot_ts`; the variant renames the variable.
- `CS-BUG-UNARY-POW`: CoolSolve evaluates `-x^2` as `(-x)^2`, EES as
  `-(x^2)`; the native file's `-r_ts^2*…`/`-r^2*…` would silently give a
  wrong `C_2` (1.68e-02), so the variant parenthesises them.
- Steady state, constant isotropic conductivities, one-dimensional radial
  conduction, no perfusion/blood-flow term in the tissue — as in the
  original.
- The stored `r_lesion` record of the source file is slightly stale (see
  *Verification*); the solve does not rely on it.

## Related models

- `CSL-0348` (*fuel_element_sphere*): the nearest model — also a sphere with
  heat generation from Nellis & Klein, but a 50-node finite-volume
  discretisation of one material with an exponential generation profile and
  a cladding/convection boundary; this model is the closed-form two-material
  solution (seed + tissue interface) and adds the lethal-isotherm lesion
  radius. Different level of detail, both directions linked.
- `CSL-0106` (*conduction_resistances_and_shapes*): the conduction
  resistance/shape-factor function library (its sphere shape factor and
  cylindrical resistances are the toolbox around this problem); no
  generation term there.
