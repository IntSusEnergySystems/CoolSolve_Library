# Rupture of a helium Dewar

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0447`

A 100 L Dewar initially holds 80 L of liquid helium, the rest being saturated
helium vapour at 1 atm. Heated slowly (0.25 W), the closed rigid vessel stays at
constant total volume and the pressure rises until the 150 psi rupture pressure
is reached. The model computes the initial quality and state, the state at
rupture (supercritical), the heat added and the time to rupture (≈ 5.35 days).

| | |
|---|---|
| **Category** | Fundamentals › Tanks and vessels |
| **Fluids** | Helium |
| **Size** | 22 equations, all explicit (largest block: 1) |
| **Source** | Example 3.4-1 of Klein & Nellis, *Thermodynamics* (EES example file distributed with the book) |
| **Authors** | S. A. Klein, G. F. Nellis (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified against the EES stored solution (see *Verification*) |

## Problem statement

*EXAMPLE 3.4-1: Rupture of a Helium Dewar* (Klein & Nellis, *Thermodynamics*,
Cambridge University Press, 2011, section 3.4). A 100 L Dewar initially contains
80 L of liquid helium in equilibrium with saturated vapour at 1 atm. The Dewar
is exposed to a heat rate of 0.25 W. Determine the initial quality, the
temperature of the helium when the tank reaches its rupture pressure of
150 psi, and the time until rupture.

## Model

Two states of a fixed helium charge in a rigid vessel, as in the original:

- **State 1 — saturated mixture at `P[1]` = 1 atm.** Liquid and vapour masses
  from the specific volumes `v_f[1]`, `v_g[1]` (`Volume(Helium, x=…, P=P[1])`)
  and the liquid volume; quality `x[1] = m_g[1]/m[1]`; internal energy and
  temperature from `(P, x)`.
- **State 2 — at the rupture pressure `P[2]` = 150 psi.** Mass balance
  `m[2] = m[1]`, constant volume `v[2] = Vol/m[2]` (= `v[1]`); internal energy
  and temperature from the `(P, v)` pair. The state is supercritical:
  `P[2]` = 1.034 MPa exceeds the helium critical pressure of 0.228 MPa
  (`P_CRIT(Helium)`), at `T[2]` = 7.62 K, just above `T_CRIT` = 5.20 K.
- **Energy balance** on the fixed charge: `Q = m[2]*u[2] - m[1]*u[1]`, and
  `Q = Q_dot*time_rupture` gives the time to rupture.

| Inputs | Value | Outputs (CoolSolve) | Value |
|---|---|---|---|
| `Vol` Dewar volume | 100 L | `m[1]` helium charge | 10.312 kg |
| `Vol_f_1_liter` initial liquid volume | 80 L | `x[1]` initial quality | 0.03278 |
| `P[1]` initial pressure | 1 atm | `T[1]` initial temperature | 4.22 K (−268.93 °C) |
| `P[2]` rupture pressure | 150 psi | `T[2]` temperature at rupture | 7.62 K (−265.53 °C) |
| `Q_dot` heat rate | 0.25 W | `Q` heat to rupture | 115.5 kJ |
| | | `time_rupture` | 461 955 s (5.35 days) |

## How to run

```bash
coolsolve ./helium_dewar_rupture.eescode
```

No guess file is needed (all equations are explicit). The original file keeps
its `$ifnot ParametricTable` block: CoolSolve always keeps the default branch
(`Vol_f_1_liter = 80`); the `$ShowWindow Plot` of the other branch is ignored,
as in a plain EES run without a parametric table.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a parametric sweep
     of time_rupture vs Vol_f_1_liter, figures/helium_dewar_rupture_sweep.png -->

## Verification

Compared with the **EES stored solution** extracted from the original `.eez`
(`reference/ees_variables.csv` of the work extraction, `X11.912` file) with
`tools/compare_solution.py`:

- **Plain comparison**: 22 common variables; all agree except `T[1]`, `T[2]`,
  which are stored in **kelvin** (original unit system SI-K) while the
  CoolSolve model returns °C — the kelvin-vs-°C conversion described in
  `docs/ees_import.md` §6.3.
- **`--ees-units`** (converts the kelvin temperatures of the reference to °C):
  `T[1]` agrees to 2.3e-6 and `T[2]` to 3.7e-5. The pressures agree. The
  saturated-liquid volume differs by 2.6e-3, so the helium mass is 10.312 kg
  against a stored 10.337 kg. The internal energies differ by 1.2e-2 and
  2.1e-2, and `Q` and `time_rupture` by 2.2e-2 (115.5 kJ and 4.62e5 s against
  118.1 kJ and 4.72e5 s). That is the helium formulation near the critical
  point. On the stored properties the energy balance closes: `m*(u[2]-u[1])`
  reproduces the stored `Q`.

## Niche

Closest library model: `CSL-0230` (rigid 50 L vessel, water, heat *removed* at
constant volume). This model adds the same constant-volume principle on helium,
heated from a two-phase fill to a **supercritical** state, with `(P, x)` and
`(P, v)` property calls, and the textbook stored solution of the `.eez` as
verification reference. The other tanks_vessels models are ideal-gas blowdowns,
fillings or two-phase vapourisations that never cross the critical point.

## Source and attribution

Example 3.4-1 of **S. A. Klein and G. F. Nellis**, *Thermodynamics*, Cambridge
University Press, 2011 (EES example file distributed with the book). Source
mirror: `ees-examples` collection, `Case_Study/example_3.4-1.ees` (inventory
candidate `EEX-198`); the original distribution file is the `.eez` of
`https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%203/example%203.4-1.eez`,
cited in the file's first comment. The stored solution of the `.eez` served as
verification reference.

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py` on the `.EES` extracted from
  the `.eez` zip): unit system `SI MASS RAD PA K J` → SI-°C-Pa-J by hand. The
  `Convert(liter,m^3)`, `Convert(atm,Pa)` and `Convert(psi,Pa)` calls already
  give SI values and were kept, as were the `Helium` `Volume`/`IntEnergy`/
  `Temperature` calls. Property temperatures now return °C instead of K; no
  equation uses an absolute temperature, so nothing else changes (checked:
  energy balance `Q = m*(u2-u1)`, `Q = Q_dot*time_rupture`).
- **2026-11-26 — case fix**: the original writes `v[2]=vol/m[2]` with lower-case
  `vol`; the volume variable is `Vol` → written `v[2]=Vol/m[2]` (CoolSolve
  names are case-sensitive).
- **2026-11-26 — kept as in the original**: the `$ifnot ParametricTable`
  default (`Vol_f_1_liter = 80 [liter]`); the bare `$elseif` (a `$else` in the
  EES help) with the inert `$ShowWindow Plot` in the removed branch. Comments
  translated/kept in English, standard header added, SI units added to the
  comments. No gap blocks the native file: it runs unchanged.
- **Level**: score of taxonomy.md §3: 22 equations → 0; largest block 1 → 0;
  no functions/arrays → 0; single rigid vessel → 0; no calibration/off-design →
  0; no curated guesses (solves bare) → 0. Score 0 → **level 1** (the
  inventory's level_guess was 2; lowered by 1: a two-state explicit textbook
  exercise).

## Limitations and CoolSolve gaps

- None blocking: the native file runs unchanged in CoolSolve.
- Physics: the model assumes the Dewar fails exactly at 150 psi and neglects
  the heat capacity of the vessel and any venting before rupture, as in the
  original.

## Related models

None (`related` is empty). See *Niche* for the nearest model, `CSL-0230`.
