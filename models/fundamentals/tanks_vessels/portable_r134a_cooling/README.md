# Portable cooling system: R134a charge versus ice

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0448`

A 2 L rigid tank holds a two-phase R134a charge (quality 0.05) initially at
20 °C. Heated, the pressure rises until the charge reaches 30 °C, where a
relief valve opens; the tank then contains only saturated vapour and the
excess mass has been vented as saturated vapour at 30 °C. The model computes
the two states, the vented mass, the heat input and the **cooling density**
(heat input per kg of initial charge), and compares it with the cooling
density of ice (latent heat of fusion): ≈ 49.4 against 92.7 W-hr/kg.

| | |
|---|---|
| **Category** | Fundamentals › Tanks and vessels |
| **Fluids** | R134a |
| **Size** | 23 equations, all explicit (largest block: 1) |
| **Source** | Example 4.3-1 of Klein & Nellis, *Thermodynamics* (EES example file distributed with the book) |
| **Authors** | S. A. Klein, G. F. Nellis (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified against the EES stored solution (see *Verification*) |

## Problem statement

*EXAMPLE 4.3-1: Portable Cooling System* (Klein & Nellis, *Thermodynamics*,
Cambridge University Press, 2011, section 4.3). A portable cooling system
uses a 2 liter rigid tank of R134a, initially a saturated mixture with
quality 0.05 at 20 °C, as its "cold source". The tank is heated; a relief
valve opens when the refrigerant reaches 30 °C and vents saturated vapour.
Determine the mass remaining in the tank at that point, the mass vented, the
heat needed, and compare the cooling density of the charge with that of an
equal mass of ice (latent heat of fusion 333.6 J/g).

## Model

Two states of a venting rigid tank, as in the original:

- **State 1 — two-phase charge at `T[1]` = 20 °C, quality `x[1]` = 0.05.**
  Pressure, specific volume and internal energy from the `(x, T)` pair
  (`Pressure(F$,x=x[1],T=T[1])`, …); mass `m[1] = Vol/v[1]`.
- **State 2 — saturated vapour at `T[2]` = 30 °C, quality `x[2]` = 1**
  ("tank is empty of liquid", as in the original). Saturation pressure and
  properties from `(T, x)`; mass `m[2] = Vol/v[2]`.
- **Mass balance** `0 = m_out + m[2] - m[1]`: the vented mass `m_out` leaves
  as saturated vapour at 30 °C (`h_out`).
- **Energy balance** on the tank contents:
  `Q_in = m_out*h_out + m[2]*u[2] - m[1]*u[1]`.
- **Cooling density** `CD = Q_in/m[1]`, compared with
  `Dh_fus_ice = 333.6 J/g` (`CD_ice_Whrpkg` = 92.67 W-hr/kg).

| Inputs | Value | Outputs (CoolSolve) | Value |
|---|---|---|---|
| `Vol` tank volume | 2 L | `P[1]` / `P[2]` pressure | 571.7 kPa / 770.2 kPa |
| `x_charge` initial quality | 0.05 | `m[1]` / `m[2]` mass in tank | 0.7767 kg / 0.0751 kg |
| `T_charge` initial temperature | 20 °C | `m_out` vented mass | 0.7016 kg |
| `T_rv` relief-valve temperature | 30 °C | `Q_in` heat input | 138.0 kJ |
| | | `CD` cooling density, R134a | 177.7 kJ/kg (49.4 W-hr/kg) |
| | | `CD_ice_Whrpkg` cooling density, ice | 92.67 W-hr/kg |

The ice comparison shows the vented R134a charge stores less than half the
cooling energy of the same mass of ice. The original file also contains a
commented-out vapour-compression comparison (battery energy density times a
COP of 3, 390 W-hr/kg); it is not reproduced in this model.

## How to run

```bash
coolsolve ./portable_r134a_cooling.eescode
```

No `coolsolve.conf` and no initial guesses are needed. Every equation has one unknown.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a parametric sweep
     of CD vs T_rv, figures/portable_r134a_cooling_sweep.png -->

## Verification

Compared with the **EES stored solution** extracted from the original `.eez`
(`reference/ees_variables.csv` of the work extraction, `X11.912` file) with
`tools/compare_solution.py --ees-units` (the stored temperatures are in
kelvin, the CoolSolve model returns °C):

> 22 common variables, 3 differ (rtol=0.001); only in EES: 4; only in
> CoolSolve: 1

The 3 flagged variables are `h_out`, `u[1]`, `u[2]`, which differ by exactly
the R134a **reference-state offset** between the property libraries
(CoolProp IIR minus EES ASHRAE ≈ +148.1 kJ/kg: 148 159, 148 146 and
148 155 J/kg, `docs/ees_import.md` §11). The offset cancels in the energy
balance (`m_out + m[2] - m[1] = 0`), so `Q_in` and `CD` are directly
comparable and agree. On the 19 directly comparable quantities the maximum
relative difference is **7.3e-4** (`m[2]`; the masses follow from the
saturation specific volumes, which differ slightly between EES and CoolProp),
within the 0.1 % real-fluid tolerance. The 4 variables only in EES
(`COP`, `ED_bat`, `CD_vc`, `CD_vc_Whrpkg`) belong to the commented-out
vapour-compression block, not imported.

## Niche

Closest library model: `CSL-0320` (R12 tank discharged through a nozzle with
heat supply). This model is a different system and purpose: a small sealed
charge vented through a **relief valve**, whose point is the comparison of
the cooling density with ice, on R134a with the stored textbook solution as
verification. The other tanks_vessels models are blowdowns, fillings or
closed-vessel processes without a cooling-density comparison.

## Source and attribution

Example 4.3-1 of **S. A. Klein and G. F. Nellis**, *Thermodynamics*, Cambridge
University Press, 2011 (EES example file distributed with the book). Source
mirror: `ees-examples` collection, `Case_Study/example_4.3-1.ees` (inventory
candidate `EEX-213`); the original distribution file is the `.eez` of
`https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%204/example%204.3-1.eez`,
cited in the file's first comment. The stored solution of the `.eez` served as
verification reference.

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py` on the `.EES` extracted
  from the `.eez` zip): unit system `SI MASS RAD PA K J` → SI-°C-Pa-J by
  hand (no trigonometric function in the file, so the RAD setting is
  inert). The `Convert(liter,m^3)`, `Convert(J/g,J/kg)` and
  `Convert(J/kg,W-hr/kg)` calls already give SI values and were kept, as
  were the R134a `Pressure`/`Volume`/`IntEnergy`/`Enthalpy` calls. The
  original `T_charge=ConvertTemp(C,K,20 [C])` and
  `T_rv=ConvertTemp(C,K,30 [C])` (kelvin, because the file runs in K) became
  `T_charge=20 [C]` and `T_rv=30 [C]`; the property calls receive those °C
  values directly and no 273.15 appears anywhere (no equation uses an
  absolute temperature — checked the balances: `0=m_out+m[2]-m[1]` and
  `Q_in=m_out*h_out+m[2]*u[2]-m[1]*u[1]`).
- **2026-11-26 — not imported**: the commented-out vapour-compression block
  (`COP`, `ED_bat`, `CD_vc`, `CD_vc_Whrpkg`), as instructed by the import
  card; the 4 variables only in EES belong to it. The bare `[-]` unit
  annotations of the original (qualities, COP) were dropped from the
  comments. Comments kept in English, standard header added, SI units added
  to the comments. No gap blocks the native file: it runs unchanged.
- **Level**: score of taxonomy.md §3: 23 equations → 0; largest block 1 → 0;
  no functions, constant-index arrays only → 0; single rigid vessel → 0; no
  calibration/off-design → 0; no curated guesses (solves bare) → 0.
  Score 0 → **level 1** (the inventory's level_guess was 2; lowered by 1: a
  two-state explicit textbook exercise).

## Limitations and CoolSolve gaps

- None blocking: the native file runs unchanged in CoolSolve.
- Physics: the model neglects the heat capacity of the tank wall, heat loss
  to the ambient and any liquid carry-over with the vented vapour, as in the
  original; the relief valve is assumed to open exactly at 30 °C.

## Related models

None (`related` is empty). See *Niche* for the nearest model, `CSL-0320`.
