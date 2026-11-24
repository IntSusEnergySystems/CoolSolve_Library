# Thermostatic expansion valve: bulb and diaphragm actuator

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0382`

Actuator model of a thermostatic expansion valve (TXV): a fixed charge of R22
fills the bulb (clamped at the evaporator outlet) and the head space above the
diaphragm. When the evaporator outlet warms above its nominal value, the
charge — confined to a fixed total volume — raises the bulb pressure and the
diaphragm moves against the spring, changing the valve opening. This is the
superheat-actuation principle of a TXV; the refrigerant flow through the valve
body is not modelled.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Refrigeration cycles |
| **Fluids** | R22 (bulb charge) |
| **Size** | 22 equations (largest block: 5) |
| **Source** | EES-Community/ees-examples, `Case_Study/example_2.4-1.ees` (commit 5c703d0): [example_2.4-1.ees](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_2.4-1.ees) |
| **Authors** | S. A. Klein and G. F. Nellis (F-Chart Software) — Example 2.4-1 of *Thermodynamics*, Cambridge University Press, 2011 |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see *Verification*) |

## Niche

The library has throttling models (e.g. `CSL-0345` *r134a_isenthalpic_throttle*,
the flow closure that a valve body implements, and the TXV *control factor* of
`CSL-0326` *cooling_ceiling_simplified*, a clipped 0–1 authority) but no model
of the TXV **actuator** itself: the bulb charge thermodynamics (fixed mass in a
fixed volume, pressure rising with the sensed temperature) and the
diaphragm/spring force balance that turns it into a valve displacement.

## Problem statement

As in the original (Example 2.4-1 of Klein & Nellis, *Thermodynamics*, 2011;
paraphrased): a thermostatic expansion valve has a bulb of 10 cm³ at the
evaporator outlet connected to a 2 cm³ head space above a diaphragm of 1 cm².
The bulb charge is R22. At the nominal state the bulb is at the nominal
evaporator-outlet temperature −2 °C, the head space at the evaporating
temperature −5 °C, and the bulb pressure is 700 kPa. The spring has a
constant of 7.2e4 N/m. When the evaporator outlet temperature rises to −1 °C
(the head space stays at the evaporating temperature −5 °C, so the −1 °C
outlet means 4 K of superheat), the charge pressure rises: find the bulb
pressure and the displacement of the diaphragm.

## Model

- Nominal charge: the masses in the bulb and the head space follow from the
  specific volumes at `(T, P_bulb_nom)` in each volume:
  `m = Vol_bulb/v_bulb_nom + Vol_head/v_head_nom` with `v = Volume(R22, T, P_bulb_nom)`.
  At 700 kPa the saturation temperature of R22 is 10.9 °C, so both volumes
  hold subcooled liquid.
- Operating state: the same total mass `m` fills the same volumes with the
  bulb now at the operating evaporator-outlet temperature and the head space
  still at `T_evap`; both specific volumes are evaluated at the unknown
  `P_bulb`, and `m = Vol_bulb/v_bulb + Vol_head/v_head` fixes `P_bulb`
  (the implicit block of 5 equations).
- Force balance on the diaphragm: `(P_bulb - P_bulb_nom)*A = K*DELTAx`.

| Inputs | Value | Outputs (default run) | Value |
|---|---|---|---|
| `Vol_bulb` / `Vol_head` | 10 / 2 cm³ | `T_sat` at `P_bulb_nom` | 10.9 °C |
| `T_evap` (head space) | −5 °C | `m` charge mass | 0.01549 kg |
| `T_evap_out_nom` | −2 °C | `P_bulb` | 1.4435 MPa |
| `P_bulb_nom` | 700 kPa | `DELTAx` | 1.033 mm |
| `T_evap_out_C` | −1 °C | `DELTAx_mm` | 1.033 mm |
| `A` / `K` | 1 cm² / 7.2e4 N/m | | |

The two definitions of `m` (nominal and operating mass balances) must both
hold: `P_bulb` adjusts so that the fixed charge fits the fixed volumes at the
new bulb temperature. Because the charge is liquid, a +1 K bulb warming needs
a large pressure rise — this is why the bulb senses superheat so strongly.

## How to run

```bash
coolsolve ./thermostatic_expansion_valve_bulb.eescode
```

The implicit block needs the five guesses shipped in
`thermostatic_expansion_valve_bulb.initials` (from the stored EES solution);
with CoolSolve default guesses the Newton iteration leaves the valid R22
region and fails. Sweep `T_evap_out_C` in the GUI (*Parametric* tab) for the
valve opening versus the evaporator outlet temperature.

## Results

Default run: `P_bulb` = 1.4435 MPa (EES: 1.4465 MPa), `DELTAx_mm` = 1.033 mm
(EES: 1.037 mm).

Valve opening versus evaporator outlet temperature (CoolSolve runs, changing
`T_evap_out_C`; zero displacement at the nominal state, ~1.03 mm per K):

| `T_evap_out_C` [°C] | `P_bulb` [MPa] | `DELTAx_mm` [mm] |
|---:|---:|---:|
| −2 (nominal) | 0.700 | 0.000 |
| −1.5 | 1.072 | 0.516 |
| −1 (default) | 1.444 | 1.033 |
| −0.5 | 1.815 | 1.549 |
| 0 | 2.187 | 2.066 |
| 1 | 2.931 | 3.099 |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric plot of
     DELTAx_mm versus T_evap_out_C (valve opening versus bulb temperature), figures/thermostatic_expansion_valve_bulb_sweep.png -->

## Verification

Compared with the stored solution of `ees-examples-raw/Case_Study/example_2.4-1.eez`
(the .eez of the source file) with `compare_solution.py --ees-units`:
**22 common variables, 3 differ (rtol=0.001)** — `P_bulb` by 2.08e-3 and
`DELTAx`/`DELTAx_mm` by 4.02e-3 (maximum). The three differences have one
cause: `P_bulb` is fixed by the compressed-liquid volume of R22, and the EES
and CoolProp R22 formulations differ by 0.21 % on it (within the ≤0.5 %
EES-vs-CoolProp property tolerance); the force balance turns it into a
difference of large numbers (`P_bulb - P_bulb_nom`), hence 0.40 % on
`DELTAx`. The other 19 variables (masses, volumes, temperatures) agree within
rtol=0.001. The three EES-only records are stale: `T` and `P` are not defined
by the equations of the file (leftovers of an older version), and `T_sat_C`
was dropped in the conversion (redundant in °C, see conversion log). A hand
check confirms the stored solution is self-consistent:
`DELTAx = (P_bulb - P_bulb_nom)*A/K = (1446505.216 - 700000)*1e-4/7.2e4 = 1.0368 mm` exactly.

## Source and attribution

Example 2.4-1 of **S. A. Klein and G. F. Nellis**, *Thermodynamics*,
Cambridge University Press, 2011, distributed as an EES example file by
F-Chart Software (EES X11.912) and mirrored under MIT by
EES-Community/ees-examples (commit 5c703d0). The stored solution was taken
from `ees-examples-raw/Case_Study/example_2.4-1.eez` of the same repository.
The book problem statement is paraphrased, not copied.

## Conversion log

- **2026-11-22 — import** (`tools/ees_extract.py` on the inner .EES of the
  .eez): unit system `SI MASS RAD PA K J` converted by hand to °C —
  `T_evap = -5`, `T_evap_out_nom = -2`, `T_evap_out = T_evap_out_C` (the
  `ConvertTemp(C,K,…)`/`ConvertTemp(K,C,…)` calls removed), `T_sat` now
  returned in °C and `T_sat_C` dropped as redundant (logged; absent from the
  comparison). All `Convert()` calls replaced by SI values with the original
  in a comment (10 cm³ → 1e-5 m³, 2 cm³ → 2e-6 m³, 700 kPa → 7e5 Pa,
  1 cm² → 1e-4 m², `DELTAx*Convert(m,mm)` → `DELTAx*1000`). `$TabStops`, the
  `{$ID$}`/`{$PX$}`/`{$ST$}` tags and the `$ShowWindow Plot` line (GUI, in the
  `$elseif` branch of `$ifnot ParametricTable`) were dropped; the
  `$ifnot ParametricTable … $endif` guard of the default input
  `T_evap_out_C = -1` kept (valid EES, supported by CoolSolve). Comments
  paraphrased in English. The unconverted extraction also runs in CoolSolve
  but reads the K temperatures as °C (CoolSolve warns) and gives
  `P_bulb = 701 kPa` instead of 1446 kPa — the conversion is mandatory.
- **Guesses**: `.initials` holds the five guesses of the implicit block
  (`P_bulb`, `v_bulb`, `v_head`, `m_bulb`, `m_head`) from the stored EES
  solution; with default guesses the block fails (see *How to run*).
- **Level**: score 0 (<50 equations) + 0 (largest block 5) + 0 (no
  functions/arrays) + 0 (single component) + 0 (no calibration/off-design) +
  1 (needs curated guesses) = 1 → level 1.

## Limitations and CoolSolve gaps

- No blocking CoolSolve gap (`missing_features` empty). No registered gap
  needed to be reported.
- The model is the actuator only: no refrigerant flow through the valve, no
  evaporator, and the head space stays at `T_evap` (the cross-charging and
  the external pressure equaliser of real TXVs are not modelled). The liquid
  charge makes `P_bulb` very sensitive to `T_evap_out`; the (T, P) volume
  calls assume the charge stays liquid.
- The sweep of `T_evap_out_C` is a numeric parametric study (GUI); CoolSolve
  parametric studies cannot sweep a string variable, which does not matter
  here (single fluid R22).

## Related models

- `CSL-0345` *r134a_isenthalpic_throttle*: the flow closure (isenthalpic
  throttle with kinetic energy) that the valve body of a TXV implements;
  this model is the actuator that sets its opening.
