# Flat plate with an unheated starting length in a high-Prandtl oil

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0441`

Nellis & Klein, *Introduction to Engineering Heat Transfer* (2021), Example
8.4: a flat plate of total length L = 0.2 m whose first L_uh = 0.1 m is
unheated, in a stream of Therminol 66 (a high-Prandtl oil, Pr = 1239) with
constant properties given as inputs. The laminar flat-plate correlation is
**corrected for the unheated starting length**, giving the average Nusselt
number `Nusselt_bar_L`, the average heat-transfer coefficient `h_bar` and
the total heat rate `q_dot` of the heated section.

| | |
|---|---|
| **Category** | Heat transfer › External convection |
| **Fluids** | – (constant-property inputs, no fluid call) |
| **Size** | 18 equations (largest block: 1, all explicit) |
| **Source** | EES example library of F-Chart Software — plain-text mirror [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_8.4.ees) (MIT); inventory row `EEX-300` |
| **Authors** | G. F. Nellis, S. A. Klein — the examples are © F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — **verified** against the EES stored solution (see *Verification*) |

## Problem statement

Example 8.4 of the book: a plate of total length L = 0.2 m and width
W = 0.1 m is heated over its last L − L_uh = 0.1 m only (T_s = 15 °C); the
first L_uh = 0.1 m is unheated. Therminol 66 flows at
u_infinity = 3.2 m/s with ρ = 1004 kg/m³, μ = 0.09235 Pa-s,
k = 0.1174 W/m-K, Pr = 1239. The free-stream temperature is
T_infinity = 60 °C. Compute the average Nusselt number, the average
heat-transfer coefficient and the total heat transfer rate.

**Niche.** The library holds neighbouring flat-plate models that are *not*
this one: `CSL-0435` *flat_plate_boundary_layer* (Example 7.3, the integral
boundary-layer solution) and `CSL-0436` *laminar_plate_average* (Example 7.5,
local and average coefficients of a fully heated plate). This model is the
**unheated-starting-length correction** `Nusselt_bar_L_uh0 · L ·
(1 − (L_uh/L)^(3/4))^(2/3) / (L − L_uh)` applied to the heated section —
a different physics situation, absent from the library plate correlations at
triage (`CSL-0101` *external_forced_convection_over_a_flat_plate* is the
closest library model). `related` is left empty (no direct coupling).

## Model

The twelve inputs are the geometry, the temperatures, the properties of
Therminol 66 and the two closing-line parameters; the equations are all
explicit:

| Equation | Meaning |
|---|---|
| `Re=rho*u_infinity*L/mu` | Reynolds number (based on the total length L, as in the original) |
| `Nusselt_bar_L_uh0=0.6774*Pr^(1/3)*Re^(1/2)/(1+(0.0468/Pr)^(2/3))^(1/4)` | average Nusselt number for the heated section without unheated length (as in the original) |
| `Nusselt_bar_L=Nusselt_bar_L_uh0*L*(1-(L_uh/L)^(3/4))^(2/3)/(L-L_uh)` | average Nusselt number with the unheated-starting-length correction (as in the original) |
| `h_bar=Nusselt_bar_L*k/L` | average heat-transfer coefficient [W/m^2-K] |
| `q_dot=h_bar*W*(L-L_uh)*(T_infinity-T_s)` | total heat transfer rate of the heated section [W] |
| `p=2`, `Lr=L_uh/L`, `Nu_ratio=(1-(Lr)^((p+1)/(p+2)))^(p/(p+1))/(1-Lr)` | the same correction alone, `Nusselt_bar_L/Nusselt_bar_L_uh0`; `p=2` is the laminar layer (`Lr=0.5` typed in the original) |

The temperatures are entered in °C and only their **difference**
T_infinity − T_s = 45 K enters the equations, so a °C transcription is exact.

## How to run

```bash
coolsolve ./unheated_starting_length.eescode
```

No guess file is needed (all equations are explicit; the solver reports
`System square: Yes`, 18 blocks of 1, SUCCESS in 0 iterations). The committed
`.sol` baseline protects the model against regression.

## Results

Run of `unheated_starting_length.eescode` (CoolSolve 0.5.0):

| Quantity | Value | Unit |
|---|---:|---|
| Re | 6 957.88 | – |
| Nusselt_bar_L_uh0 | 606.716 | – |
| Nusselt_bar_L | 664.663 | – |
| h_bar | 390.157 | W/m^2-K |
| q_dot | 175.571 | W |
| Nu_ratio | 1.0955 | – |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric plot,
     e.g. q_dot vs L_uh from the CoolSolve GUI *Parametric* tab,
     figures/unheated_starting_length_qdot.png -->

## Verification

1. **Against the EES stored solution** of the binary `Example 8.4.EES`
   extracted from the `.eez` zip (`ees-examples-raw/Case_Study/example_8.4.eez`;
   18 variables decoded by `tools/ees_extract.py`), with
   `compare_solution.py --ees-units`:

   ```
   18 common variables, 0 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 0
   ```

   The largest relative difference over the 18 common variables is
   **1.57e-10** (on `Nu_ratio`) — the equations are explicit, so exact
   agreement is expected; the residual difference is the 10-digit rounding
   of the stored values.

   The one EES-only variable, `Nusselt` = 15 154.295, is a leftover
   Variable-Information record: no equation of the example defines or uses
   it (an older version of the file computed a local Nusselt number).

2. **Hand recomputation of the explicit equations**: Re = 1004·3.2·0.2/0.09235
   = 6 957.8776, Nusselt_bar_L_uh0 = 0.6774·1239^(1/3)·6957.8776^0.5 /
   (1+(0.0468/1239)^(2/3))^(1/4) = 606.7156, Nusselt_bar_L =
   606.7156·0.2·(1−0.5^0.75)^(2/3)/0.1 = 664.6635, h_bar = 664.6635·0.1174/0.2
   = 390.1575 W/m²-K, q_dot = 390.1575·0.1·0.1·45 = 175.5709 W, Nu_ratio =
   (1−0.5^(3/4))^(2/3)/0.5 = 1.0955107 — all identical to the CoolSolve run.

## Source and attribution

Example 8.4 of **Nellis, G. F. and Klein, S. A., *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021**, published as an EES
example by F-Chart Software (© F-Chart Software; the licence stamp of the
binary file names S. A. Klein). The plain-text mirror is published under the
MIT licence by the EES-Community project:
<https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_8.4.ees>.
The binary original distributed with the book is the `.eez` (zip) of the same
repository (`ees-examples-raw/Case_Study/example_8.4.eez`); it holds the
stored solution used as verification reference. Published under the MIT
licence of the library.

## Conversion log

- **2026-11-26 — import**: `tools/ees_extract.py` on the `.EES` file
  extracted from the `.eez` zip (inner file
  `D:\EES_stuff\Examples\Heat Transfer (2021)\Chapter 8\Example 8.4.EES`),
  EES X11.918, plain-text equations window, 30 lines, 19 stored variables,
  no lookup or parametric table. Tags removed:
  `{$ID$ #0002: For developmental use by S.A. Klein, F-Chart Software Klein}`,
  `{$PX$144}`, `{$ST$ON}`.
- **2026-11-26 — units**: the file declares `$UnitSystem SI MASS RAD PA K J`,
  but every length and property is already SI and the two temperatures are
  entered with explicit `[C]` annotations (T_s = 15 °C, T_infinity = 60 °C);
  only their **difference** (45 K) enters the equations, so no 273.15 offset
  applies. The transcription in CoolSolve's °C system is exact — no
  `CONVERT` call; the `$UnitSystem` and `$TabStops` directives were deleted
  (the RAD setting concerns no trigonometric call). The `[-]` unit
  annotation of Pr was dropped.
- **2026-11-26 — comments**: the source comments are English and were kept
  (the typo "nujmber" corrected); the three closing lines `p`, `Lr`,
  `Nu_ratio` carry no comment in the original and were left unchanged; SI
  units were added to each trailing comment.
- **Level**: 0 (equations 18 < 50 → 0; largest block 1 ≤ 5 → 0; no function
  and no array → 0; no multi-zone → 0; no calibration/off-design → 0; no
  curated guesses → 0) → **level 1**.
- **2026-12-27 — correction** (CoolSolve 0.6.0@1611a8a): `Lr = L_uh/L` instead of
  the typed 0.5, so `Nu_ratio` follows the two lengths; the comment of
  `T_s` says that the plate is cooled here, not heated. Same results at
  the shipped point.
- **2026-12-27 — dashboard** `dashboards/main.html`: the velocity and thermal boundary layers over the plate, the local heat-transfer coefficient and the effect of the unheated length. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- None. The native file runs in CoolSolve as it stands; no registered gap
  applies.
- The properties of Therminol 66 are hard-coded constants (as in the
  original): the model is valid for the state point of the example only, and
  no fluid property call is made.
- The correlation applies to the laminar regime (Re = 6 958 here, as in the
  original example).

## Related models

- `CSL-0435` *flat_plate_boundary_layer*: Example 7.3 of the same book — the
  integral boundary-layer solution, not this correction.
- `CSL-0436` *laminar_plate_average*: Example 7.5 of the same book — local
  and average coefficients of a fully heated plate (no unheated length).
- `CSL-0101` *external_forced_convection_over_a_flat_plate*: function library
  of flat-plate forced-convection correlations (closest library model noted
  at triage).

None of them is linked in `model.json` `related` (no direct coupling); this
model is the standalone Example 8.4.
