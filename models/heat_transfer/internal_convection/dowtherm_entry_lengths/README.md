# Entry lengths of Dowtherm A in a tube

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0425`

Example 9.4 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021): Dowtherm A flows in a tube of diameter
D = 15 mm at m_dot = 0.04 kg/s. The mean velocity, the Reynolds number and
both entry lengths — the hydrodynamic entry length
x_fd_h = 0.063·Re·D and the thermal entry length x_fd_t = 0.063·Re·Pr·D —
are computed with constant fluid properties, as in the original.

| | |
|---|---|
| **Category** | Heat transfer › Internal convection |
| **Fluids** | Dowtherm A (constant properties, no property call) |
| **Size** | 12 equations (largest block: 1) |
| **Source** | EES example of F-Chart Software, `Case_Study/example_9.4.ees` |
| **Authors** | G.F. Nellis, S.A. Klein (textbook); EES file: F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement

As stated in the original: Dowtherm A (ρ = 1056 kg/m³, k = 0.1379 W/m-K,
μ = 4.316e-3 Pa-s, Pr = 49.66) flows in a 0.015 m diameter tube with a mass
flow rate of 0.04 kg/s over a length L = 12 m. Determine the Reynolds number,
the hydrodynamic entry length and the thermal entry length.

## Niche

The library's nearest models are CSL-0421 (hydrodynamic entry length of
water in a pipe, Example 9.1) and CSL-0087 (internal turbulent Nusselt-number
correlations, function library). This model is the *thermal* counterpart of
CSL-0421: the same textbook entry-length estimate, extended by the thermal
entry length x_fd_t = 0.063·Re·Pr·D on the fluid of Example 9.4
(Pr = 49.66), so that both entry lengths are compared
(x_fd_t = Pr·x_fd_h = 36.9 m versus 0.74 m). It adds the thermal entry
length — absent from CSL-0421 — and the Dowtherm A properties to the
category.

## Model

Inputs: `rho` density [kg/m^3], `k` conductivity [W/m-K], `mu` viscosity
[Pa-s], `Pr` Prandtl number, `D` tube diameter [m], `m_dot` mass flow rate
[kg/s], `L` length [m]. Outputs: `A` cross-sectional area [m^2], `u_m` mean
velocity [m/s], `Re` Reynolds number, `x_fd_h` hydrodynamic entry length [m],
`x_fd_t` thermal entry length [m].

- Geometry and flow, as in the original: `A = pi*D^2/4`,
  `u_m = m_dot/(rho*A)`, `Re = u_m*rho*D/mu`.
- Entry lengths, as in the original: `x_fd_h = 0.063*Re*D` and
  `x_fd_t = 0.063*Re*Pr*D` (the laminar estimates given in the textbook).
- All inputs are already SI in the original: no `Convert` call, no
  `$UnitSystem` conversion, no property function — `rho`, `k`, `mu` and `Pr`
  stay the given constants. `k` and `L` are given inputs that no equation
  consumes, exactly as in the original.

## How to run

```bash
coolsolve ./dowtherm_entry_lengths.eescode
```

Explicit equations, no guesses needed (0 iterations), no `.initials`.

## Results

| Variable | Value | Unit |
|---|---:|---|
| `u_m` | 0.214350 | m/s |
| `Re` | 786.679 | — |
| `x_fd_h` | 0.743411 | m |
| `x_fd_t` | 36.9178 | m |

The flow is laminar (Re ≈ 787) and the hydrodynamic entry length is ≈ 50
diameters. The thermal entry length (36.9 m) is longer than the tube
(L = 12 m), so the thermal profile does not develop fully over the tube
length; a hand recomputation of `Re`, `x_fd_h` and `x_fd_t` (one-liner, same
inputs) reproduces the stored and the CoolSolve values.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7) -->

## Verification

Reference: the solution stored in the EES file of the `.eez` companion of the
example (from fchartsoftware.com, chapter 9; the zip was unpacked and the
inner `.EES` extracted with `tools/ees_extract.py`). `compare_solution.py
--ees-units` (all stored units already SI, nothing to convert):

> 12 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1

with `--all`, the maximum relative difference is **2.01e-10** (`A`,
propagating to `u_m` at 2.9e-11, `Re` at 8.9e-13 and the entry lengths at
≤ 8.5e-11), from the last stored digit of the EES values. The
only-in-CoolSolve record is the built-in constant `pi`. The stored values
were cross-checked by hand (they are not stale): Re = 786.6787425,
x_fd_h = 0.7434114117 m, x_fd_t = 36.9178107 m. The binary unit system
(`SI MASS RAD PA K J`) has no effect here: the model contains no temperature
and no trigonometric function, so only the `$UnitSystem`/`$TabStops`
directives were removed.

## Source and attribution

Example 9.4 of G.F. Nellis and S.A. Klein, *Introduction to Engineering Heat
Transfer*, Cambridge University Press, 2021. EES example file distributed by
F-Chart Software
(https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%209/example%209.4.eez).
Credit: (c) F-Chart Software. The binary `.eez` companion holds the stored
solution used as verification reference.

## Conversion log

- **2026-11-26 — import** (task card C-519, inventory row EEX-323):
  `ees_extract.py` on the `.EES` file extracted from `example_9.4.eez` (a zip
  containing `Example 9.4.EES`, EES 11.919). Unit system of the binary
  `SI MASS RAD PA K J`: no numeric conversion needed (no temperature, no
  trigonometry, all inputs already SI); the `$UnitSystem` and `$TabStops`
  directives were removed. No `Convert` call and no property function in the
  original: none added, the constants kept as written. `[-]` of the Prandtl
  number was written as the dimensionless comment instead. Comments kept
  (English in the original); no equation changed.
- **Level**: equations 12 (< 50 → 0), largest block 1 (≤ 5 → 0), no
  functions/arrays (→ 0), no multi-zone (→ 0), no calibration/off-design (→ 0),
  explicit numerics (→ 0); score 0 → **level 1**.

## Limitations and CoolSolve gaps

- Constant Dowtherm A properties and the 0.063·Re / 0.063·Re·Pr laminar
  estimates, as in the original: valid below the transition range, straight
  circular pipe; the thermal entry length is the textbook correlation value,
  not a solution of the energy equation.
- No CoolSolve gap blocks this model (`missing_features` empty).

## Related models

None (`related` empty). The nearest library models are CSL-0421
(hydrodynamic entry length of water, Example 9.1 — same estimate without the
thermal entry length) and CSL-0087 (turbulent Nusselt-number correlations for
internal flow, function library — a different level of detail and physics).
