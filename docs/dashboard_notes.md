# Notes of the agents on the dashboards

One section per batch, copied by `tools/dashboard_run.py done`: weaknesses of the pages, errors and oddities found in the models. The errors to
correct go to `roadmap.md` §1 once checked.

## B01 notes

- CSL-0168: done. Radiator drawn with coloured columns, output vs mean excess temperature and vs flow. Weakness: the curves are recomputed in the page (same equations as the model). Model: no error (conductance scaled with the supply-air difference, not the mean, as in the original).
- CSL-0175: done. Panel with valve, control characteristic and output vs capacity rate (W/K; the model has no water cp, so no kg/s). Weakness: water outlet temperature is derived by the page (Tw + q/C), not a model variable. Model: comment says the flow varies with the offset but the equations keep C fixed and multiply Q by X (already stated in README).
- CSL-0184: done. Winter and summer houses with the Carnot machine, COP and power vs outdoor temperature. Weakness: curves recomputed in the page. Model: no error (the statement asks for an outdoor temperature where the equations mean indoor, already in README).
- CSL-0239: done. Season bars plus capacity/gain crossing (shows both roots of the quadratic in words). Weakness: nearly the same physics as CSL-0184. Model: no error; without .initials it converges to the non-physical root (in README).
- CSL-0335: done. Greenhouse section, five cells coloured with their heat arrows (computed in the page from the model equations, sum matches Q_pip), two time plots, min/max table. Weakness: variable names in the plot legends and player shows tau in seconds (CoolSolve has no label/unit option for them). Model: no error.
- CSL-0006: done. Boiler drawing, fuel power bars (useful/flue/envelope), gas and water temperatures against heat. Weakness: exchanger profile drawn as straight lines (constant mean c_p of the model); the flue-gas share is Qc - Q1 (includes reactants below 25 C). Model: no error seen.
- CSL-0080: done. Counterflow drawing with condensate, HHV energy bars, gas temperature vs dew point. Weakness: straight lines between end points in the chart; narrow slider ranges (only the neighbourhood of the shipped point is validated, coil block is fragile). Model: HHV=LHV+q_cond uses the latent heat at P_atm (100 C, 2.26 MJ/kg) instead of 25 C (2.44 MJ/kg): HHV is about 0.8 % low (48.95 vs 49.35 MJ/kg) and eta_HHV about 0.8 points high (97.9 vs about 97.1). Also the two dew points of the model differ (T_dp_su_gw 55.2 C, used by flag_dp; T_dp_a_su_coil 59.4 C): different equivalent-air flows (approximation of the original).

## Batch B03

- CSL-0325 ejector_two_phase_co2: done. Section with pressure profile, p-h (diagrams.json edited by hand: mixed state names P_b_sonic/h_mb etc.), state table, areas.
  Weakness: narrow sliders (P_su_2 fails above 39 bar with SingularJacobian; T_su_1 above 42 °C, P_su_1 below 95 bar fail: saturation at the nozzle exit near the critical point); combined extremes may fail.
  Model: outlet total enthalpy h_ex + v_ex^2/2 = 352.77 kJ/kg against h0_mix = 350.58 (README counts only the 0.37 kJ/kg of h_ex - h0, not the 1.81 kJ/kg of exit kinetic energy). Diffuser exit area only 1.1 % above mixing area (A_d 20.57, A_mix 20.35 mm2).
  Tool: dashboard_tool.py set_inputs rewrites the last `name = number` match: for C_t it replaces the "2" of `C_t = 2*(...)`, so sweep/--set of C_t test nothing (checked by hand: C_t=0.9 gives P_ex 47.01 bar).
- CSL-0386 area_mach_isentropic_nozzle: done. Nozzle with solved subsonic station and supersonic twin (computed by the page), table of both roots, M and P/P0 curves.
  Weakness: the Mach_guess input has no slider (CoolSolve ignores $VarInfo, so it does nothing). No model error found. CoolSolve gap: $VarInfo guess from a variable (already registered).
- CSL-0401 choked_nozzle_mass_flow: done. Reservoir + converging nozzle, choked state text, m_dot and M_exit against back pressure with plateau.
  Weakness: the drawing is converging only. Model wording: title/README say "converging-diverging" but only the exit area D_exit enters, and M=Min(1,...) makes it the smallest section (a C-D nozzle would be choked by its throat and could be supersonic at exit). Formula itself checked against the isentropic mass flow (28.29 g/s, choked 34.55 g/s).
- CSL-0075 iso5167_orifice_plate_flow_rate: done. Pipe and plate to scale with taps, bore, C/epsilon/Re, ISO validity text, flow-vs-dp and Stolz C vs beta curves.
  Weakness: D=100 mm gives beta=0.17 (outside ISO, the page says so). Model: README results table differs from the .sol (Gamma 1.3863 vs 1.4095, epsilon 0.9813 vs 0.9816, Di 17.025 vs 17.023 mm).
