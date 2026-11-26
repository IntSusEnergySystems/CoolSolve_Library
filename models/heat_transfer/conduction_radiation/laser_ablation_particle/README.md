# Laser ablation of a particle (lumped, Gaussian pulse)

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⏱️ **Dynamic** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0461`

A small particle (radius 7 µm, ρ = 80 kg/m³, c = 1500 J/kg-K) loses heat by
convection (h = 60 000 W/m²-K) to an ambient at 20 °C and receives a Gaussian
laser pulse (peak power 0.2 W, duration 0.5 µs, centred at 3 µs). Its lumped
temperature is stepped explicitly over 201 time steps of 0.1 µs (20 µs total):
it heats to a peak of 1161 °C during the pulse and relaxes towards the ambient
afterwards. This is example 5.4 of Nellis & Klein, *Introduction to Engineering
Heat Transfer* (2021), used there to size the laser pulse for surface ablation.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | – (solid particle) |
| **Size** | 417 equations (largest block: 1) |
| **Source** | [EES example 5.4](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_5.4.ees) (Nellis & Klein ITHT-2021, F-Chart Software) |
| **Authors** | G. F. Nellis, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — blocked by `CS-GAP-LINE-CONTINUATION`, `CS-BUG-UNARY-POW`; runnable variant verified |

## Problem statement

As in the original (Nellis & Klein 2021, example 5.4): a laser pulse heats a
small particle; determine whether the particle reaches the ablation
temperature. The lumped-capacitance approximation is assumed; the commented
block of the original checks the Biot number for the radiation/conduction
extensions and, with its values, gives Bi = R_cond_int/R_conv = 1082.7/27067.2
= 0.04, justifying lumped behaviour.

## Model

Energy balance of the particle, integrated by explicit time stepping over
`N = 201` nodes of `DELTAt = t_sim/(N-1)`:

- `tau_lumped = rho*c*Vol/(h_bar*A_s)` — lumped time constant (4.667 µs);
- `time[j] = (j-1)*t_sim/(N-1)` — time grid;
- `T[1] = T_infinity` — initial condition;
- `T[j+1] = T[j] + ((T_infinity - T[j+1])/tau_lumped
  + q_dot_max*Exp(-(time[j+1]-time_p)^2/(2*time_d^2))/(rho*c*Vol))*DELTAt`
  — explicit step: convection relaxation plus the Gaussian pulse source.

Inputs: `rho`, `c`, `k`, `r_p`, `T_infinity`, `h_bar`, `q_dot_max`, `time_p`,
`time_d`, `t_sim`, `N`. Outputs: `time[1..201]`, `T[1..201]`, `A_s`, `Vol`,
`tau_lumped`. The commented block at the end of the file (convection,
radiation and conduction resistances, Biot number) is kept as in the original.

## How to run

The native file `laser_ablation_particle.eescode` does not parse in CoolSolve
(the EES line continuation `&` of the update equation,
`CS-GAP-LINE-CONTINUATION`). The runnable variant
`laser_ablation_particle_coolsolve.eescode` solves in about a second:

```bash
coolsolve ./laser_ablation_particle_coolsolve.eescode
```

The file solves from a zero start (661 iterations). `$ShowWindow Plot`
(kept as in the original) gives an *unknown directive* warning that can be
ignored.

## Results (variant, °C)

| Quantity | Value |
|---|---|
| `tau_lumped` | 4.667 µs |
| Peak temperature `T[39]` at `time[39]` = 3.8 µs | 1161.42 °C (1434.57 K) |
| Final temperature `T[201]` at 20 µs | 58.94 °C |
| Peak heating rate `q_dot_max/(rho*c*Vol)` | 1.16e9 K/s |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![Particle temperature history](figures/laser_ablation_particle_trajectory.png)  + one-line caption -->

## Verification

The variant was compared with the EES stored solution of the `.eez` companion
(`ees-examples-raw/Case_Study/example_5.4.eez`), whose temperatures are stored
in **kelvin**; the model computes in °C, so
`compare_solution.py … --ees-units` is the temperature comparison:

- `--ees-units`: **417 common variables, 0 differ (rtol=0.001)**. The highest
  temperature `T[39]` agrees to 7.75e-12 (1161.42 °C). The last temperature
  `T[201]` agrees to 3.58e-10 (58.94 °C). The largest relative difference on
  any temperature is 2.3e-9 on `T[14]`, near the 20 °C start.
- without `--ees-units`: 202 variables differ — every `T[i]` by the K → °C
  offset of 273.15, as expected.
- Only in EES: the 8 variables of the commented radiation block (stored by an
  earlier uncommented run) and `j` (stored value `inf`, stale); only in
  CoolSolve: `pi`.
- Plausibility: pulse energy `q_dot_max*time_d*sqrt(2*pi)` = 2.51e-7 J over
  `rho*c*Vol` = 1.72e-10 J/K gives an adiabatic rise of 1454 K; the computed
  peak rise is 1141 K, the difference being the convection losses — consistent.

## Source and attribution

Example 5.4 of G. F. Nellis and S. A. Klein, *Introduction to Engineering Heat
Transfer*, Cambridge University Press, 2021; EES example file © F-Chart
Software, distributed under MIT by EES-Community/ees-examples (commit 5c703d0).
Source: `ees_examples` collection, `Case_Study/example_5.4.ees`; the stored
solution comes from `ees-examples-raw/Case_Study/example_5.4.eez`.

## Conversion log

- **2026-11-26 — import** (`ees_extract.py` on the inner `.EES` of the `.eez`,
  EES X11.917): unit system `SI MASS RAD PA K J` converted by hand to
  SI-°C-Pa-J — the only change is the temperatures: the original computes in K
  (`T_infinity = ConvertTemp(C,K,20 [C])`), but the temperature appears only as
  an initial value and inside a difference, so `T_infinity = 20 [C]` and
  `T[1] = T_infinity` give the same profile shifted by −273.15; no
  `ConvertTemp` needed. `Convert(micron,m)` is unknown to CoolSolve and is
  written `Convert(um,m)` (equivalent EES unit name; no new gap registered).
  `DELTat`/`Deltat` normalised to `DELTAt` in both places (EES is
  case-insensitive, CoolSolve is not). The `[-]` annotation of `N` dropped.
  Comments kept as in the original; `{$ID$}`, `{$PX$}`, `{$ST$}` tags removed.
- **2026-11-26 — variant** (`laser_ablation_particle_coolsolve.eescode`): two
  changes forced by CoolSolve, physics unchanged: the line-continued update
  equation (trailing `&`) joined onto one line (`CS-GAP-LINE-CONTINUATION`),
  and the Gaussian argument `-(x)^2` written `-((x)^2)` because CoolSolve
  evaluates `-x^2` as `(-x)^2` (`CS-BUG-UNARY-POW`). Valid EES, no
  CoolSolve-only syntax. `$TabStops`/`$ShowWindow` kept. The variant solves
  from a zero start, so no `.initials` file is kept.
- **Level**: equations 417 → 2; largest block 1 → 0; `DUPLICATE`/arrays → 1;
  multi-zone/discretised → 0; dynamics → 1; no curated guesses → 0. Score 4
  → level 2: a textbook
  exercise on a single lumped balance whose length comes only from the 201
  explicit time steps (taxonomy.md §3 allowance).

## Limitations and CoolSolve gaps

- `CS-GAP-LINE-CONTINUATION` — the EES trailing `&` that continues the update
  equation over two lines does not parse (*Could not parse line*); already
  registered (`CSL-0348`, `CSL-0353`).
- `CS-BUG-UNARY-POW` — CoolSolve evaluates `-(x)^2` as `(-x)^2`: the Gaussian
  exponent would be positive and the model silently blows up (the equation is
  the same in the native file); already registered (`CSL-0338`, `CSL-0340`).

## Related models

CSL-0343 (`lumped_capacitance_cooling`): the same lumped relaxation towards an
ambient, solved there as a steady exponential decay; this model adds the
explicit time stepping and the pulsed heat source. (`related` in `model.json`
stays empty per the import card.)
