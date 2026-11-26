# Hydrodynamic entry length of a pipe flow

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0421`

Example 9.1 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021): water flows in a pipe of diameter
D = 2 inch at V_dot = 1.5 gal/min; the mean velocity, the Reynolds number and
the hydrodynamic entry length (the distance beyond which the velocity profile
is fully developed, estimated as x_fd_h = 0.063·Re·D) are computed with
constant water properties, as in the original.

| | |
|---|---|
| **Category** | Heat transfer › Internal convection |
| **Fluids** | water (constant properties, no property call) |
| **Size** | 10 equations (largest block: 1) |
| **Source** | EES example of F-Chart Software, `Case_Study/example_9.1.ees` |
| **Authors** | G.F. Nellis, S.A. Klein (textbook); EES file: F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement

As stated in the original: water flows in a 2-inch diameter pipe with a
volumetric flow rate of 1.5 gal/min (ρ = 998.2 kg/m³, μ = 1.002e-3 Pa-s).
Determine the Reynolds number and the hydrodynamic entry length.

## Niche

The library's nearest model, CSL-0087 (internal turbulent Nusselt-number
correlations, function library), computes heat-transfer coefficients for
developed turbulent flow. This model is the *textbook entry-length estimate*
of Example 9.1: a laminar-flow entry-length correlation at explicit
equation level, on the pipe geometry rather than on a Nusselt number. It adds
the simplest possible internal-convection sizing quantity (how long the
developing region is) to the category.

## Model

Inputs: `V_dot` volumetric flow rate [m^3/s], `D` pipe diameter [m],
`rho` density [kg/m^3], `mu` viscosity [Pa-s]. Outputs: `A_c` cross-sectional
area [m^2], `per` perimeter [m], `D_h` hydraulic diameter [m], `u_m` mean
velocity [m/s], `Re` Reynolds number, `x_fd_h` hydrodynamic entry length [m].

- The inputs keep the original `Convert` calls:
  `V_dot = 1.5 [gal/min]*Convert(gal/min, m^3/s)` and
  `D = 2 [inch]*Convert(inch, m)`; both evaluate in CoolSolve.
- Geometry and flow, as in the original: `A_c = pi*D^2/4`, `per = pi*D`,
  `D_h = 4*A_c/per` (= D for a circular pipe), `u_m = V_dot/A_c`,
  `Re = u_m*D_h*rho/mu`.
- Entry length, as in the original: `x_fd_h = 0.063*Re*D` (the laminar
  estimate given in the textbook).

## How to run

```bash
coolsolve ./hydrodynamic_entry_length.eescode
```

Explicit equations, no guesses needed (0 iterations), no `.initials`.

## Results

| Variable | Value | Unit |
|---|---:|---|
| `V_dot` | 9.463529E-05 | m^3/s |
| `D` | 0.0508 | m |
| `u_m` | 0.0466913 | m/s |
| `Re` | 2362.92 | — |
| `x_fd_h` | 7.56230 | m |

The flow is laminar (Re ≈ 2363) and the entry length is ≈ 149 diameters:
a hand recomputation of `Re` and `x_fd_h` (one-liner, same inputs) reproduces
the CoolSolve values.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7) -->

## Verification

Reference: the solution stored in the EES file of the `.eez` companion of the
example (from fchartsoftware.com, chapter 9; the zip was unpacked and the
inner `.EES` extracted with `tools/ees_extract.py`). `compare_solution.py
--ees-units` (all stored units already SI, nothing to convert):

> 10 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1

with `--all`, the maximum relative difference is **4.23e-09** (`V_dot`,
propagating to `u_m`, `Re`, `x_fd_h` at 4.2e-09; `A_c`, `per` at ~1e-10), from
the last stored digit of the EES values. The only-in-CoolSolve record is the
built-in constant `pi`. The binary unit system (`SI MASS RAD PA K J`) has no
effect here: the model contains no temperature and no trigonometric function,
so only the `$UnitSystem`/`$TabStops` directives were removed.

## Source and attribution

Example 9.1 of G.F. Nellis and S.A. Klein, *Introduction to Engineering Heat
Transfer*, Cambridge University Press, 2021. EES example file distributed by
F-Chart Software
(https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%209/example%209.1.eez).
Credit: (c) F-Chart Software. The binary `.eez` companion holds the stored
solution used as verification reference.

## Conversion log

- **2026-11-26 — import** (task card C-519, inventory row EEX-310):
  `ees_extract.py` on the `.EES` file extracted from `example_9.1.eez` (a zip
  containing `Example 9.1.EES`, EES 11.919). Unit system of the binary
  `SI MASS RAD PA K J`: no numeric conversion needed (no temperature, no
  trigonometry); the `$UnitSystem` and `$TabStops` directives were removed.
  The original `Convert(gal/min, m^3/s)` and `Convert(inch, m)` calls were
  **kept** (both evaluate in CoolSolve). Comments kept (English in the
  original); no equation changed.
- **Level**: equations 10 (< 50 → 0), largest block 1 (≤ 5 → 0), no
  functions/arrays (→ 0), no multi-zone (→ 0), no calibration/off-design (→ 0),
  explicit numerics (→ 0); score 0 → **level 1**.

## Limitations and CoolSolve gaps

- Constant water properties and the 0.063·Re·D laminar estimate, as in the
  original: valid for Re below the transition range, straight circular pipe.
- No CoolSolve gap blocks this model (`missing_features` empty).

## Related models

None (`related` empty). The nearest library model is CSL-0087 (turbulent
Nusselt-number correlations for internal flow, function library): a different
level of detail and physics (developed turbulent heat transfer, not the
laminar entry length).