- CSL-0120 ball_valve_authority: done. Top view with turned bore, open lens, area and d_eq/D characteristics, table of angles.
  Weakness: not a true authority (no circuit), page says area ratios only. Model: README says a PROCEDURE diam_vanne is kept and lists K_bille etc. as its locals, but the .eescode is flat with no procedure; no computed "authority" although the title says so.
- CSL-0122 nozzle_discharge_coefficients: done. Four-nozzle bank drawing, c_d and Stolz C against Re, admission curve with the two demo cases, table.
  Weakness: no slider to open a second nozzle: from the .initials guess M_dot_a_nz[1]=0 the solver returns the degenerate root c_d=0 (CoolSolve reports SUCCESS with M=-2e-27).
  Model: throat velocity uses rho per kg of dry air with a humid-air mass flow, so C_nz is (1+w) = 0.74 % high (31.03 instead of 30.8 m/s). Sweep does not flag the unchanged second-nozzle result.
- CSL-0158 gas_pipe_insulated_pressure_drop: done. Line with valves and states, cross-section to scale, pressure drop by cause, heat loss against insulation.
  Weakness: pipe$/lambda$ selectors not offered (column names contain commas); per-valve split uses row 9 K values hard-coded (falls back to one "all fittings" bar if they disagree).
  Model: PIPE_GAS uses epsilon=0.000046 m hard-coded and never uses e_mm from the pipe table (0.05 mm steel, 0.0015 mm copper); README calls it heat gain although Q is negative (discharge line loses heat).

## Batch B02

### CSL-0219 boiler_full_load_chamber (done)
- Page: drawing of chamber / gas-water exchanger / casing with aligned gas and water temperature profiles, fuel power bar, table of the three regimes.
- Weakness: the profile of the chamber is a schematic ramp (fictitious reaction); the water is almost flat at the gas temperature scale.
- Model note (original assumption, not changed): chamber uses cpbar (1278 J/kg-K) but the gas-water exchanger uses cp_p_2 = 1300, so gas enthalpy does not close: Q_dot_gw 26.12 kW + flue (M_dot_p*1300*(T_g_ex-25) = 2.98 kW) = 29.1 kW for 28.73 kW of input (fuel + preheat), about 1.3 % too much. The page shows the rest as "not transferred" by difference (2.54 kW).
- README "Results" values differ slightly from the .sol (e.g. Q_dot_utile 25753 vs 25757 W, T_g 1925.3 vs 1925.7): newer CoolSolve properties.

### CSL-0263 fuel_oil_boiler_onoff_setpoint (done)
- Page: boiler streams drawing, on/off time strip with water outlet, mean efficiency against theta (with the 80 C set point, theta = 50.5 %), mean fuel power split.
- Weakness: the model has no cycle period, the time strip is in relative units.
- Model: same gas-side simplification as CSL-0219 (cp_p_hex = 1300 vs cpbar 1285): Q_dot_1 50.59 kW + flue 5.61 kW exceed the 55.56 kW of fuel by about 1.2 %. Not an error of the conversion.

### CSL-0265 boiler_param_identification (done)
- Page: measurements and identified parameters on a boiler drawing, fuel power split, envelope loss line (stand-by point and burner-on point).
- Weakness: no curve of AU_gw against efficiency (would need cpbar in the page).
- README inaccuracy: says gas-water exchanger is the "cross-flow form"; the equation epsilon_gw=(1-exp(-NTU(1-w)))/(1-w*exp(-NTU(1-w))) is counterflow. README results show AU_gw 80.186 W/K, the .sol has 80.138 (t_adiab 1929.37 vs 1929.06).

### CSL-0118 air_nozzle_ejector (done)
- Page: ejector section with velocity arrows and aligned static pressure, correlation of diffuser efficiency, table of stations.
- Weakness: diameters not to scale (the mixing tube has no diameter in the model).
- README says it "sucks atmospheric air", but the equations put the suction side at p_0_su_ej = 752 kPa (7.5 bar), not atmosphere (p_0_su_noz = p_0_su_ej, only 48 kPa below the 8 bar supply).
- Model oddity: D_thr_noz = D_in_ex_noz - 2 mm (18 mm) is used in beta_noz, but the flow area A_1_ex_noz uses the outlet diameter 20 mm.

### CSL-0180 aircraft_engine_diffuser (done)
- Page: diffuser drawing with both states, kinetic energy to enthalpy bars, isentropic limit of outlet pressure against inlet velocity.
- Weakness: the limit curve is an ideal-gas estimate with cp from the solved states; shape of the diffuser not to scale.
- Model: p_out is imposed, so other inputs can give an entropy decrease (second law violated), e.g. c_in < 200 m/s or T_in > 10 C with p_out = 101.325 kPa; the slider ranges were limited to stay physical. Title of the file says "Exercice 8" but collection path says exercise 10; statement says 108 C, equations 10 C (already in README).

