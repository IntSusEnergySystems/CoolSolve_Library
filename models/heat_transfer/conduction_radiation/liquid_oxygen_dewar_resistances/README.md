# Liquid-oxygen Dewar: spherical resistance network

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0367`

Steady one-dimensional heat leak into a spherical liquid-oxygen (LOx) Dewar:
the heat crosses inner convection, inner metal liner conduction, a contact
resistance, the insulation, a second contact resistance, the outer metal liner
and finally outer convection **in parallel with a linearised radiation
resistance** to the surroundings. The model closes the loop on the outer
surface temperature (the radiation resistance depends on it), reports the
heat leak and converts it into a LOx boil-off rate through the latent heat of
oxygen at the tank pressure.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | Oxygen (real fluid, only for the added latent heat) |
| **Size** | 29 equations (largest block: 4) |
| **Source** | Nellis & Klein, *Heat Transfer with Software Tools*, Cambridge University Press, 2009, example 1.2-1 ([EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.2-1_liquid_oxygen_dewar.ees)) |
| **Authors** | G. F. Nellis and S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-NAME-PRIME`, `CS-GAP-LINE-CONTINUATION`; the runnable variant is verified (see *Verification*) |

## Problem statement

(Paraphrase of example 1.2-1 of the textbook.) A spherical Dewar holds
liquid oxygen at 25 psia (172 369 Pa) and 95.6 K (−177.55 °C). The inner
metal liner has an inner radius of 10 cm and a wall thickness of 2.5 mm; the
insulation layer is 1 cm thick, with an area-specific contact resistance of
3·10⁻³ K·m²/W at each liner–insulation interface. The liquid sees a
convection coefficient of 150 W/m²-K, the outer surface a convection
coefficient of 6 W/m²-K towards air at 20 °C, and the outer liner has an
emissivity of 0.7. The insulation conductivity is 330 µW/(cm·K), the liner
conductivity 15 W/m-K. Estimate the heat leak into the Dewar.

## Model

All resistances are the spherical-shell forms of the original file
(conduction `R = (1/r₁ − 1/r₂)/(4πk)`, convection and contact
`R = 1/(4πr²·h)` and `R_c/(4πr²)`), assembled as a series chain up to the
outer liner, with the outer convection and the radiation in parallel:

- `R_rad = 1/(4π·r_mlo_out²·σ·ε·(T_s,out² + T_∞²)·(T_s,out + T_∞))` is the
  linearisation of `σ·ε·A·(T_s,out⁴ − T_∞⁴)`; it depends on the unknown
  surface temperature, so `R_rad → R_total → q_dot → T_s_out` closes a small
  algebraic loop (block of 4).
- `q_dot = (T_∞ − T_LOx)/R_total`, then `T_s_out = T_LOx + q_dot·R_series`.
- Added by the library model (2 equations, the original file stops at the
  heat leak): `h_fg = h(Oxygen, p_LOx, 1) − h(Oxygen, p_LOx, 0)` and
  `m_dot_boil = q_dot/h_fg`.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| p_LOx / T_LOx | 172 369 Pa / −177.55 °C | q_dot (heat leak) | 69.4345 W |
| r_mli_in / th_m | 0.1 m / 0.0025 m | T_s_out (outer surface) | −25.6149 °C |
| th_ins_cm (shipped case) | 1 cm | R_total | 2.84513 K/W |
| h_in / h_out | 150 / 6 W/m²-K | R_rad / R_conv_out | 1.90459 / 1.00287 K/W |
| k_ins / k_m | 0.033 / 15 W/m-K | R_cond_ins (insulation) | 2.09122 K/W (73.5 % of R_total) |
| e / T_infinity | 0.7 / 20 °C | h_fg / m_dot_boil | 207.53 kJ/kg / 3.3458·10⁻⁴ kg/s (1.2045 kg/h) |

The insulation dominates the chain (2.09 of 2.85 K/W); the two liners and the
two contacts together add only 0.044 K/W (inner convection 0.053 K/W), and
the outer convection–radiation pair adds 0.657 K/W.

## How to run

The native file `liquid_oxygen_dewar_resistances.eescode` keeps the original
EES text (`R``_c` names, `&` line continuation); CoolSolve cannot parse it
(two registered gaps, see *Limitations and CoolSolve gaps*). Run the runnable
variant instead:

```bash
coolsolve ./liquid_oxygen_dewar_resistances_coolsolve.eescode
```

`.initials` carries the Variable Information records of the EES file
(temperatures converted to °C); without them the variant still converges
(8 instead of 5 iterations). The variant is regression-tested as
`CSL-0367:coolsolve` against its `.sol` baseline.

## Results

Shipped case (1 cm insulation): heat leak 69.4345 W, outer surface
−25.6149 °C, boil-off 3.3458·10⁻⁴ kg/s (1.2045 kg/h). The stored EES records
of these outputs are stale (see *Verification*); the values above are the
self-consistent solution of the file's own equations.

