# Air heater entropy generation (duct heater)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0449`

An electric-resistance duct heater warms an air stream from 15 °C to 35 °C
(Klein & Nellis, *Thermodynamics*, Example 6.5-1). The heater power is
`i^2*R`; an energy balance gives the heat lost by the duct to the
surroundings, and two entropy balances split the total entropy generation
between the heater surface (heat transferred at `T_htr`) and the duct (heat
rejected to the surroundings at `T_sur`). A global entropy balance provides a
total check.

| | |
|---|---|
| **Category** | Fundamentals › Second law and exergy |
| **Fluids** | Air (ideal gas) |
| **Size** | 20 equations (largest block: 1) |
| **Source** | F-Chart Software EES examples (*Thermodynamics* 2011 companion files), [example 6.5-1](https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%206/example%206.5-1.eez) |
| **Authors** | S.A. Klein, G.F. Nellis |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` in `model.json`) |

## Problem statement

As in the original: air enters a duct at `V_dot_in = 0.27 m3/s`, `T_in = 15 °C`
and is heated to `T_out = 35 °C` by an electric resistance heater
(`i = 15 amp`, `R = 30 ohm`). The heater surface is at 46 °C and the
surroundings are at 15 °C. Determine the mass flow rate, the electrical power,
the heat loss from the duct and the entropy generated in the heater, in the
duct and in total.

## Model

- Specific volume, enthalpy and entropy of `Air` at the inlet and outlet
  states (`Volume`, `Enthalpy`, `Entropy` at `P = Po#` = 101325 Pa);
- mass flow `m_dot = V_dot_in/v_in`; electrical power `W_dot_htr = i^2*R`;
- energy balance of the duct: `m_dot*h_in + W_dot_htr = m_dot*h_out + Q_dot_duct`;
- entropy balance of the heater: `S_dot_gen_htr = Q_dot_htr/T_htr`;
- entropy balance of the duct (excluding the heater):
  `m_dot*s_in + Q_dot_htr/T_htr + S_dot_gen_duct = m_dot*s_out + Q_dot_duct/T_sur`;
- global entropy balance and its check: `S_dot_gen_total = S_dot_gen_duct + S_dot_gen_htr`.

**Temperatures.** `T_in` and `T_out` are in °C and are the values passed to
the `Volume`/`Enthalpy`/`Entropy` calls. `T_htr` and `T_sur` are in kelvin
(`ConvertTemp(C, K, 46)` = 319.15 K, `ConvertTemp(C, K, 15)` = 288.15 K) and
are used only in the `Q/T` terms of the entropy balances, which need absolute
temperatures. In the original (unit system in K) all four temperatures were
stored in kelvin.

## How to run

```
coolsolve air_heater_entropy_generation.eescode
```

No `.initials` needed (fully explicit sequential equations, largest block 1).

## Results

| Variable | EES (stored) | CoolSolve | Unit |
|---|---:|---:|---|
| `m_dot` | 0.330756 | 0.330754 | kg/s |
| `W_dot_htr` = `Q_dot_htr` | 6750 | 6750 | W |
| `Q_dot_duct` | 103.841 | 103.841 | W |
| `S_dot_gen_htr` | 21.14993 | 21.14993 | W/K |
| `S_dot_gen_duct` | 1.52552 | 1.51001 | W/K |
| `S_dot_gen_total` = `S_dot_gen_total_check` | 22.67545 | 22.65994 | W/K |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/  + one-line caption -->

## Verification

Compared with the solution stored in the EES file
(`tools/compare_solution.py`, plain and `--ees-units`, rtol=0.001):

- `T_in`, `T_out` agree once the EES kelvin values are converted (`--ees-units`);
  `T_htr`, `T_sur` agree in the plain comparison (kelvin on both sides).
- `h_in`, `h_out` and `s_in`, `s_out` differ by the known `Air` reference-state
  offset between EES and CoolProp (EES − CoolSolve: −126082.7 J/kg on `h`,
  +1814.5 J/kg-K on `s`, constant within 0.1 across the two states).
- The derived rates agree: `Q_dot_duct` 4.4e-08, `m_dot` 4.9e-06, `v_in`
  4.9e-06, `S_dot_gen_htr` exact; `S_dot_gen_duct` differs by **1.02e-02**
  (the relative difference of `Δs`, 6.9e-04, amplified by the small value of
  this variable); `S_dot_gen_total` 6.8e-04.

Maximum relative difference on the heat and entropy-generation rates:
**1.02e-02** (`S_dot_gen_duct`), caused by the slightly different `Air`
`cp(T)` data of EES and CoolProp (Δs 67.4669 vs 67.4204 J/kg-K).

## Source and attribution

Authors: S.A. Klein and G.F. Nellis, *Thermodynamics* (2011), Example 6.5-1;
EES example file distributed by F-Chart Software (fchart-mit collection,
`ees-examples-raw/Case_Study/example_6.5-1.eez`; the zip contains the binary
`Example 6.5-2.EES` whose equations are the Example 6.5-1 air-heating system,
as confirmed by its title comment and stored solution).

## Conversion log

- **2026-11-26 — import**: `tools/ees_extract.py` on the inner `.EES` of
  `example_6.5-1.eez` (EES X11.912, unit system `SI MASS RAD PA K J`, no
  tables). Unit conversion to SI-°C-Pa-J by hand: `T_in = 15` and
  `T_out = 35` [°C] written directly (original: `ConvertTemp(C,K,15 [C])`,
  `ConvertTemp(C,K,35 [C])`), fed to the property calls; `T_htr` and `T_sur`
  kept as kelvin via `ConvertTemp(C, K, 46)` / `ConvertTemp(C, K, 15)`, used
  only in the `Q/T` terms. `$UnitSystem` and `$TabStops` directives removed.
  On the last source line the comment was glued to the equation
  (`...Q_dot_duct/T_sur"entropy balance..."`): the equation is unchanged, the
  comment now follows a space. All other equations unchanged.
- **Level**: 20 equations (< 50) → 0; largest block 1 (≤ 5) → 0; no
  functions/arrays → 0; single component → 0; no calibration/off-design → 0;
  no tuned numerics → 0. Score 0 → level 1 (the inventory guess `2`
  adjusted; fully explicit textbook exercise).
- **Niche**: complements `CSL-0045` (steam-turbine exergy balance) in
  `fundamentals/second_law` with a *component-wise* entropy-generation split
  of a duct heater (heater vs duct vs total), on ideal-gas `Air`; it is not a
  variant of that model (different system and purpose).

## Limitations and CoolSolve gaps

None: the file uses only features supported by CoolSolve (`ConvertTemp`,
`Po#`, `Air` ideal-gas property calls).

## Related models

None (`related` is empty). The nearest library model, `CSL-0045` (steam
turbine exergy balance), shares only the second-law topic.
