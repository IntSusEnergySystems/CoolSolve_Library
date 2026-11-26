# Platinum resistance thermometer: Biot number and time constant

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0438`

A cylindrical platinum thermometer bead (D = 5 mm, L = 20 mm) is immersed in a
fluid that convects at its surface. The model compares the internal conduction
resistance of the bead with its surface convection resistance — giving the
Biot number — and multiplies the bead thermal capacity by the convection
resistance to obtain the lumped time constant. With Bi = 4.57e-4 << 0.1 the
lumped capacitance treatment is valid and the bead follows the fluid with a
time constant tau = 105.6 s. This is the steady assessment of the bead (Bi and
tau only), not the lumped cooling transient `CSL-0343`.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (given constant properties) |
| **Size** | 16 equations, all explicit (largest block: 1) |
| **Source** | EES-Community/ees-examples (F-Chart Software), `Case_Study/example_5.1.ees` |
| **Authors** | G. F. Nellis, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified (see *Verification*) |

## Problem statement

Example 5.1 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021): a platinum resistance thermometer bead of
diameter D = 5 mm and length L = 20 mm is placed in a fluid; the convection
coefficient at its surface is h = 30 W/m²-K. Platinum properties: k =
73 W/m-K, rho = 21447 kg/m³, c = 132.9 J/kg-K. Determine whether the bead can
be treated as a lumped capacitance system (Biot number) and its time constant.

## Model

- surface area `A_s = 2·pi·D²/4 + pi·D·L` and volume `Vol = pi·D²/4·L` of the
  cylindrical bead;
- conduction length `L_cond = Vol/A_s` and conduction area `A_c = A_s`;
- internal resistance `R_cond_int = L_cond/(k·A_c)`, convection resistance
  `R_conv = 1/(h_bar·A_s)`;
- Biot number `Bi = R_cond_int/R_conv`;
- mass `m = rho·Vol`, thermal capacity `Cap = m·c`, time constant
  `tau = Cap·R_conv`.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `h_bar` convection coefficient | 30 W/m²-K | `A_s` surface area | 3.534e-4 m² |
| `D` diameter | 5 mm | `Vol` volume | 3.927e-7 m³ |
| `L` length | 20 mm | `R_cond_int` internal resistance | 0.04307 K/W |
| `k` platinum conductivity | 73 W/m-K | `R_conv` convection resistance | 94.31 K/W |
| `rho` platinum density | 21447 kg/m³ | `Bi` Biot number | 4.566e-4 |
| `c` platinum specific heat | 132.9 J/kg-K | `m` bead mass | 8.422e-3 kg |
| | | `Cap` thermal capacity | 1.119 J/K |
| | | `tau` time constant | 105.57 s |

## How to run

```bash
coolsolve ./platinum_thermometer.eescode
```

All equations are explicit: no guesses (`.initials`) are needed and the solve
is immediate (0 iterations).

## Results

`Bi` = 4.566e-4 << 0.1, so the lumped capacitance approximation is valid, and
`tau` = 105.57 s (see the inputs table above for the full set).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric sweep plot,
     e.g. tau vs h_bar or Bi vs D, figures/platinum_thermometer_<type>.png -->

## Verification

The CoolSolve solution was compared with the solution stored in
`Example 5-1.EES` (extracted from the `.eez` companion of the distribution
file), using `tools/compare_solution.py --ees-units`:

> 16 common variables, 0 differ (rtol=0.001); only in EES: 4; only in
> CoolSolve: 1

Largest relative difference 3.8e-10 on `Cap` (the EES records store 10
digits of the same explicit algebra). The 4 EES-only records (`t`,
`T_infinity`, `T_infinity1`, `T_infinity2`) belong to the transient block that
is commented out in the original file and not copied to this model; the one
CoolSolve-only entry is the constant `pi`, which EES does not list as a
variable.

## Source and attribution

Example 5.1 of **G. F. Nellis and S. A. Klein**, *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021, distributed as an EES
example by F-Chart Software. Source file: the plain-text mirror of
EES-Community/ees-examples (MIT licence)
`https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_5.1.ees`,
whose first comment cites the original distribution
`https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%205/example%205.1.eez`
(candidate `EEX-227` of the library inventory). The `.eez` companion stores
the solution used as the verification reference.

## Conversion log

- **2026-11-26 — import**: the `.eez` unzipped (it stores `Example 5-1.EES`,
  EES X11.917) and `ees_extract.py` run on it: 20 variables decoded, no table.
  Unit system of the original `SI MASS DEG KPA C KJ`: no pressure or
  kJ-quantity appears in the equations (h_bar, k, c are in W and J as
  written), so no value was converted; the `$UnitSystem` and `$TabStops`
  directives were dropped. The commented-out transient block starting at
  `{t=0 [s]}` (the cooling of the bead through a ramped fluid temperature,
  subject of the library lumped-cooling model) was **not** copied. Comments
  paraphrased in English ("ínternal" → internal; "thermoconductivity" →
  thermal conductivity); equations unchanged (16 equations: 6 given constants
  + 10 explicit relations), including `Convert(mm, m)` and `pi`.
- **Level**: 16 equations (< 50 → 0), largest block 1 (≤ 5 → 0), no
  function/array/multi-zone structure (0), no calibration/off-design (0), no
  numerical difficulty (0): score 0 → level 1.

## Limitations and CoolSolve gaps

- None: the native file runs as it is.
- Physical: the conduction length `L_cond = Vol/A_s` is the textbook estimate
  of the internal resistance of the cylinder (as in the original), and the
  validity limit Bi << 0.1 holds with a large margin here.

## Related models

None listed (`related` = []). `CSL-0343` *lumped_capacitance_cooling* is the
lumped cooling **transient** of a body (its EES original integrates the
exponential cooling; the transient block commented out in this source is the
same subject): this model is the static Bi/tau assessment of a thermometer
bead only.
