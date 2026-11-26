# Laser machining surface power (aluminium, 0.1 ms pulse)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0404`

Textbook example: a laser pulse machines an aluminium surface by melting it. The model computes the
power density the laser must supply so that the surface just reaches the melting temperature at the
end of a 0.1 ms pulse, using the transient-conduction solution for a semi-infinite solid with a
fixed surface heat flux: the thermal penetration depth is L = 2·sqrt(alpha·t) and the surface rise
is q·L/(2·k), whence q = k·(T_melt − T_ini)/L.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | – |
| **Size** | 7 equations (largest block: 1) |
| **Source** | [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_6.3.ees), Example 6.3 of *Introduction to Engineering Heat Transfer* (2021) |
| **Authors** | G. F. Nellis, S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see verification field) |

## Problem statement

EXAMPLE 6.3: Laser Machining Process. A laser must melt the surface of an aluminium workpiece
during a pulse of 0.1 ms; the surface is initially at 20 °C and aluminium melts at 630 °C
(k = 235 W/m-K, alpha = 96.6e-6 m²/s). What power density must the laser provide?

## Model

Semi-infinite solid with a constant surface heat flux q, pulse duration t_laser. The thermal
penetration depth and the surface heat flux are, as in the original:

- L = 2·sqrt(alpha·t_laser) — thermal penetration depth [m]
- q = k·(T_melt − T_ini)/(2·sqrt(alpha·t_laser)) — laser power density at melting [W/m²]

Inputs: T_ini = 20 °C, t_laser = 0.1e-3 s, T_melt = 630 °C, k = 235 W/m-K, alpha = 96.6e-6 m²/s.
Outputs: L, q. All equations are explicit; no guesses are needed.

## How to run

```bash
coolsolve models/heat_transfer/conduction_radiation/laser_machining_surface/laser_machining_surface.eescode
```

No `.initials` (fully explicit system), no `coolsolve.conf`, no variants.

## Results

| Variable | Value | Unit |
|---|---:|---|
| L | 1.9657e-4 | m |
| q | 7.2925e8 | W/m² |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![Parametric sweep](figures/laser_machining_surface_<type>.png)  + one-line caption -->

## Verification

Compared with the EES solution stored in the binary `.eez` companion of the source file
(`example_6.3.eez`, EES 11.917, extracted with `ees_extract.py`; inner `Example 6.3.EES`):

```
7 common variables, 0 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 0
Only in EES reference: c
```

All 7 common variables agree (`compare_solution.py --ees-units`; the stored temperature values are
tagged °C in the source, so no unit conversion applies). `c = 400 J/kg-K` exists only in the stored
records of the original file, not in its equations; it was dropped. The stored values match the
hand calculation (q = 235·610/(2·sqrt(9.66e-9)) = 7.2925453e8 W/m²) exactly.

## Source and attribution

Example 6.3 of G. F. Nellis and S. A. Klein, *Introduction to Engineering Heat Transfer*,
Cambridge University Press, 2021. EES example © F-Chart Software, MIT licence, distributed in
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples) (commit 5c703d0,
file `Case_Study/example_6.3.ees`; original download page in the file header:
https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%206/example%206.3.eez).

## Conversion log

- **2026-11-25 — import**: `ees_extract.py` on the inner `Example 6.3.EES` of the `.eez` zip
  (EES 11.917, 8 stored variables, no tables, `sqrt` built-in only). Comments kept in English,
  standard header added, equations unchanged.
- **2026-11-25 — unit system**: the file is saved with `$UnitSystem SI MASS RAD PA K J` but tags
  its temperatures `[C]` (T_ini = 20, T_melt = 630, as stored in °C in the EES records). They are
  kept as °C (20 °C, 630 °C): the model uses temperatures only through the difference
  T_melt − T_ini (610 K ≡ 610 °C), and L involves no temperature, so the results are unchanged.
  No `CONVERT` call needed; no `[K]`→°C rewriting of values. The `$UnitSystem` and `$Tabstops`
  directives were removed (CoolSolve has a single unit system).
- **Level**: equations 7 (0), largest block 1 (0), structure none (0), physics none (0),
  numerics none (0) → score 0 → level 1.

## Limitations and CoolSolve gaps

Physical: the semi-infinite, constant-flux approximation holds for pulses short enough that the
thermal penetration depth stays small against the workpiece dimensions (L ≈ 0.2 mm here).
No CoolSolve gap affects the model.

## Related models

None yet (`related` is empty).