### CSL-0190 steam_nozzle_exit (done)
- Page: nozzle drawing with states and velocities, h-s diagram (diagrams.json), energy balance per kg.
- Weakness: outlet area unknown to the model, nozzle shape not to scale; the h-s diagram stays light in the dark snapshot.
- Model: no error found (outlet velocity imposed, as stated).

### CSL-0310 isentropic_nozzle_critical (done)
- Page: reservoir, converging nozzle and receiver with throat state and choked message; mass flow against pressure ratio with choked plateau (ideal gas, solved gamma, matches the model point within 0.1 %).
- Weakness: throat height in the drawing only roughly follows the diameter.
- Model: no error found. README results table (gamma 1.40109, C_thr 130.98) differs slightly from the .sol (1.40063, 131.03).

## B04 notes

- CSL-0170 done: duct with leakage arrows, curve-fit ratios and exit temperature against flow. Weakness: stored/shown solution relies on .initials (abs() second root). Model: no new error (abs() sign ambiguity already in README); nominal DELTAp 234.2 Pa comes from CSL-0311, whose pressure drop lacks the density (see there). Missing in CoolSolve: nothing.
- CSL-0196 done: pipe in section, resistances bars, T(x), dp(m). Weakness: temperature change is tiny. Model: no error; remark: insulation resistance uses flat-wall e/(k*A_outer) instead of ln(r2/r1)/(2 pi k L) (about 0.043 vs 0.058 K/W at base: AU overestimated ~30 %), as in the original. Missing in CoolSolve: nothing.
- CSL-0311 done: three sub-models in a duct drawing, fit table and two curve charts. Weakness: no detailed curve for the temperature effectiveness (needs humid-air enthalpy). No measured points exist in the model, so "identification" is model against fits. MODEL ERROR: component 01 computes DELTAp_duct_01 = lambda*(L/D)*C^2/2 with no density (no /v_duct_01); result 233.9 is J/kg, not Pa; with density (1/0.8546=1.17) it would be about 274 Pa. CSL-0196 does divide by v. Inherited by DELTAp_duct_n=234.2 in CSL-0170. Also the temperature fit prefactor 0.9605 gives 0.3066 at M=1 against 0.3194 solved (-4 %). Missing in CoolSolve: nothing.
- CSL-0345 done: valve with velocity arrows, p-h diagram, kinetic-energy bars. Weakness: dashboard only for the R134a main file, not the R1234yf variant; drawing height somewhat empty. Model: no error (README says throttle-like exit states; note V2 = 160 m/s from equal areas as in original). Missing in CoolSolve: nothing.
- CSL-0394 done: valve with flashing drawing, p-h diagram, quality bar. Weakness: p-h chart of water at low pressure has almost no isolines; condenser pressure has no visible effect on the outlet (true physics). Model: no error. Missing in CoolSolve: a `Quality` of -100 shows as a number (handled by script).
- CSL-0142 done: schematic of the six states, p and T along the loop, energy bars, table. Weakness: the return-pipe diameter has no slider; some slider combinations give a negative valve drop (page warns). Model: no equation error; README typo "diameters 17.75 mm and 18.55 m" (should be mm). The .sol differs slightly from the TESPy column of the README (m_dot 0.09758 vs 0.09794, documented). Missing in CoolSolve: nothing (values list of a schematic cannot convert the unit of an expression).

## Batch B05

