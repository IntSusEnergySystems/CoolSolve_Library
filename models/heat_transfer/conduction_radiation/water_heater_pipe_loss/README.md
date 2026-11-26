# Water-heater pipe loss during a shower

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0424`

Convection and radiation heat losses of a hot-water pipe over the duration of a
shower: the pipe (0.5 inch diameter, 20 ft long, surface at 54.4 °C) loses heat
to ambient air at 20 °C with h = 6.8 W/m²-K and ε = 0.62, and the total lost
energy is compared with the 22 000 Btu of hot water used by the shower. This is
the shower pipe-loss exercise of example 1.2, not the radiation-flux catalogue
`CSL-0107`.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (given constant properties) |
| **Size** | 14 equations, all explicit (largest block: 1) |
| **Source** | EES-Community/ees-examples (F-Chart Software), `Case_Study/example_1.2.ees` |
| **Authors** | G. F. Nellis, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified (see *Verification*) |

## Problem statement

Example 1.2 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021): the hot-water pipe feeding a shower is
0.5 inch in diameter, 20 ft long and at 130 °F; the ambient air and
surroundings are at 68 °F. The convection coefficient is 6.8 W/m²-K and the
pipe emissivity is 0.62. The shower lasts 10 min and uses 22 000 Btu of hot
water. Determine the heat-loss rate of the pipe and the total energy lost
during the shower.

## Model

- exposed surface area `A_s = pi*D*L`;
- convection rate `q_dot_conv = h_bar*A_s*(T_s-T_infinity)`;
- radiation rate `q_dot_rad = sigma#*A_s*e*((T_s+273.15)^4-(T_sur+273.15)^4)`
  with `T_sur = T_infinity` (large surroundings);
- total loss rate `q_dot_loss = q_dot_conv+q_dot_rad`;
- lost energy `Q_loss = q_dot_loss*time`.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `D` pipe diameter | 0.0127 m (0.5 inch) | `A_s` surface area of tube | 0.24322 m² |
| `L` pipe length | 6.096 m (20 ft) | `q_dot_conv` convection rate | 56.967 W |
| `T_s` surface temperature | 54.444 °C (130 °F) | `q_dot_rad` radiation rate | 35.332 W |
| `T_infinity` ambient temperature | 20 °C (68 °F) | `q_dot_loss` total loss rate | 92.299 W |
| `h_bar` heat-transfer coefficient | 6.8 W/m²-K | `Q_loss` lost energy | 55 379 J |
| `e` emissivity | 0.62 | | |
| `Q` shower energy | 23 211 229 J (22 000 Btu) | | |
| `time` shower duration | 600 s (10 min) | | |

## How to run

Open `water_heater_pipe_loss.eescode` in the CoolSolve GUI and press *Solve*,
or from a terminal:

```bash
coolsolve ./water_heater_pipe_loss.eescode
```

All equations are explicit: no guesses (`.initials`) are needed and the solve
is immediate.

## Results

`q_dot_loss` = 92.30 W (62 % convection, 38 % radiation) and
`Q_loss` = 55 379 J = 52.5 Btu over the 10-min shower, about 0.24 % of the
22 000 Btu (23 211 kJ) of hot water used: the pipe loss is negligible against
the shower consumption.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric sweep plot,
     e.g. Q_loss vs time or vs h_bar, figures/water_heater_pipe_loss_<type>.png -->

## Verification

Compared with the solution stored in `Example 1.2.EES`, extracted from the
`.eez` companion, using `tools/compare_solution.py --ees-units`:

> 14 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 2

The 2 extra CoolSolve variables are the built-in constants `pi` and `sigma#`,
listed in the `.sol` but absent from the EES reference. Largest relative
difference 2.5e-07 on `q_dot_rad`; all inputs match exactly
(`D` = 0.0127 m, `L` = 6.096 m, `Q` = 2.32112e7 J, `time` = 600 s).

## Source and attribution

Example 1.2 of **G. F. Nellis and S. A. Klein**, *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021, distributed as an EES
example by F-Chart Software. Source file: the plain-text mirror of
EES-Community/ees-examples (commit 5c703d0, MIT licence)
`https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.2.ees`,
whose first comment cites the original distribution
`https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%201/example%201.2.eez`
(candidate `EEX-373` of the library inventory). The `.eez` companion stores
the solution used as the verification reference.

## Conversion log

- **2026-11-26 — import**: the `.eez` companion of the plain-text source was
  downloaded from fchartsoftware.com, unzipped (`Example 1.2.EES`) and decoded
  with `ees_extract.py` (EES 11.917, 14 variables, no table). Unit system of
  the original `SI K Pa J mass rad`: temperatures were converted by hand from
  K (F) to °C — `T_s = (130-32)*5/9` (130 °F) and
  `T_infinity = (68-32)*5/9` (68 °F), `T_sur = T_infinity`; the
  `ConvertTemp(F,K,…)` calls were replaced by these values and the
  convection difference is unchanged (temperature difference). The radiation
  fourth powers use `(T+273.15)`. The other inputs are already SI as written
  (`Convert(inch,m)`, `Convert(ft,m)`, `Convert(Btu,J)`, `Convert(min,s)`
  kept). EES built-in constant `pi#` is not read by CoolSolve v0.5.0 and was
  written `pi` (same value, no equation changed); `sigma#` is read and kept.
  The `$UnitSystem` and `$TabStops` lines were dropped; comments paraphrased
  in English, standard header added. Equations otherwise unchanged.
- **Level**: 14 equations (< 50 → 0), largest block 1 (≤ 5 → 0), no
  function/array/multi-zone structure (0), no calibration/off-design (0), no
  numerical difficulty (0): score 0 → level 1.

## Limitations and CoolSolve gaps

None: the model is plain explicit algebra and runs as converted. The heat
loss is a steady one-node external balance with a constant h and large
isothermal surroundings; the pipe temperature, h and the shower duration are
given constants, as in the original.

## Related models

None listed (`related` is empty).
