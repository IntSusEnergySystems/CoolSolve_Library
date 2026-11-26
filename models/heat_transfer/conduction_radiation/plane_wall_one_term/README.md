# Cooling a slab of iron: one-term transient conduction in a plane wall

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0458`

One-dimensional **transient conduction in a plane wall** (an iron slab of
half-thickness `L`, initially at `T_ini`), cooled at `t = 0` by convection
(`h_bar`, `T_infinity`). The separation-of-variables solution is truncated
after its **first term**, with the eigenvalue `z1` **hand-set** (1.047, as in
the original example) instead of solved: the required center temperature
`T_center` fixes the Fourier number `Fo`, hence the **cooling time** `t`, the
**surface temperature** `T_s` at that instant and the **energy removed per
unit area** `Q`. It is the hand-calculation companion of the full series
solution `CSL-0340`.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (pure conduction; no property call) |
| **Size** | 19 equations after analysis (largest block: 1) |
| **Source** | `Case_Study/example_6.8.ees` of the EES-Community `ees-examples` collection, inventory row `EEX-264` of `sources/ees_examples/inventory.csv`; binary `.eez` original (`ees-examples-raw`) used for verification |
| **Authors** | G.F. Nellis, S.A. Klein (F-Chart Software) |
| **License** | MIT — © F-Chart Software / G.F. Nellis / S.A. Klein, via EES-Community/ees-examples |
| **CoolSolve** | 0.5.0 — native file **blocked** by `CS-BUG-UNARY-POW`: it solves but `Fo` and `t` come out **sign-flipped** (silently wrong) |

## Problem statement

Example 6.8 of *Introduction to Engineering Heat Transfer* (G.F. Nellis and
S.A. Klein, Cambridge University Press, 2021), titled *"Cooling a Slab of
Iron"* (the original file title carries a stray `9`: *"Cooling a Slab of Iron
9 (using single term approximation)"*). An iron slab (`k` = 80.5 W/m-K,
`alpha` = 23.2·10⁻⁶ m²/s) of half-width `L` = 10 cm, initially at 1000 °C, is
cooled by a fluid at 20 °C with `h_bar` = 1500 W/m²-K. Using the one-term
approximation, find the time required for the center to reach 300 °C, the
surface temperature at that time, and the energy removed per unit area.

## Model

Data (as in the original): `T_ini` = 1000 °C, `T_infinity` = 20 °C,
`T_center` = 300 °C, `L` = 10 cm, `h_bar` = 1500 W/m²-K, `k` = 80.5 W/m-K,
`alpha` = 23.2·10⁻⁶ m²/s, eigenvalue `z1` = 1.047 (hand-set; the root of
`z·tan(z) = Bi` is ≈ 1.0554, so the hand value is ~0.8 % low — kept as in the
original).

| Quantity | Relation | Unit |
|---|---|---|
| Biot number | `Bi = h_bar·L/k` | – |
| center temperature ratio | `theta_bar_center = (T_center-T_infinity)/(T_ini-T_infinity)` | – |
| first-term coefficient | `constant = 2·sin(z1)/(z1 + cos(z1)·sin(z1))` | – |
| Fourier number | `theta_bar_center = constant·exp(-z1²·Fo)` | – |
| cooling time | `t = L²·Fo/alpha` | s |
| surface temperature ratio | `theta_bar_edge = constant·exp(-z1²·Fo)·cos(z1)` | – |
| surface temperature | `T_s = T_infinity + theta_bar_edge·(T_ini-T_infinity)` | °C |
| energy fraction | `Q_bar = 1 - 2·sin(z1)·sin²(z1)·exp(-z1²·Fo)/(z1·(z1+cos(z1)·sin(z1)))` | – |
| maximum energy per area | `Q_max = rho·c·L·(T_ini-T_infinity) = 3.4·10⁸` (value given in the original) | J/m² |
| energy per area | `Q = Q_max·Q_bar` | J/m² |

The hand check of `Q_max` with the file's own properties,
`(k/alpha)·L·(T_ini-T_infinity)` = (80.5/23.2·10⁻⁶)·0.1·980 = 3.40·10⁸ J/m²,
confirms the stored value. `zz = z1²` is a helper of the original, kept.

## How to run

```bash
coolsolve ./plane_wall_one_term.eescode
```

No `.initials` needed: the system is a chain of explicit equations plus one
implicit equation for `Fo` that converges from any guess.

Run the variant, which is the file that was verified:

```bash
coolsolve ./plane_wall_one_term_coolsolve.eescode
```

The native file keeps `Exp(-z1^2*Fo)`. CoolSolve reads that as
`Exp((-z1)^2*Fo)` (`CS-BUG-UNARY-POW`), so `Fo` and the cooling time `t`
come out negative. The variant writes `Exp(-(z1^2*Fo))`. Surface temperature
and energy are the same on both files, because the sign-flipped Fourier
number still produces the product `exp(-z1²·Fo)`.

## Results

EES reference values (stored in the `.eez` original) against the runnable
variant, at the point where the center reaches 300 °C:

| Quantity | EES | CoolSolve | |
|---|---:|---:|---|
| `Bi` | 1.863354 | 1.863354 | ✓ |
| `constant` | 1.1700830 | 1.1700830 | ✓ |
| `Fo` | 1.2861025 | 1.2861030 | relative difference 3.3e-7 |
| `t` [s] | 554.3545 | 554.3547 | relative difference 3.3e-7 |
| `theta_bar_edge` | 0.1429061 | 0.1429061 | ✓ |
| `T_s` [°C] | 160.0480 | 160.0480 | ✓ |
| `Q_bar` | 0.7953802 | 0.7953803 | ✓ |
| `Q` [J/m²] | 2.704293·10⁸ | 2.704293·10⁸ | ✓ |

## Verification

Reference: the solution stored in the original `.eez` file, compared with
the runnable variant. Stored temperatures are already in °C, so
`--ees-units` converts nothing and the two commands agree:

```
19 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1
```

The extra CoolSolve name is the built-in constant `pi`. The largest relative
difference is 4.7e-7 on `theta_bar_edge`. The cooling time differs by 3.3e-7
and the surface temperature by 4.1e-7. The native file, compared the same
way, differs only on `Fo` and `t`, both by a factor of −1.

## Source and attribution

Source: `Case_Study/example_6.8.ees` of the
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
collection (commit `5c703d0`), inventory row `EEX-264` of
`sources/ees_examples/inventory.csv`; plain-text mirror, MIT licensed,
credit © F-Chart Software / G.F. Nellis / S.A. Klein. The binary original
`example_6.8.eez` (EES X11.917, `Example 6.8.EES` inside the zip, saved from
<https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/>) holds
the stored solution used as verification reference. The model is published
under the CoolSolve Library MIT licence.

## Conversion log

- **2026-11-26 — import (candidate `EEX-264`)**. The `.eez` companion (a zip)
  was unpacked to `Example 6.8.EES` and decoded with
  `CoolSolve/tools/ees_extract.py`: EES X11.917, 19 variables with stored
  solution, no tables, unit system `SI MASS RAD PA C J`.
- **Radians → degrees (the only unit conversion).** The file is saved in the
  EES *RAD* setting; CoolSolve uses degrees. All **eight** trigonometric
  arguments are multiplied by `180/pi` (3 in `constant`, 1 in
  `theta_bar_edge`, 4 in `Q_bar`); the lowercase `sin` calls are written
  `Sin`; the eigenvalue `z1` keeps its value in radians. No other equation,
  constant or input needed a conversion: the file is already SI and the
  temperatures (°C) enter only as differences (no `ConvertTemp`).
- **`(Sin(z1*180/pi))^2`**: the original writes `sin(z1)^2`; the parentheses
  make the squaring of the function value explicit (same math, valid EES).
- **`Q_max` unit annotation dropped**: `Q_max=3.4e8 [J/m^2]` becomes
  `Q_max = 3.4e8` with the unit in the comment (SI is CoolSolve's unit
  system). `Convert(cm, m)` and the helper `zz = z1^2` are kept.
- **`$TabStops` directive dropped** (tab stops of the EES equations window,
  dead code for CoolSolve).
- **Variant**: `plane_wall_one_term_coolsolve.eescode` is the runnable file.
  It replaces each `Exp(-z1^2*Fo)` with `Exp(-(z1^2*Fo))`. The native file
  keeps the original exponent and is blocked by `CS-BUG-UNARY-POW`.
- **Comments** translated/kept in English (the original was in English); the
  stray `9` of the original title is noted under *Problem statement*.
- **Level**: equations 19 → 0 points (< 50); largest block 1 → 0 points;
  no functions/arrays → 0; single zone → 0; transient problem → 1 point;
  no curated guesses → 0. Score 1 → **level 1**.

## Limitations and CoolSolve gaps

- **`CS-BUG-UNARY-POW`** (already registered; referenced, not re-reported):
  the unary minus binds tighter than the power in CoolSolve, so
  `Exp(-z1^2*Fo)` is read as `Exp((-z1)^2*Fo)`; `Fo` and `t` flip sign
  silently. This gap blocks the native file (`missing_features`).
- The one-term approximation itself is valid for `Fo` ≳ 0.2 (here
  `Fo` = 1.286); the hand-set `z1` = 1.047 differs from the root
  `z·tan(z) = Bi` ≈ 1.0554 by ~0.8 %, both as in the original.

## Related models

- `CSL-0340` *transient_conduction_plane_wall*: the same plane-wall system,
  there the **full separation-of-variables series** (10 eigenvalues searched
  automatically with arrays, temperature field at any `xbar`, comparison with
  the semi-infinite-wall solution); here the **one-term hand solution** with
  a fixed eigenvalue computing a cooling time. Same physics, different level
  of detail. (The back-link in `CSL-0340` is left to the maintainer: the task
  card forbids editing that model.)
- `CSL-0440` *blueberry_flash_freezer*: the lumped-capacitance counterpart
  (`Bi ≪ 1`, no internal gradient); this example has `Bi` = 1.86, where the
  internal gradients the one-term series describes matter.