- CSL-0146 done: flow sheet with drum, fuel-heat split, HRSG T-Q with pinch, station table. Weakness: no exergy (none in the model); slider corners can still cross temperatures (the page warns; ranges narrowed). Model: no pinch constraint (m8=15, eta_s_tur=0.92, p_steam=30 bar converges with pinch -60 K); README results table (m_air 91.100 kg/s, W_comp 29.764 MW) disagrees with the .sol and a fresh solve (90.96 kg/s, 29.668 MW).
- CSL-0154 done: cumulated discounted and simple cash flow, yearly bars. Weakness: discounted payback computed by the script (no variable in the model). Model README error: says discounted payback in year 12, but NPV_1[12] = -33 EUR in the .sol, first positive is year 13; also 'PBT_2 is an integer' only holds for the default data (INV = 35000 gives 17.5). CoolSolve: cs-value unit="year" on a unit-less variable is a binding problem.
- CSL-0233 done: stacked bars Nov/Dec and captured rate against A (only two months exist, not twelve). Weakness: one slider only (M_dot is an expression, 350/200 are literals). Model: title says cogeneration but the equations are a solar domestic hot water exercise (150 kg/day from 10 to 55 C, 'capte', A = 5 collector area, 350/200 daily captured energy per unit A); title and category are doubtful, A has no unit.
- CSL-0261 done: flow sheet engine + Rankine, fuel/boiler split bars, T-s, states. Weakness: engine stations only as labels (no diagram). Model: (1) boiler effectiveness uses C_min = M_dot_steam*4187 for a boiling/superheating stream (real mean water capacity is (h_c-h_b)/(T_c-T_b) = 15 kJ/kg-K, i.e. 106 W/K > gas 45.5), which forces T_7 = T_b + (h_c-h_b)/(0.8*4187) = 862 C whatever the engine, and with eta_sh imposed gives 82 % excess air (f = 0.0376) for a gasoline SI engine; (2) README says W_dot_pumping is zero since P_1 = P_4: it is 108 W (P_4 = 98 kPa), and it is not used.
- CSL-0323 done: round-trip drawing, energy split, table of the 7 cases. Weakness: no load-characteristic curve (CSV not readable from the page); no gas storage in the model, so none drawn. Model: eta_el[1] = 1 does not converge (block 76, MaxIterations; slider limited to 0.94).
- CSL-0192 done: cylinder at BDC/TDC, p-V, efficiency vs r, states. Weakness: T_1 (35+273.15) has no slider; temperatures in K as in the model. Model: README results table (T_3 = 1974.68 K, eta = 0.5949, c_p = 1006.7) disagrees with the .sol and a fresh solve (1967.4 K, 0.5934, 1005.2).

## Heat-transfer libraries written by the main session (0092 0093 0094 0100 0101)

- `CSL-0100`, error to check: in `h_jacket_Stein_Schmidt` the equation is `Re_eq^2 = Re^2 ± |Gr|·H/d/50`, but `Gr_J` keeps its sign. For a cooled jacket fluid (`rhow > rho`)
  `Gr_J` is negative, so buoyancy counts with the wrong sign: the default case B (cooled, inlet at the bottom, opposed) is increased instead of decreased. The model says it follows the
  code of `ht`; `ABS(Gr_J)` would follow the equation of its own header.
- `CSL-0100`: `Nu_Nusselt_vertical_Thess` calls `L` the length of the plate. The limit `H/L < 80` and the power of `H/L` are those of the height over the **gap**: `L` is most
  probably the distance between the plates. Header and README to check with the VDI Heat Atlas.
- `CSL-0100`: the validity of Holling-Herwig is printed `1E5 < Ra < 1E5`, as in `ht`: the upper limit is a misprint.
- `CSL-0092`: Carne gives three times the Nusselt number of the others over its whole range (842 against 170 to 260 at Ra = 7.1E9): check the coefficients 1.07 and 0.152 with Morgan (1975).

## Batch B06 notes

### CSL-0034 gas_engine_full_power_cpbar -- done
- Page: SVG of the engine with its streams, fuel/indicated power bars, load line (both straight lines, from the model equations). Sliders W_dot_sh, rpm, f, T_m.
- Weakness: sliders kept narrow (W_dot_sh 0-3 kW, rpm 400-800, f 0.051-0.058): further out a plain solve fails in block 22/42 from the .initials; CoolSolve --try-harder solves W_dot_sh=5 kW and rpm=1000. eta_in_act left out (fails at 0.28 and 0.38).
- Model errors: title, first paragraph and card say "full-power / nominal point", but the model imposes W_dot_sh = 0 (stand-by, throttled to 0.18 bar); README "Related models" itself calls it the stand-by point. Gas leaves at 60 C (NTU_gw = 14, eps = 0.999999), and the water is not a closed loop (61.6 C out, 60 C imposed in).
- Tool bug: set_inputs of dashboard_tool.py does not blank multi-line "..." comments and rewrites the last `name = ...` found: here `W_dot_sh = 90E3` inside a comment, so sweep/shot --set silently ignore W_dot_sh (checked by hand on copies instead).

### CSL-0149 gas_engine_complete_model -- done
- Page: full SVG flow sheet, two split bars (fuel power, jacket water heat), T against power taken from the gas (closes on the fuel power). Sliders rpm, throttle drop, f, eta_in_actif, recovery flow and delivery temperature.
- Weakness: combined corners (low speed, throttled, high delivery temperature) give a negative water-water recovery (flagged on the page, warn-below); the jacket water has no closed loop.
- Model findings: the two water circuits are open (60 C imposed in, 73.6 C out; recovery return T_w_recup_su = 71.0 C is an output); cp_p_78 = 1300 and cp_w_gw provisional constants kept from the original (documented); DELTAP_throttling_stb (engine map) is computed but not used; no guard stops the recovery exchanger working backwards.
- CoolSolve: nothing missing.

