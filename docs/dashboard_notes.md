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
