# Radiation shield between an object and an enclosure

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0453`

Example 10.5-1 of Nellis & Klein, *Heat Transfer* (2009): a small object
(package) at 10 K radiates to a large black enclosure at 300 K. The exchange
is modelled as a radiation network of surface resistances
`(1-ε)/(ε·A)` and geometrical resistances `1/(A·F)`. Part a: the object
alone. Part b: a spherical radiation shield (same emissivity on both
surfaces) is inserted between object and enclosure, adding three resistances
in series. The `Part$` string variable selects the branch (`'a'` default,
`'b'`); the inactive `$IF` branch is skipped.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none |
| **Size** | 14 equations (largest block: 1) |
| **Source** | EES example of Nellis & Klein, *Heat Transfer* ch. 10, Example 10.5-1 (F-Chart Software); inventory row `EEX-130` of `sources/ees_examples/inventory.csv` |
| **Authors** | G.F. Nellis, S.A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — **verified** against the EES stored solution (13 common variables, 0 differ, rtol=0.001) |

## Problem statement

Example 10.5-1: determine the radiative heat transfer rate to a 0.3 m
diameter electronics package at 10 K (emissivity 0.3) centred in a black
enclosure at 300 K, (a) directly and (b) when a 0.5 m diameter spherical
radiation shield with emissivity 0.17 on both surfaces is placed around it.

## Model

Radiation network between black-body emissive powers `E_b = sigma#*T^4`:

- **Part a** (default): surface resistance of the object
  `R_s_p = (1-e_p)/(e_p*A_p)` in series with the geometrical resistance
  `R_enc_p = 1/(A_p*F_p_enc)`, view factor `F_p_enc = 1`.
- **Part b**: object surface resistance, geometrical resistance
  object → shield inner surface (`F_p_si = 1`), shield inner surface
  resistance `R_s_si`, shield outer surface resistance `R_s_so = R_s_si`
  (same area and emissivity), geometrical resistance shield outer surface →
  enclosure (`F_so_enc = 1`): five resistances in series.

`T_enc` and `T_p` are absolute temperatures in kelvin, used directly in
`sigma#*T^4`; all other quantities are SI (m, W, W/m^2).

| Input | Value | Meaning |
|---|---|---|
| `T_enc` | 300 K | enclosure temperature (absolute) |
| `T_p` | 10 K | object temperature (absolute) |
| `D_p` | 0.3 m | object diameter |
| `e_p` | 0.3 | object emissivity |
| `D_s` | 0.5 m | shield diameter |
| `e_s` | 0.17 | shield emissivity |

## How to run

```bash
coolsolve ./radiation_shield.eescode
```

Solves directly (explicit algebra, no iteration, no guesses needed). To
solve part b, set `Part$='b'` in the file; the part a branch is then
skipped. Only one branch is active at a time (as in the original EES file).

## Results

| Quantity | Part a | Part b |
|---|---:|---:|
| `q_dot_p` — heat transfer to the object [W] | 38.96 | 18.02* |

The shield roughly halves the radiative heat load. (*Part b computed by
hand from the same resistances; the stored EES file was last saved with
part a, so no part b heat rate is stored.)

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![P-h diagram of the cycle](figures/<name>_ph.png)  + one-line caption -->

## Verification

Compared with the EES stored solution (`ees_variables.csv` of the
extraction, file last solved in part a):

```
13 common variables, 0 differ (rtol=0.001); only in EES: 7; only in CoolSolve: 3
```

The seven EES-only variables (`A_s`, `F_p_si`, `F_so_enc`, `R_enc_so`,
`R_p_si`, `R_s_si`, `R_s_so`) belong to the inactive part b branch; their
stored values match the CoolSolve equations by hand (e.g.
`R_s_si = (1-0.17)/(0.17*pi*0.5^2) = 6.2164`). The three CoolSolve-only
variables are `Part$` (string) and the built-in constants `pi`, `sigma#`.
Maximum relative difference over the common variables: 2.5e-7 (on
`E_b_enc`, `E_b_p`, `q_dot_p`), explained by the stored EES values being
given with fewer digits of `sigma#` (5.670373e-8 vs 5.670374419e-8).
`compare_solution.py --ees-units` reports differences on `T_enc` (9.1e-1)
and `T_p` (1.04e+0) only: the tool shifts every variable whose name starts
with `T` from K to °C, while the model deliberately keeps these two
absolute temperatures in kelvin (they feed `sigma#*T^4`); the comparison
without `--ees-units` is the reference one.

## Source and attribution

EES example distributed by F-Chart Software with the book: G.F. Nellis and
S.A. Klein, *Heat Transfer*, Cambridge University Press, 2009, Example
10.5-1 (chapter 10, radiation). Source:
`/tmp/opencode/ees-examples/Case_Study/example_10.5-1_radiation_shield.ees`
(raw file from the `ees-examples-raw.zip` collection, `.eez` container
unpacked to the binary `.EES` before extraction).

## Conversion log

- **2026-11-26 — import**: `ees_extract.py` on the binary `.EES` inside the
  `.eez` (EES 11.912, 20 variables, no tables); comments already English;
  tabs replaced by spaces; `[-]` unit annotations removed; `$UnitSystem` and
  `$TABSTOPS` directives dropped; unit system already SI (K for the two
  absolute temperatures `T_enc`, `T_p`, kept in kelvin as the original,
  no conversion). `pi` and `sigma#` are CoolSolve built-ins.
- **Level**: 0 equations-criterion (14 < 50) + 0 largest block (1) + 0
  structure + 0 multi-zone + 0 physics + 0 numerics = 0 → level 1.
- **2026-12-27 — documentation**: the shield is a sphere (`A = pi*D^2`), not a cylinder. The equations are unchanged.
- **2026-12-27 — dashboard** `dashboards/main.html`: object, shield and enclosure with the radiative resistances of both cases, and the heat rate against the shield emissivity. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

None: the file runs as extracted (`$IF` on the string variable `Part$`
supported). Diffuse-grey radiation network with view factors of 1 only;
conduction and convection are not modelled.

## Related models

None (`related` is empty). The nearest library model, `CSL-0107`
(*radiation_heat_flux*), is a function library of radiation *relations*
(Planck, grey-surface flux, transmittance), not a system model: this
exercise adds a two-part radiation-network system with an optional shield.