### CSL-0152 turbocharger_combustion_products -- done
- Page: schematic with states 1-5 and shaft, two T-against-entropy charts (isobars with the solved mean cp, ideal against real), power bars. Sliders r_p_c, both efficiencies, eta_m_e, epsilon_hex, AFR.
- Weakness: isobars of the charts are constant-cp lines (they pass through the solved states within about 1 K); no slider on k (model writes k = 1/3, an expression).
- Model: no error found; physics worth knowing: the turbine inlet pressure reaches or passes the boost pressure for low efficiencies or rich AFR=30 (2.46 bar against 2.15). h_p_su_e is computed twice (T_p_su_e = T_pp_su_e).
- CoolSolve/tool: the hand-drawn T-s triggers a checker warning if the text says T-s (title reworded).

### CSL-0221 supercharged_engine_air_flow -- done
- Page: drawn air path (compressor, intercooler, six cylinders), outlet temperature against pressure ratio, two volumetric-efficiency bars. Sliders boost, inlet temperature, speed, eps_v, compressor efficiency, ambient.
- Weakness: at low boost with a cold ambient the intercooler duty goes negative (flagged red, warn-below); the engine itself has no other outputs.
- Model: no error found; epsilon_s_cp = 0.92 is high for a turbocharger compressor (given data of the exercise).

### CSL-0223 turbocharged_engine_expander -- done
- Page: drawing of the V8 and the expander with shaft to a dashed compressor (not modelled), power line against the temperature drop, table ideal-gas air against program Air. Sliders dT, speed, eps_v, eta_mec, ambient T and p.
- Weakness: the model has no expander inlet temperature nor a compressor, so no thermodynamic picture is possible (hint "temperatures before and after" not met by the equations).
- Model: no error found (DELTAT_exp negative by convention of the original); README header says Fluids Air, O2, N2 only.

### CSL-0272 gas_engine_identified_nominal_point -- done
- Page: engine block, paired bars computed/exercise data (data written in the page), sliders on the identified parameters, fuel balance bar, power against speed (ideal-gas intake of the model, reproduces the solves at 1800 and 3600 rpm).
- Weakness: the exercise data (90 kW, 22 kg/h, 90, 10, 8 kW) are constants of the page, not model variables.
- README error: Results table says W_dot_sh = 90.03 kW, M_dot_f = 0.0061131 (22.01 kg/h), Q_dot_gw = 90.01 kW; both .sol files give 89.986 kW, 0.0061107 (22.00 kg/h), 90.017 kW.

## Batch B07
- CSL-0151 done: reference vs site power bars, curves against altitude and temperature with solved point, both exercises. Weakness: in exercise 1 the temperature curve scales p_w_s with a Magnus fit (no steam table in the page). Tool: sweep/--set rewrite the LAST `name = constant`, here in the inactive $IF branch, so T_a_x, phi_a_x, eta_m show 'same result' (checked by hand with work/B07/sw.py, all physical). No altitude slider: the variable is altitude in exercise 1 and altitude_x in exercise 2, and the runtime sets inputs up once (no conditional cs-input possible); the altitude curve shows the effect. Variable K is given unit K.
- CSL-0188 done: car, mass balance per km, CO2 vs consumption for the two fuels. Weakness: no reference line (the model has none); oxygen and water are derived by the page. No model error.
- CSL-0244 done: engine and brake drawing, power split bars. Weakness: the 1 m torque arm and force are an illustration (no arm in the model); no curve. No model error (n_c is unused, as the README says). Tau has no unit.
- CSL-0273 done: coherence table, heat balance, derating curve. Weakness: torque and speed only change the computed column (the rated power is data). MODEL ERRORS: (1) K uses (T_victoria/T_ref)^n_det, inverted vs CSL-0151/CSL-0274 (T_a_ref/T_a_x)^n: K=0.937 instead of 0.899, W_dot_victoria 273 kW instead of 261 kW; (2) m_dot_CO2_victoria omits the factor 12 (kmol CO2 per kmol C12H26): emission_CO2 298 g/km instead of about 3580 g/km (0.01485*44.01/170.33*1000 = 3.84 g/s; 0274 multiplies by parm and gets 5500 g/km). Both reproduce the EES stored values.
- CSL-0274 done: balance bars, handbook table, derating curve, engine selector. Weakness: the model has no arrays, so no torque/power/consumption curves (the hint was wrong); only the selected engine is solved, no comparison of the four. Model: Type$ of engine 3 says 478 kW but its data are 393 kW at 1500 rev/min; the DI16 (8 cylinders) is a V8, comment says in line. Tool: sweep edits the engine-4 branch for RPM, csp (checked by hand).
- CSL-0278 done: flows, composition bar with magnification, index table and g/km bars. Weakness: speed has no slider (V = 60/3600 is an expression). Model: comment of V says [m/s] but 60/3600 is km/s (results in g/km are right).
- CSL-0279 done: cylinder to scale, consumption, bsfc vs intake pressure. Weakness: shaft power is data, so bsfc moves opposite to intuition with size/speed; bmep and torque derived by the page. MODEL DATA ERROR: bsfc = 90 g/kWh (94 % brake efficiency at 42.7 MJ/kg), because p_su = 98 kPa gives too little fuel for W_dot_sh = 2440 kW (bmep 30.6 bar needs a charged intake, about 2.3 bar gives 211 g/kWh); README says verified, EES agrees.
- CSL-0403 done: car with force arrows to scale, power against speed (total and two parts). Weakness: speed slider in m/s (no km/h unit). No model error.

