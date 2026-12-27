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