The original wraps `th_ins_cm` in `$ifnot ParametricTable`, i.e. it is meant
to be swept; the shipped case keeps `th_ins_cm = 1 cm`. CoolSolve runs of the
variant over 0.5–10 cm give:

| th_ins [cm] | 0.5 | 1 | 2 | 4 | 6 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| q_dot [W] | 101.29 | 69.43 | 44.21 | 27.90 | 21.78 | 16.61 |
| T_s_out [°C] | −56.70 | −25.61 | −3.60 | 9.21 | 13.55 | 16.83 |

The heat leak falls with insulation thickness but flattens: the outer
convection–radiation pair (0.66 K/W) and the fixed contact/liner resistances
set a floor, and the outer surface warms towards the air temperature.

![Heat leak and outer surface temperature vs insulation thickness](figures/liquid_oxygen_dewar_resistances_heat_leak_vs_thickness.png)

Heat leak and outer surface temperature of the Dewar vs insulation thickness
(separate CoolSolve runs of the variant; dotted line: shipped case, 1 cm).

## Verification

The verification concerns the **runnable variant** (the native file does not
parse in CoolSolve). Reference: the solution stored in the binary example
`ees-examples-raw/Case_Study/example_1.2-1_liquid_oxygen_dewar.eez`, extracted
with `tools/ees_extract.py` (EES X11.908, 26 records, warning "stored solution
may be STALE").

1. **Full stored CSV** (`compare_solution.py liquid_oxygen_dewar_resistances_coolsolve.sol
   reference/ees_variables.csv --ees-units`): *"26 common variables, 4 differ
   (rtol=0.001); only in EES: 0; only in CoolSolve: 5"*. The four differences
   are stale stored records, not model errors: `q_dot` (rel. diff 6.34e-01,
   flagged *suspect stored value*) and `T_s_out` (6.75e-01, flagged suspect)
   by the extractor's own check; `R_total` (2.68e-01) is provably not the sum
   of its stored parts (stored 3.887133138 K/W against 2.968636027 K/W built
   from the stored `R_rad`, `R_conv_out` and series terms, and
   (293.15 − 95.6)/3.887133138 = 50.82 W ≠ the stored 25.41 W); `R_rad`
   (4.59e-01) follows that stale `T_s_out` (it sits within 0.002 K of the
   commented guess `(T_LOx+T_infinity)/2` = 194.375 K). The five
   only-in-CoolSolve variables are `R_c` (renamed `R``_c`, no stored record),
   the added `h_fg` and `m_dot_boil`, and the built-ins `pi`, `sigma#`.
2. **Trusted subset** (every record consistent with the file's explicit
   equations: the 12 inputs including `r_mli_in`, the seven resistances
   `R_conv_in`, `R_cond_mli`, `R_c_ins_mli`, `R_cond_ins`, `R_c_ins_mlo`,
   `R_cond_mlo`, `R_conv_out` and the three remaining radii `r_ins_in`,
   `r_ins_out`, `r_mlo_out`): *"22 common variables, 0 differ (rtol=0.001);
   only in EES: 0; only in CoolSolve: 9"*.
3. **Independent hand solution**: fixed-point iteration of the same equations
   in Python (guess `T_s_out = (T_LOx+T_∞)/2`) gives q_dot = 69.43454689436 W
   and T_s_out = −25.6149317007 °C against 69.43454689435 W and
   −25.6149317007 °C in CoolSolve — 1.4e-13 relative.
4. **Energy balance**: 45.4845 W by outer convection + 23.9500 W by radiation
   = 69.4345 W = q_dot (3.8e-13).
5. **Saturation check**: `temperature(Oxygen, P=p_LOx, x=0)` = −177.5541 °C,
   i.e. the given LOx state is on the saturation line at 172 369 Pa (0.0041 K
   from T_LOx), so the latent heat 207.53 kJ/kg is taken at the right state.

## Source and attribution

Example 1.2-1 of **G. F. Nellis and S. A. Klein**, *Heat Transfer with
Software Tools*, Cambridge University Press, 2009, distributed as an EES
example by F-Chart Software. The plain-text mirror of the file is published
under MIT by [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.2-1_liquid_oxygen_dewar.ees)
(commit 5c703d0, file `Case_Study/example_1.2-1_liquid_oxygen_dewar.ees`, the
inventory candidate `EEX-372`); the binary `.eez` with the stored solution is
`ees-examples-raw/Case_Study/example_1.2-1_liquid_oxygen_dewar.eez` of the
same repository (licence tag `{$ID$ … S.A. Klein, F-Chart Software}`: licence
holder, not authorship). The textbook problem statement is paraphrased, not
quoted.

## Conversion log

- **2026-11-21 — import** (`tools/ees_extract.py` on the `.eez`): EES X11.908,
  unit system `SI MASS RAD PA K J`, no lookup or parametric tables, two
  warnings (unit system; stored solution may be STALE on `q_dot`, `T_s_out`).
- **2026-11-21 — unit conversion by hand** to SI-°C-Pa-J: `p_LOx`
  25 psia·Convert(psia,Pa) → 172369 Pa; `T_LOx` 95.6 K → −177.55 °C;
  `T_infinity` ConvertTemp(C,K,20[C]) → 20 °C; `r_mli_in` 10 cm → 0.1 m;
  `th_m` 2.5 mm → 0.0025 m; `th_ins` = th_ins_cm·Convert(cm,m) → ·0.01;
  `k_ins` 330 microW/(cm-K) → 0.033 W/(m-K); the radiation resistance now
  adds 273.15 to the two °C temperatures (σ·T⁴ needs absolute K). All
  `Convert`/`ConvertTemp` calls removed, `$UnitSystem` deleted, the original
  values kept in the comments. The RAD setting is irrelevant (no trigonometry).
  Display-only `$Tabstops` removed (the file has no Diagram-window,
  animation or `$ShowWindow` lines); `{$ID$}`, `{$PX$}`, `{$ST$}` tags removed
  by the extractor.
- **2026-11-21 — curation**: comments kept (already English); the `[-]` unit
  annotation of `e=0.7` dropped (library rule); the commented guess
  `{T_s_out=(T_LOx+T_infinity)/2}` kept as in the original.
  `$ifnot ParametricTable` kept (CoolSolve takes the branch, i.e. the shipped
  `th_ins_cm = 1 cm`).
- **2026-11-21 — addition**: two post-processing equations, `h_fg` (oxygen
  latent heat at `p_LOx`, CoolSolve/CoolProp real fluid `Oxygen`) and
  `m_dot_boil = q_dot/h_fg`; the original file ends at the heat leak. No
  original equation is changed.
- **2026-11-21 — native file blocked** by two registered gaps (minimal
  reproducers in the gap register): `CS-GAP-NAME-PRIME` (*"Invalid variable
  name 'R``_c': the character '`' is not allowed in a name"*, on the input and
  its two uses) and `CS-GAP-LINE-CONTINUATION` (*"Invalid variable name
  'R_cond_mlo+&': the character '+' is not allowed in a name"* on the line
  ending with `&`, *"Could not parse line"* on the continuation line).
- **2026-11-21 — runnable variant** `liquid_oxygen_dewar_resistances_coolsolve.eescode`:
  two changes forced by the gaps, physics and variable roles unchanged (valid
  EES, no CoolSolve-only syntax): `R``_c` → `R_c` (`CS-GAP-NAME-PRIME`) and
  the `&`-continued `R_total` written on one line
  (`CS-GAP-LINE-CONTINUATION`). Solved with CoolSolve 0.5.0: SUCCESS
  (5 iterations, all 29 equations satisfied).
- **Level**: 29 equations → 0; largest block 4 → 0; no functions/arrays → 0;
  no multi-zone/discretised structure → 0; no semi-empirical or off-design
  physics → 0; converges from default guesses → 0. Score 0 → **level 1**.

## Niche

`CSL-0106` *conduction_resistances_and_shapes* is a function library: plane,
cylindrical and shape-factor resistances given one by one, with no assembled
network, no radiation and no fluid. The other conduction models of the
category are discretised (`CSL-0341` 2-D plate, `CSL-0340` transient wall) or
carry heat generation (`CSL-0348` fuel element, same textbook, also blocked by
the same two gaps). This model adds what none of them has: an **assembled
cryogenic Dewar chain** — spherical liner/insulation resistances *plus*
area-specific contact resistances at both interfaces, a linearised radiation
resistance in parallel with the outer convection closed on the unknown
surface temperature, and the conversion of the heat leak into a **LOx
boil-off rate** from the oxygen latent heat at tank pressure — together with
the insulation-thickness sweep that the original's `$ifnot ParametricTable`
hook anticipates.

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME`: the name `R``_c` of the contact resistance (backtick)
  is a parse error in CoolSolve; the native file keeps the EES name, the
  variant renames it `R_c`.
- `CS-GAP-LINE-CONTINUATION`: the `&` at the end of the `R_total` equation
  does not parse; the variant writes the equation on one line.
- Steady state, constant properties, one-dimensional spherical geometry, grey
  diffuse radiation linearised about `(T_s,out²+T_∞²)(T_s,out+T_∞)` — as in
  the original. The boil-off rate is the latent-heat conversion of the heat
  leak (no sensible cooling of the cold mass, no pressure rise in the tank).
- The EES stored records of `q_dot`, `T_s_out`, `R_rad` and `R_total` are
  stale (see *Verification*); `.initials` still uses them as starting guesses.

## Related models

- `CSL-0106` *conduction_resistances_and_shapes*: the conduction-resistance
  library whose closed-form relations (cylindrical wall, shape factors) are
  the building blocks this Dewar chain assembles in spherical form.
- `CSL-0348` *fuel_element_sphere* (prose only): same textbook chapter, same
  spherical `1/r` conduction form and the same two CoolSolve gaps that force
  a `_coolsolve` variant; there the physics is internal heat generation and a
  50-node discretisation, here a resistance network with contact, radiation
  and a cryogenic boil-off output.