- CSL-0178 done (check OK, shots, sweep 10/10): head from below to scale + side view of the lift; d_v against rpm for 1-3 valves; bars Cm / gas / sound. Weakness: valve positions and exhaust circle are illustrative. Note: README results table (gamma 1.400191, d_v 22.449 mm) differs slightly from the shipped .sol (gamma 1.398830, d_v 22.454 mm), probably an older CoolSolve. The lecture rule fixes the mean gas Mach number at pi/5.2 = 0.60 (not a fault).
- CSL-0185 done (check OK, shots light/dark/set, sweep 12/12): crank circle with sector + 720° strip; flow against duration. Weakness: rotation sense taken from the course convention (not stated in this file). i = 0.5 is set and unused (already in README).
- CSL-0206 done (check OK, shots, sweep 12/12): two sectors with mass and flow bars; duration against rpm. Weakness: the model does not say from which TDC each angle is counted (170..260 and -70..-30), so no strokes are named. SOI_1, EOI_1 and f are written as expressions, hence no slider for them. Flow of injection 2 is 6.8 times that of injection 1 (same injector: would need a pressure change; exercise data).
- CSL-0275 done (check OK, shots, sweep 12/12): exercise 3 only (the other two branches have other variables). Weakness: Exercice$ has no selector; bank angle is schematic. C_fr and P_in are independent inputs, so eta_therm follows the torque alone (exercise data, noted on the page).
- CSL-0276 done (check OK, shots, sweep 12/12): two timing circles + duration against rpm. Weakness: the rated curve leaves the top of the chart at low speed. Tool: check warns "draws a thermodynamic diagram itself" for a JS argument list "(t, s, col)" because the T-s regex reads script text after any ">"; renamed the variable. No model error.
- CSL-0277 done (check OK, shots, sweep 12/12): nozzle and crank circle; hole diameter against pressure. Weakness: the hole is one equivalent hole (the model has no number of holes). No model error found (407 m/s jet at 110 MPa).
- CSL-0331 done (check OK, shots, sweep all ok): bars of power against cylinder count, cylinder to scale, submerged point. Weakness: combined slider extremes can give epsilon_v > 1 (marked with warn-above). Model: M_dot_O2 = 0.3*M_dot_oxydant and M_dot_GR = 0.7*M_dot_oxydant hard-code the value of y_O2_oxydant = 0.3 instead of using it (y_O2 has no slider on the page). Power inputs are negative (sign convention), so the slider reads -400 kW.
- CSL-0046 done (check OK, shots, sweep 4/4): chamber with streams, composition and sensible-heat bars, TAF against lambda (dots = README sweep, checked by solving lambda 1.2..8, liquid octane only). Only one slider (lambda); presets change h_0f_f (vapour value -208 450 kJ/kmol, textbook). Weakness: the dots do not follow the vapour preset. No new model error (the two diagnostic water enthalpies are both at TAF, already documented).

