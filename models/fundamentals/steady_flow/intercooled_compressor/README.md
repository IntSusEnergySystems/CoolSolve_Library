# Intercooled compression of air: compressor with aftercooler

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0455`

Air at ambient conditions (20 °C, 100 kPa) is compressed in **one stage** with an
isentropic efficiency of 0.74 to 1 MPa, then cooled back to the ambient
temperature in an **aftercooler** at constant pressure. The model computes the
compressor power, the aftercooler heat rate and the entropy generated in the
actual compressor and in the aftercooler. Textbook example 6.6-3 (a-d) of
Klein & Nellis, *Thermodynamics* (2011); the original file is titled
"Intercooled Compression" but models a single compressor plus aftercooler, not
a two-stage intercooling machine.

| | |
|---|---|
| **Category** | Fundamentals › Steady-flow processes |
| **Fluids** | Air (ideal gas) |
| **Size** | 26 equations (largest block: 1) |
| **Source** | EES-Community/ees-examples `Case_Study/example_6.6-3_a-d.ees` (see `model.json` for the URL and the original .eez) |
| **Authors** | S. A. Klein, G. F. Nellis (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see the `verification` field) |

## Problem statement

As in the original example 6.6-3 (a-d): given the ambient state, the discharge
pressure, the isentropic efficiency and the mass flow rate, determine the
compressor power, the aftercooler heat rate and the entropy generated in each
component.

## Model

One compression stage and one aftercooler, all states evaluated with the
ideal-gas `Air` property calls of EES (`Enthalpy`, `Entropy`, `Temperature`):

- state 1, ambient: `T[1] = T_amb`, `P[1] = P_atm`;
- reversible compression to `P[2] = P_out` at constant entropy (`s_s[2] = s[1]`),
  then the actual exit from the energy balance and the isentropic efficiency
  `W_dot_c = W_dot_s_c/eta_c`;
- aftercooler to `T[3] = T_amb` at `P[3] = P[2]`: heat rate
  `Q_dot = m_dot*(h[2]-h[3])` and entropy balance
  `m_dot*s[2] + S_dot_gen_ac = Q_dot/T_amb[K] + m_dot*s[3]`
  (the heat is rejected at the absolute ambient temperature).

Since the air leaves the aftercooler at the inlet state (`h[3] = h[1]`), the
aftercooler heat rate equals the compressor power.

Inputs: `T_amb`, `P_atm`, `P_out`, `eta_c`, `m_dot`. Outputs: `W_dot_c`, `Q_dot`,
`S_dot_gen_c`, `S_dot_gen_ac` and the states 1–3 (`T`, `P`, `h`, `s`).

## How to run

```
coolsolve ./intercooled_compressor.eescode
```

The file solves from a zero start (19 iterations). No `coolsolve.conf`, no variant.

## Results

| Quantity | EES (stored) | CoolSolve |
|---|---:|---:|
| Reversible exit temperature `T_s[2]` | 288.57 °C | 288.28 °C |
| Compressor exit temperature `T[2]` | 379.94 °C | 379.54 °C |
| Isentropic power `W_dot_s_c` [W] | 136 863 | 136 709 |
| Compressor power `W_dot_c` [W] | 184 950 | 184 742 |
| Aftercooler heat rate `Q_dot` [W] | 184 950 | 184 742 |
| Entropy generation, compressor `S_dot_gen_c` [W/K] | 79.28 | 79.25 |
| Entropy generation, aftercooler `S_dot_gen_ac` [W/K] | 221.15 | 220.47 |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/  + one-line caption -->

## Verification

Reference: the solution stored in the original `.eez` file (25 variables;
temperatures stored in kelvin, converted with
`compare_solution.py intercooled_compressor.sol reference/ees_variables.csv --ees-units`).
Maximum relative difference on the powers, the heat rate and the pressures:
**1.12e-03** (pressures exact). The absolute enthalpies and entropies differ by
the reference-state offsets documented in CoolSolve `docs/ees_import.md` §11
for `Air` (CoolSolve − EES = +126 kJ/kg on `h`; EES − CoolSolve = +1815 J/kg-K
on `s`) and are excluded from the maximum. The remaining deviations —
`S_dot_gen_ac` 3.07e-03, `T[2]`/`T_s[2]` 1.03e-03 — propagate the small EES vs
CoolProp property differences, within the ≤ 0.5 % property tolerance. The
energy and entropy balances of the solution were checked by hand
(`W_dot_c = Q_dot`, `S_dot_gen_c = m_dot*(s[2]-s[1])`,
`S_dot_gen_ac = Q_dot/T0 - m_dot*(s[2]-s[3])`).

## Source and attribution

S. A. Klein and G. F. Nellis, *Thermodynamics*, Cambridge University Press,
2011, Example 6.6-3 (a-d). Plain-text mirror distributed under MIT by
EES-Community/ees-examples (`Case_Study/example_6.6-3_a-d.ees`, commit 5c703d0);
the original distribution file is the `.eez` of
<https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%206/example%206.6-3(a-d).eez>,
whose stored solution is the verification reference. Source referenced as
`Case_Study/example_6.6-3_a-d.ees` of the `ees_examples` collection
(`sources/ees_examples/inventory.csv`, row EEX-253); no source file is kept in
the library.

## Conversion log

- **2026-11-26 — import**: extracted from the `.eez` (zip; the inner `.EES`,
  EES 11.912) with `ees_extract.py`; 25 numeric variables with stored solution,
  no tables. Unit system `SI MASS RAD PA K J` converted by hand to
  SI-°C-Pa-J: `T_amb = 20` (°C; the original wrote
  `T_amb=ConvertTemp(C,K,20[C])` in kelvin); the aftercooler entropy balance
  keeps its division by the absolute temperature,
  `Q_dot/ConvertTemp(C,K,20)`; no kelvin value is passed to `Enthalpy`,
  `Entropy` or `Temperature` (temperatures are °C everywhere else). Pressures
  kept as in the original through `Convert(kPa,Pa)` and `Convert(MPa,Pa)`
  (1e5 Pa and 1e6 Pa). `F$='Air'` and the `Air` property calls unchanged.
- **2026-11-26 — formatting**: the last line of the original glues the closing
  quote to the equation (`…m_dot*s[3]"entropy balance on aftercooler"`); the
  comment now follows a space. No equation changed.
- **2026-11-26 — kept as in the original**: `P_out` is defined (1 MPa) but used
  by no equation; kept for faithfulness (it documents the discharge pressure,
  which `P[2]` repeats).
- **2026-11-26 — guesses**: the file solves from a zero start in 19 iterations.
  No `.initials` file is kept.
- **Level**: equations 26 (<50) → 0; largest block 1 → 0; no functions/arrays → 0;
  two components in series, not multi-zone → 0; no off-design/semi-empirical
  physics → 0; no curated guesses needed → 0. Score 0 → **level 1**.

## Limitations and CoolSolve gaps

None: the file runs in CoolSolve as imported (no `missing_features`).

## Niche

Nearest library model: `CSL-0010` (`two_stage_steam_compressor_intercooling`,
steam, two stages with intercooling). This model adds the single-stage case on
ideal-gas air with an isentropic efficiency, an aftercooler and a
component-wise entropy-generation audit; it is not linked in `model.json`
(`related` empty, per the import card).

## Related models

None linked (`related` = []).