- CSL-0139: chamber with streams, mass and molar composition bars, y(CO2,H2O,O2) against lambda from the species balances; fuel presets (CH4, 20 % H2, H2). Weakness: no T_fg(lambda) curve (needs properties). Model: no error found (the test air is 20 % O2 by mass, from TESPy, not real air).
- CSL-0150: burner, two temperature bars (no-dissociation one estimated in the page from the H[i], exact solve with DISSOCIATION$='NO': 1789 vs 1790 at default, 2047 vs 2059 stoichiometric 1 atm), log bars of species. Model: fuel-oil branch omits the dissociation energy (sum x*(H-H_ref) against LHV), already documented in README; page says so.
- CSL-0264: reaction bars + composition bars; no curve against T or P (no array, the parametric tables are dropped). Model: no error. TOOL BUG: set_inputs of dashboard_tool.py rewrites the LAST 'name = constant', here inside an inactive $IF PARAMETRICTABLE block, so sweep prints 'same result' and shot --set does nothing for P and T (checked instead with work/B09/alt.py on a copy: 1 bar/3000 K and 150 bar/1500 C solve).
- CSL-0366: reactor with the two reactions, grouped log bars mass action (model) vs Lagrange (solved in the page from g|o_i; H2O = 9 kmol by the H balance), element potentials. Sliders T 1200..1800, P 1..10 bar only: the model fails to converge at high T with high P, and gives y_NO = -0.0048 (negative root) at 1900 C, 1 bar. Model errors: lagrange variant line "sum(dG[i]/1000+Lambda[j]*D[i,j],j=1,4)=0" counts dG four times, so Lambda are 4 x the element potentials (Lambda[1] = -1672 MJ/kmol in .sol, true -418; compositions unaffected); README says a = 12.6 kmol O2, the equations give 15 (12.5*1.2).
- CSL-0376: chamber with amounts, product composition bar, water from fuel vs from humidity; no excess-air curve (a = 1.3*a_theo, no array). Air temperature slider 0..40 only. MODEL ERROR: the theoretical reaction "a_theo*(2+w)=2*8+b" uses b (excess-air water) instead of b_theo, so a_theo = 12.5/(1-0.15*w) = 12.674 instead of 12.5 (water in the air takes no O2; with b_theo = 9 + a_theo*w one gets 12.5). Air is 1.4 % too high at the default, 40 % at 60 C saturated, 70 kPa. README presents it as physics ("humid air raises a_theo"); same equation as the EES original.
- CSL-0047: two cylinders to scale, p(V) with shaded work (path injected into the CSL chart). Model: equations right; README sign text wrong ("negative: work received by the gas... it expands and pushes"): the gas expands and DELIVERS 403 kJ; W_b = -integral p dV is the work received, negative.
- CSL-0285: four cylinders to scale, three p-V curves, work and heat bars. Model: no equation error; README out of date (says cp 521.5 J/kg-K, gamma 1.6695, W_s 19708 J, T_f_s 342.3 C; the current .sol has 520.33, 1.6667, 19625 J, 341.15 C, i.e. equal to EES); its "work increases adiabatic < polytropic < isothermal" holds at 6 bar but reverses near p_f = 20 bar.
- CSL-0393: piston before/after with its load, p-V with two shaded works, work bars (atmosphere / piston / not recovered). Sliders P_1 >= 250 kPa so that P_2 > P_atm (m_p > 0). Model: no error.

## B10
- CSL-0044: rigid tank with true-scale liquid/vapour levels (magnified liquid strip at low level), volume vs. mass bars, specific-volume cubes, phase table, 3 sliders + 4 presets, Water T-s diagram (`liq`/`mix`/`vap` tie line); 13.2 kB, no errors; dark-mode `T-s` plot stays white and `2: mix` sits near `1: liq` at low `x`.
- CSL-0225: CO₂ tank with gauge, density visual, real vs. ideal mass bars, 3-method table, `Z`/regime bar, and `p`/`Vol` sliders (`T` is an expression, fixed at 35 °C); 14.4 kB, check/sweep/light+dark+extreme shots clean, no model errors.
- CSL-0237: piston-cylinder + ideal-gas T–s sketch (deg-7 `cp₀(T)` fit for derived `T₂,var`), const/var `c_p` bars, property table, and `T₂ − T₂,var` vs. `p₂/p₁` curve; 23.5 kB, sweep 9/9 ok, `check` warns on hand-drawn T–s (no state arrays/real-gas dome); `README.md` predates current ideal-gas `.sol` values.
- CSL-0238: R134a p–h diagram with `"loops": []` disconnected markers, dynamic phase-regime SVG, state table, 4 KPIs, 5 sliders (`x_3` omitted since `T_3` depends only on `p_3`), 4 presets; 13.2 kB, check OK, sweep 14/14 ok; weakness: white `ph` plot in dark mode and `100.0000` sentinel in `x_2` KPI when superheated; model note: README still mentions old `kg/m³` tag for `v_1`/`v_2` while `.sol` is `m^3/kg`.
- CSL-0241: balloon FBD with common-scale buoyancy/weight/net arrows, `a(d)` curve (`d₀=6.455 m`, `6g` limit), force/mass bars, sliders `d`/`rho_air`/`g`; 20.6 kB (13.0 kB authored + csl-draw), check OK, sweep 10/10 ok, no model errors (CoolSolve gap: `N>kN` and `m/s^2` missing from unit table, so explicit `scale`/`unit` used).
- CSL-0365: Sackur–Tetrode `s̄(T,P)` curve vs `s̄_EES`, wave-packet + log₁₀ `λ`/`d` scale, `5/2·R# + R#·ln(v/λ³)` breakdown, `T`/`P` sliders + 4 presets; 23.4 kB (incl. csl-draw), check OK, sweep 8/8 ok; weakness: coincident markers at default and hardcoded `R#/k#/h#` (omitted from dashboard snapshot); no model error.
- CSL-0399: `c_p(T)` & `c_v(T)` polynomial with `[T_1,T_2]` shaded and `R` gap, `c_v(T)/T` integrand area=`Δs`, bars & table vs CoolSolve N2 (`v=999`) and const-`c_v`; sliders `T_1∈[0,120]`, `T_2∈[140,1500] °C` + 4 presets; 22.7 kB (incl. csl-draw), check OK, sweep 8/8 ok; README typo: writes `T/T_ref` instead of actual `T_ref/T` in `.eescode` (and says const-`c_p` instead of const-`c_v`).
- CSL-0418: `Z(P_r)` chart (csl-draw, adaptive `0–10`/`0–45` axis) comparing van der Waals, Dieterici, and built-in N₂ with collision-free callouts, `Z_c` bars, comparison table, EOS constants, and `P_r` (`0.1–40`) / `T_r` (`1–4`) sliders + 4 presets; 20.5 kB, check OK, sweep 8/8 ok; subcritical `T_r < 1` excluded due to multi-root ambiguity (no model errors).

## B11
- CSL-0429: Steam h–s diagram (single state, no loop), 5-point `(s, P)` central-FD stencil, side-by-side FD vs EOS bars/table with log relative-error strip, `s` slider + sat.-kink preset (`s = 6585 J/kg-K` shows 200× error jump); 16.0 kB, check OK, sweep 6/6 ok; `P` is fixed expression so no `P` slider; CoolPlot SVG stays light in dark mode; no model errors.
- CSL-0446: log-scale `P_sat(T)` with states 1/4/crit, Clapeyron `Δh_fg(T)` comparing exact model vs original EES typo, energy split bar, `MW`/`T_crit`/`c_f` sliders + 3 presets (`T_cond`/`T_evap` are `ConvertTemp` expressions); 23.4 kB, check OK, sweep 9/9 ok; **MODEL ERROR FIXED 2027-01-02**: added missing `^0.5` on `(1-T_1/T_crit)` in `.eescode:44` (`dPsatdT_1` `924.43 → 864.15 Pa/K`, `Δh_fg` `261.24 → 244.20 kJ/kg`, `q_evap` `213.91 → 196.88 kJ/kg`, matches central FD to `9.3e-8`); note `P_sat(T_crit) = 44.47` vs stated `42.50 bar` (+4.6%, textbook fit).
- CSL-0355: reduced vdW `p–v` isotherms (`T_r = 0.85` loop, `1.00`, `1.50`, active) with vdW/N₂/ideal/critical markers, `v`/`Z` bars, table, signed error meter, and single-root `P_r ∈ [0.5, 4]`, `T_r ∈ [1, 2]` sliders + 4 presets; 26.1 kB (incl. csl-draw), check OK, sweep 8/8 ok; distinct from `CSL-0418`; no model errors.
- CSL-0045: turbine extended-CV SVG, common-scale stacked exergy vs enthalpy-drop bars, zoomed Water `h–s`/`T–s` (`1→2`, `1→3`), 6 sliders (`p_1` 22–50 bar, `T_1` 320–500 °C, `T_0` 5–45 °C) + 3 presets, state table + `η_II,bis` note; 17.5 kB, check OK, sweep 15/15 ok; no model errors.
- CSL-0056: before-and-after quench SVG with temp colors, exergy/entropy bars (handles `ΔX_w < 0` when `T₀ > T_w,i`), and `X` vs `T₀` curve (csl-draw); 24.1 kB, check OK, sweep 13/13 ok; `T_f` stays 10–93 °C across slider box; no model errors.
- CSL-0057: before-and-after two-tank/engine SVG, geometric vs arithmetic equilibrium scale and first-law bars, `W(ΔS)` curve (csl-draw); 27.2 kB, check OK, sweep 11/11 ok with `T_1a ∈ [560,640] °C` and `T_1b ∈ [5,30] °C` (wider guesses hit solver `MaxIterations` or spurious root `T_2 = 33077 °C`, `cv_air ≈ 0`); no model error.
- CSL-0186: three-level Carnot engine+refrigerator SVG with linearly scaled heat/work arrows, First/Second Law balance bars, `η·COP` vs `T_hot` curve, non-overlapping sliders + 3 presets; 24.6 kB (incl. csl-draw), check OK, sweep 9/9 ok; weakness: `W` clamped at 2.5 px at extreme ΔT ratios; no model error.
- CSL-0193: mixing chamber CV with √ṁ-scaled animated streams, `ψ` and offset-free `Δφ` exergy/energy/mass bars, 6 sliders + 4 presets, residuals, and `Air_ha` dead-state table; 25.1 kB, check OK, sweep 16/16 ok; `p` fixed to keep `T_2 > T_sat(p)`. Model note: dead state 0 uses `Air_ha` instead of `Water` (constant `+718.15 kJ/kg` shift in `ψ`, cancels in balance); `h_3_bis` comment says `Steam` though code calls `Water`.
