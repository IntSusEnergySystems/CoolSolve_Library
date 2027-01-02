# Dashboards still to write

306 models that run have no dashboard yet. Each line says what to draw. The pages already made are the examples to copy; the
rules and the checks are in [dashboards.md](dashboards.md). ★: harder, give it to a stronger model or check it with more care.
Letter **H** (46 function libraries): one explanatory drawing per correlation, `dashboards.md` §8.
The hints were written from the titles and summaries of the models, not from their equations: **when a hint and the model disagree, the
model is right**.

## Procedure for one model (written for a small local model)

One model per session, so that the context stays small. Replace `CSL-0004` by the model.

1. Read `docs/dashboards.md`, the `README.md` and the `.eescode` file of the model. Do not read other models except the example below.
2. Run `python3 tools/dashboard_tool.py info CSL-0004`: names of the inputs, arrays and integral table. **Use only these names.**
3. Open the example of the type of page (table below) and copy its structure: header, cards, script. Do not copy its numbers or
   names. The block between `<script data-csl="draw">` and `</script>` is generated: leave it empty and run `sync`.
4. For a thermodynamic or psychrometric diagram: `python3 tools/dashboard_tool.py diagram CSL-0004 "ts Water 1-2-3-4-1"`, then look at the
   image it names.
5. Write `dashboards/main.html` in the folder of the model. First version: drawing, two to five results, one picture, sliders.
6. Run, and correct until clean:

   ```bash
   python3 tools/dashboard_tool.py sync CSL-0004
   python3 tools/dashboard_tool.py check CSL-0004
   python3 tools/dashboard_tool.py shot CSL-0004
   python3 tools/dashboard_tool.py sweep CSL-0004
   ```

7. Look at `work/dashboards/CSL-0004.png`. A model without vision leaves this step to the reviewer and says so.
8. Compare **every number of the page** with the `.sol` file, units included. Follow each pipe and arrow in the equations.
9. Add the line in the conversion log of the README (format in `dashboards.md` §6), tick the line below.

Never edit the `.eescode`, `.sol`, `.initials` or `model.json` files. Never invent a curve: when the equation cannot be written in the
page, draw bars or a table. An error found in the model goes in the roadmap, §1, *To correct*.

**Review, after each batch of five to eight**: `python3 tools/dashboard_tool.py list` for the sizes, look at all the pictures, solve one
slider in CoolSolve, then `python3 tools/build_index.py`.

## Types of page

| Type | What the page has | Example |
|---|---|---|
| **A** cycle or plant | `<cs-schematic>` with numbered states, T-s or p-h diagram when the fluid is pure, table of the states, energy bars | `CSL-0029`, `CSL-0019`; gas cycle `CSL-0060`; absorption `CSL-0043`, `CSL-0375` |
| **B** geometry | SVG of the object with its dimensions and temperatures, one or two curves from the equation of the model with the solved point | `CSL-0398`, `CSL-0416`, `CSL-0441` |
| **C** heat exchanger | the exchanger drawn, temperatures of both fluids against heat or length, pinch marked, resistances or zones as bars | `CSL-0008`, `CSL-0113` (zones to scale), `CSL-0014` (pinch), `CSL-0115` (cells) |
| **D** machine | machine with its inlet and outlet states, performance curve with the solved point, losses as bars; animated tank or cells for a dynamic model | `CSL-0011` (map), `CSL-0007` (losses), `CSL-0379` (dynamic) |
| **E** before and after | the system drawn twice, at the start and at the end, with levels, masses, temperatures to scale; the path in a diagram | `CSL-0003`, `CSL-0379` (tank), `CSL-0214`, `CSL-0210` (piston) |
| **F** identification | catalogue points as dots, model as a line, or two bars per point; the parameters found; largest deviation | `CSL-0022`, `CSL-0160` (curves) |
| **G** one component | block or small drawing with every stream in and out, energy or composition bar, one curve when an equation allows it | `CSL-0063`, `CSL-0205`, `CSL-0052` (energy flow) |
| **H** function library | `dashboards.md` §8: drawing of the present case, all correlations compared, one card per function with its own explanatory drawing, formula and validity | `CSL-0093`, `CSL-0092`, `CSL-0094`, `CSL-0100` |
| **J** timing or piston cycle | circle of the crank angles or p-v diagram computed with the exponents of the model | `CSL-0049`, `CSL-0024` |
| **K** numbers and curves | two or three results, one chart (bars or curve) that answers the question of the exercise | `CSL-0453` (bars and curves) |

A small exercise deserves a small page: a drawing, two or three results, two sliders, 4 to 8 kB. Do not fill it with tables.

## Models

### Buildings and greenhouses

- [x] `CSL-0168` radiator_refsim · **G** · radiator in a room: water in and out, room air, heat output; curve of output against mean water excess temperature
- [x] `CSL-0175` cooling_ceiling_simplified · **G** · ceiling panel with its water pipe above a room, cooling power; output against water flow
- [x] `CSL-0184` heat_pump_house_carnot · **E** · house with a Carnot heat pump, winter and summer side by side: heat, power, COP; COP against outdoor temperature
- [x] `CSL-0239` heat_pump_house_seasonal_power · **E** · house, heat pump, powers of the season; bars heat supplied against electricity
- [x] `CSL-0335` greenhouse_heating_pipe_dynamic · **D** ★ · dynamic: pipe rail in cells coloured by their temperature, moving with the player; outlet temperature over time

### Boilers, nozzles, pipes

- [x] `CSL-0006` boiler_mean_specific_heat · **G** · boiler with fuel, air, flue gas, water; bars useful heat, flue-gas loss, ambient loss
- [x] `CSL-0080` condensing_boiler_refsim · **G** · condensing boiler: burner, exchanger, condensate drain, flue temperature against dew point; efficiency
- [x] `CSL-0219` boiler_full_load_chamber · **G** · combustion chamber followed by the two fictitious exchangers, gas temperature falling along them
- [x] `CSL-0263` fuel_oil_boiler_onoff_setpoint · **G** · boiler with on/off cycles drawn as a time strip (share theta), losses on and off
- [x] `CSL-0265` boiler_param_identification · **F** · nominal point given, parameters found; bars of the losses
- [x] `CSL-0118` air_nozzle_ejector · **B** · nozzle in section with the entrained air, velocities as arrow lengths
- [x] `CSL-0180` aircraft_engine_diffuser · **B** · diffuser in section, velocity falling and pressure rising along it
- [x] `CSL-0190` steam_nozzle_exit · **B** · nozzle in section, inlet and outlet states, velocity; h-s diagram of steam
- [x] `CSL-0310` isentropic_nozzle_critical · **B** · converging nozzle, exit pressure against critical pressure; flow against pressure ratio with the choked plateau
- [x] `CSL-0325` ejector_two_phase_co2 · **B** ★ · ejector in section (motive nozzle, suction, mixing, diffuser) with pressures aligned below; p-h diagram of CO2
- [x] `CSL-0386` area_mach_isentropic_nozzle · **B** · converging-diverging nozzle shaped by the area ratio; area ratio against Mach number, both branches, solved points
- [x] `CSL-0401` choked_nozzle_mass_flow · **B** · converging-diverging nozzle, throat and exit; mass flow against back pressure with the choked plateau
- [x] `CSL-0075` iso5167_orifice_plate_flow_rate · **B** · pipe with an orifice plate, pressure taps, diameters d and D; flow against pressure difference
- [x] `CSL-0120` ball_valve_authority · **B** · ball valve seen through, turned by the opening angle; flow share against angle
- [x] `CSL-0122` nozzle_discharge_coefficients · **B** · nozzle in a duct, throat velocity; discharge coefficient against Reynolds number
- [x] `CSL-0158` gas_pipe_insulated_pressure_drop · **B** · insulated pipe in section (steel, insulation) and along its length, pressure and temperature at both ends
- [x] `CSL-0170` return_duct_simplified · **B** · return duct in section, air in and out, leakage, heat gain
- [x] `CSL-0196` reference_pipe · **B** · pipe in section with insulation, heat loss, temperatures at both ends
- [x] `CSL-0311` return_duct_paramid · **F** · return duct, measured points against the model
- [x] `CSL-0345` r134a_isenthalpic_throttle · **B** · valve with upstream and downstream pipe of different speed; p-h diagram of R134a with the vertical line
- [x] `CSL-0394` water_subcooled_throttle · **B** · valve on a water pipe; p-h or T-s diagram of water, quality after the valve

### Energy systems

- [x] `CSL-0142` district_heating_loop · **A** ★ · loop: heat source, feed pipe, consumer, return pipe, pump; pressure and temperature along the loop
- [x] `CSL-0146` cgam_cogeneration · **A** ★ · gas turbine with air preheater and recovery boiler; energy split; exergy or cost bars when the model has them
- [x] `CSL-0154` investment_npv_payback · **K** · cash-flow bars year by year and cumulated discounted value crossing zero at the payback time
- [x] `CSL-0233` cogeneration_monthly_demand · **K** · twelve months: heat demand against cogeneration heat, bars; annual totals
- [x] `CSL-0261` gas_engine_rankine_bottoming · **A** ★ · engine, exhaust boiler, expander, condenser, pump; power of engine and bottoming cycle — *model removed 2026-12-28*
- [x] `CSL-0323` h2_electrolyzer_fuel_cell · **A** · electrolyser, H2 and O2 lines, fuel cell; energy in, stored, given back; round-trip efficiency

### Engines

- [x] `CSL-0192` otto_cycle_cengel · **J** · Otto cycle: p-v diagram computed with the exponents of the model, four states, heat and work; as `CSL-0049`
- [x] `CSL-0034` gas_engine_full_power_cpbar · **G** · engine as a block: fuel, air, exhaust, cooling water, shaft; heat balance bar
- [x] `CSL-0149` gas_engine_complete_model · **G** ★ · engine with throttle, coolant circuit, exhaust recovery; heat balance bar
- [x] `CSL-0152` turbocharger_combustion_products · **A** · turbine and compressor on one shaft, engine between them, states 1 to 4; compressor against turbine power
- [x] `CSL-0221` supercharged_engine_air_flow · **G** · compressor, engine, air flow; pressure ratio
- [x] `CSL-0223` turbocharged_engine_expander · **A** · turbocharger and engine, temperatures before and after the turbine
- [x] `CSL-0272` gas_engine_identified_nominal_point · **F** · engine block, nominal point, identified parameters; heat balance bar
- [x] `CSL-0151` engine_derating_iso3046 · **K** · power available against altitude or ambient temperature, solved point marked
- [x] `CSL-0188` fuel_co2_per_km · **K** · car, litres per 100 km, grams CO2 per km; bar against a reference line only if the model has one
- [x] `CSL-0244` engine_dynamometer_test · **G** · engine and brake arm with force, torque, speed, power
- [x] `CSL-0273` engine_data_coherence_derating · **F** · table of data-sheet value against computed value, derating curve
- [x] `CSL-0274` scania_marine_diesel_handbook · **F** · curves of torque, power and consumption from the arrays of the model
- [x] `CSL-0278` vehicle_exhaust_emissions · **K** · exhaust composition as a stacked bar, emissions in g/km or g/kWh
- [x] `CSL-0279` engine_bsfc_bore_stroke_afr · **G** · cylinder with bore and stroke to scale; bmep, torque, consumption — *model removed 2026-12-28*
- [x] `CSL-0403` road_load_power · **B** · car with rolling resistance and drag arrows; power against speed, both parts and the total
- [x] `CSL-0178` intake_valve_sizing · **B** · cylinder head from below with the intake valve to scale; gas speed in the valve
- [x] `CSL-0185` diesel_injection_sizing · **J** · crank circle with the injection sector; injected volume, duration
- [x] `CSL-0206` gasoline_double_injection · **J** · crank circle with the two injection sectors
- [x] `CSL-0275` square_v6_engine_exercise · **B** · V6 block with bore and stroke, displacement, mean piston speed
- [x] `CSL-0276` valve_overlap_timing · **J** · valve timing circle with opening and closing angles, overlap sector
- [x] `CSL-0277` fuel_injection_ci_engine · **J** · crank circle with injection sector, injected mass, nozzle hole
- [x] `CSL-0331` engine_cylinder_count · **K** · power against number of cylinders, choice marked; bore and stroke drawing

### Combustion

- [ ] `CSL-0005` cpbar_combustion_products · **H** · mean specific heat against temperature for several excess-air values
- [x] `CSL-0046` octane_combustion_400pct_air · **G** · combustion chamber, fuel and air in, products out; composition bars; heat released
- [x] `CSL-0139` combustion_chamber · **G** · chamber with fuel, air, flue gas; composition bars
- [x] `CSL-0150` adiabatic_flame_dissociation · **G** · flame temperature with and without dissociation, two bars; composition of the products
- [x] `CSL-0264` temperature_pressure_effects_dissociation · **K** · composition of the products as stacked bars; effect of temperature and pressure from the arrays
- [x] `CSL-0366` chemical_equilibrium_octane_methods · **K** · equilibrium composition by the two methods side by side (the bars must agree)
- [x] `CSL-0376` octane_combustion_humid_excess_air · **G** · chamber with humid air; flame temperature against excess air only if the model has the array

### Pistons and properties

- [x] `CSL-0047` nonideal_gas_isothermal_work · **E** · piston before and after, p-V curve with the work shaded, equation of the model
- [x] `CSL-0285` argon_piston_compression · **E** · piston; p-V curves adiabatic, isothermal, polytropic from the same start, three works as bars
- [x] `CSL-0393` reversible_irreversible_piston_work · **E** · piston; p-V path reversible and irreversible, two shaded works
- [x] `CSL-0044` rigid_tank_water_mixture · **E** · tank with liquid level from the volumes, p-h or T-s diagram of water with the state
- [x] `CSL-0225` co2_tank_ideal_gas · **E** · tank with a pressure gauge, real and ideal mass as two bars
- [x] `CSL-0237` air_isentropic_compression_cp · **K** · T-s sketch or two bars: outlet temperature with constant and variable cp
- [x] `CSL-0238` r134a_two_states · **K** · p-h diagram of R134a with the three states and a table
- [x] `CSL-0241` helium_balloon_buoyancy · **B** · balloon with weight and buoyancy arrows, acceleration
- [x] `CSL-0365` sackur_tetrode_entropy · **K** · entropy against temperature, model equation against the property function, solved point
- [ ] `CSL-0399` nitrogen_polynomial_entropy · **K** · cp of the polynomial against temperature with the integration range shaded
- [ ] `CSL-0418` nitrogen_cubic_equations · **K** · compressibility against pressure for the two equations of state, solved point
- [ ] `CSL-0429` maxwell_enthalpy_derivatives · **K** · p-h or h-s diagram of steam with the state, the two values of the derivative side by side
- [ ] `CSL-0446` new_refrigerant_clapeyron · **K** · vapour-pressure curve on a log axis with the data points, latent heat at the chosen temperature
- [ ] `CSL-0079` brineprop_secondary_refrigerants · **H** · property against temperature for several concentrations
- [ ] `CSL-0121` heat_transfer_fluid_properties · **H** · cp, density, viscosity of the oils against temperature
- [ ] `CSL-0132` r1233zd_thermal_conductivity · **H** · conductivity against temperature or density with the critical region
- [ ] `CSL-0317` pseudo_critical_properties · **H** · pseudo-critical temperature against pressure for the fluids
- [ ] `CSL-0355` nitrogen_van_der_waals · **K** · p-v isotherms of the van der Waals equation, solved state marked

### Second law

- [ ] `CSL-0045` steam_turbine_exergy_balance · **G** · turbine with steam in and out; exergy in, work, destruction as a stacked bar
- [ ] `CSL-0056` iron_block_quench_water_tank · **E** · block falling into the tank, before and after; exergy destroyed
- [ ] `CSL-0057` two_tanks_max_work_air · **E** · two tanks and an engine between them; temperatures before and after, maximum work
- [ ] `CSL-0186` carnot_engine_refrigerator · **A** · three temperature levels, engine and refrigerator between them, heat arrows scaled
- [ ] `CSL-0193` mixing_chamber_exergy · **G** · mixing chamber with two inlets; exergy in, out, destroyed
- [ ] `CSL-0197` rigid_tank_compressor_exergy · **E** · tank and compressor; exergy, minimum work
- [ ] `CSL-0350` curzon_ahlborn_max_power · **A** · temperature ladder with the drops at both exchangers; power against efficiency, maximum marked
- [ ] `CSL-0359` effectiveness_limited_max_power · **A** · same with effectiveness; power against the working temperature, maximum marked
- [ ] `CSL-0400` two_source_second_law_efficiency · **A** · two heat sources at their temperatures, plant, power; first- and second-law efficiency bars
- [ ] `CSL-0405` thermoelectric_cooler_battery · **G** · cooler box, thermoelectric plate, battery; mass of the battery
- [ ] `CSL-0410` co2_separation_work · **G** · air in, CO2 and rest out, minimum work; work against the captured share if the equation allows it
- [ ] `CSL-0449` air_heater_entropy_generation · **B** · duct with a heater, flow and wall; entropy generated by heat transfer and by friction, two bars

### Steady flow

- [ ] `CSL-0010` two_stage_steam_compressor_intercooling · **A** · two compressors and intercooler; T-s or h-s diagram of steam
- [ ] `CSL-0169` r134a_compressor_minimum_power · **D** · compressor; T-s diagram of R134a with the vertical line
- [ ] `CSL-0242` hydroelectric_head_power · **B** · dam, penstock, turbine with the head to scale; power against flow
- [ ] `CSL-0247` water_stream_adiabatic_mixing · **G** · two streams into one, temperatures and flows, arrow widths by flow
- [ ] `CSL-0270` air_compressor_staging_comparison · **D** · p-v compression lines in one and two stages with the saved work shaded
- [ ] `CSL-0455` intercooled_compressor · **A** · compressor, aftercooler, states; power and heat bars

### Tanks

- [ ] `CSL-0351` butane_tank_blowdown · **D** · dynamic: tank with liquid level falling, mass; note that the state barely moves (0.3 K)
- [ ] `CSL-0048` two_tanks_connected_valve_r12 · **E** · two tanks and valve before and after, quality; p-h diagram of the fluid if available
- [ ] `CSL-0172` rigid_tank_two_compartments_water · **E** · two compartments before and after, entropy change; T-s diagram of water
- [ ] `CSL-0230` rigid_vessel_water_heat_removal · **E** · vessel with liquid level before and after; T-s or p-h diagram at constant volume
- [ ] `CSL-0243` water_tank_entropy_change · **E** · insulated tank with heater, before and after; T-s diagram of water
- [ ] `CSL-0283` helium_bottle_lox_displacement · **B** · helium bottle, regulator, oxygen tank; masses and pressures before and after
- [ ] `CSL-0320` r12_tank_discharge_heat_supply · **E** · tank with outlet and heater, before and after; p-h diagram if the fluid is available
- [ ] `CSL-0356` ideal_gas_tank_blowdown · **E** · tank before and after, temperature against pressure during the emptying (equation of the model)
- [ ] `CSL-0408` helium_balloon_work · **B** · balloon at the two diameters; pressure against volume with the work shaded
- [ ] `CSL-0442` heated_cylindrical_tank · **B** · tank in section with its heater, heating rate
- [ ] `CSL-0447` helium_dewar_rupture · **E** · Dewar with its layers, before and after the rupture, pressure
- [ ] `CSL-0448` portable_r134a_cooling · **E** · two boxes side by side: R134a charge and mass of ice for the same cooling
- [ ] `CSL-0452` air_tank_wall_equilibration · **E** · spherical tank and wall, both temperatures before and after, final common one
- [ ] `CSL-0456` steam_liquid_equilibration · **E** · steam above water before and after; masses; T-s diagram of water

### Heat exchangers

- [ ] `CSL-0027` shell_and_tube_steam_condenser · **C** · shell and tubes with two passes; temperature profile of steam and water
- [ ] `CSL-0173` r134a_condenser_water_circuit · **G** · condenser with refrigerant and water circuit; p-h diagram of R134a
- [ ] `CSL-0026` crossflow_hx_hot_gas_water · **C** · gas crossing a tube bank; temperatures at the four ends; effectiveness against NTU with the point
- [ ] `CSL-0126` hx_constant_effectiveness · **C** · two streams, effectiveness; temperature profile from the end states
- [ ] `CSL-0128` hx_eps_ntu_plate_pipe · **C** · plates and pipes of the geometry; three resistances as bars; profile
- [ ] `CSL-0137` hx_lmtd_ua · **C** · counterflow profile and condenser profile
- [ ] `CSL-0384` giauque_hampson_heat_leak · **C** · coiled exchanger with heat leak; both temperature profiles
- [ ] `CSL-0090` hx_effectiveness_ntu · **H** · effectiveness against NTU for the arrangements
- [ ] `CSL-0102` hx_temperature_effectiveness_pntu · **H** · effectiveness P against NTU for the TEMA types
- [ ] `CSL-0105` lmtd_and_f_correction · **H** · correction factor F against P for several R
- [ ] `CSL-0110` shell_and_tube_sizing · **H** · shell in section with its tubes on the pitch
- [ ] `CSL-0112` three_zone_hx_procedures · **H** · T-Q profile with the three zones of the test case
- [ ] `CSL-0315` ua_cecchinato_partload · **H** · UA ratio against load
- [ ] `CSL-0332` hx_ees_function · **H** · effectiveness against NTU, five arrangements
- [ ] `CSL-0096` plate_hx_heat_transfer · **H** · Nusselt against Reynolds for the correlations
- [ ] `CSL-0111` plate_hx_correlations · **H** · same, with chevron angle; friction factor
- [ ] `CSL-0114` evaporator_3_zones_plate_correlations · **C** · plate evaporator with its zones to scale, profile with the pinch; coefficient by zone; as `CSL-0113`
- [ ] `CSL-0124` plate_hx_pressure_drop_identification · **C** · two plates, pressure drop shares as bars
- [ ] `CSL-0161` plate_hx_thermal_resistances · **C** · channels between plates, five resistances in series as a bar
- [ ] `CSL-0127` hx_constant_effectiveness_discretised · **C** ★ · cell by cell temperature profile of both CO2 streams with the pinch

### Heat transfer: conduction, radiation, transients

- [ ] `CSL-0106` conduction_resistances_and_shapes · **H** · shapes with their resistance
- [ ] `CSL-0107` radiation_heat_flux · **H** · two surfaces, emission and net exchange
- [ ] `CSL-0109` fin_efficiency_and_wall_factors · **H** · circular fin drawn, efficiency against m times height
- [ ] `CSL-0346` blackbody_band_fraction · **K** · Planck curve with the band shaded, share of the emission
- [ ] `CSL-0357` earth_effective_temperature · **B** · sun, Earth, absorbed and emitted arrows; temperature against albedo
- [ ] `CSL-0370` lens_volumetric_absorption · **B** · lens in section with the intensity falling through it, exponential curve
- [ ] `CSL-0404` laser_machining_surface · **B** · laser spot on the plate, temperature against depth with the diffusion depth
- [ ] `CSL-0412` tank_wall_time_constants · **B** · wall between two fluids, two time constants as bars, penetration front
- [ ] `CSL-0424` water_heater_pipe_loss · **B** · heater, pipe to the shower; heat lost and water wasted
- [ ] `CSL-0438` platinum_thermometer · **B** · wire in the flow, Biot number, response curve with the time constant
- [ ] `CSL-0439` metal_wall_two_liquids · **B** · wall between two liquids, temperature line through films and wall, resistances as a bar
- [ ] `CSL-0440` blueberry_flash_freezer · **B** · berry in the air stream, cooling curve with the freezing time
- [ ] `CSL-0445` constriction_resistance · **B** · strip heated on a part of its width, flux lines constricted, resistance
- [ ] `CSL-0457` soldering_tubes · **B** · two tubes, solder joint, flame; temperature along the tube from the fin equation

### Heat transfer: correlations and flows

- [x] `CSL-0094` external_crossflow_cylinder · **H** · cylinder in crossflow; Nusselt against Reynolds
- [ ] `CSL-0095` tube_bank_nusselt · **H** · tube bank, in line and staggered; Nusselt against Reynolds
- [ ] `CSL-0099` air_cooler_air_side · **H** · finned bundle; coefficient against face velocity
- [x] `CSL-0101` external_forced_conv_plates · **H** · flat plate; local coefficient along it
- [ ] `CSL-0108` packed_bed_nusselt · **H** · bed of spheres; Nusselt against Reynolds
- [ ] `CSL-0321` shell_side_htc · **H** · shell with baffles; the correction factors J as bars
- [ ] `CSL-0423` local_shear_nusselt · **B** · plate with measured shear, local Nusselt number
- [ ] `CSL-0086` in_cylinder_htc_correlations · **H** · coefficient during the cycle for the correlations
- [ ] `CSL-0087` internal_turbulent_nusselt · **H** · Nusselt against Reynolds for the correlations, spread between them
- [ ] `CSL-0091` internal_laminar_and_curved_nu · **H** · laminar Nusselt along the tube, entry length
- [ ] `CSL-0104` supercritical_internal_nu · **H** · Nusselt near the pseudo-critical temperature
- [ ] `CSL-0322` pche_htc · **H** · semicircular channel; Nusselt against Reynolds
- [ ] `CSL-0330` curved_duct_htc · **H** · bend; ratio to the straight tube
- [ ] `CSL-0407` helium_knudsen_number · **B** · tube with the mean free path to scale, regimes on a log axis with the point
- [ ] `CSL-0421` hydrodynamic_entry_length · **B** · tube with the profile developing over the entry length
- [ ] `CSL-0425` dowtherm_entry_lengths · **B** · hydrodynamic and thermal entry lengths as two bars along the tube
- [ ] `CSL-0459` hydrogen_tube_near_critical · **K** · tube heated, wall and fluid temperature along it if the model has the arrays; property peak
- [x] `CSL-0092` free_conv_cylinders · **H** · vertical and horizontal cylinder; Nusselt against Rayleigh
- [x] `CSL-0093` free_conv_plates_and_sphere · **H** · plate and sphere; Nusselt against Rayleigh
- [x] `CSL-0100` free_conv_enclosed_and_jackets · **H** · enclosure with its convection cell; Nusselt against Rayleigh with the critical value
- [ ] `CSL-0018` pipe_pressure_drop_colebrook · **B** · pipe with pressure at both ends; friction factor against Reynolds (Moody) with the point
- [ ] `CSL-0103` tube_bank_dp_bell_delaware · **H** · shell with baffles; pressure-drop shares as bars
- [ ] `CSL-0130` pipe_pressure_drop_correlations · **H** · friction factor against Reynolds, correlations
- [ ] `CSL-0316` local_losses_idelchik_elbows · **H** · bend; loss coefficient against radius over diameter
- [ ] `CSL-0422` drug_delivery_friction · **B** · micro-tube; pressure along it, developing part steeper
- [ ] `CSL-0434` rectangular_duct_friction · **B** · duct in section to scale; friction factor of the point against the laminar value
- [ ] `CSL-0088` nucleate_boiling_and_chf · **H** · boiling curve with the critical heat flux
- [ ] `CSL-0089` condensation_film · **H** · vertical plate with the film; coefficient against height
- [ ] `CSL-0097` two_phase_nonboiling_in_tube · **H** · tube with gas and liquid; coefficient against gas velocity
- [ ] `CSL-0098` flow_boiling_in_tubes · **H** · coefficient against quality for the correlations
- [ ] `CSL-0131` void_fraction_correlations · **H** · void fraction against quality, thirteen models (four per chart)

### HVAC

- [ ] `CSL-0070` adiabatic_humidifier_simplified · **G** · humidifier with spray, air in and out; psychrometric chart
- [ ] `CSL-0162` glycol_runaround_recovery_loop · **C** · two coils in two air ducts joined by the glycol loop with its pump; temperatures
- [ ] `CSL-0164` heating_coil_refsim · **C** · coil in a duct, water and air in and out; air on the psychrometric chart
- [ ] `CSL-0017` chilled_water_cooling_coil · **C** · coil, dry or wet regime; psychrometric chart with the contact point
- [ ] `CSL-0073` cooling_coil_with_control_simplified · **C** · coil with its valve and controller; psychrometric chart
- [ ] `CSL-0163` cooling_coil_paramid · **F** · coil; measured points against the model
- [ ] `CSL-0030` two_speed_cooling_tower · **K** · tower with fan; share of time off, half and full speed; fan power
- [ ] `CSL-0215` cooling_tower_half_speed · **K** · tower; outlet temperature and fan power at the two speeds, bars
- [ ] `CSL-0232` cooling_tower_water_air_sides · **G** · tower with water falling and air rising; psychrometric chart
- [ ] `CSL-0287` cooling_tower_chiller_variable_airflow · **K** · chiller and tower; total power against air flow, minimum marked
- [ ] `CSL-0290` direct_contact_tower_catalogue · **F** · tower; catalogue points against the model
- [ ] `CSL-0227` evaporative_condenser_effectiveness · **G** · evaporative condenser: refrigerant coil under the spray, air rising
- [ ] `CSL-0286` indirect_contact_tower_identification · **F** · closed tower, catalogue points against the model
- [ ] `CSL-0303` evaporative_condenser_catalogue · **F** · evaporative condenser, catalogue points against the model
- [ ] `CSL-0055` moist_air_room_psychrometrics · **G** · room with its air; psychrometric chart with the state and its dew point
- [ ] `CSL-0064` psychrometric_mixer_condensation · **G** · mixing box; psychrometric chart, mixing line crossing the saturation curve, condensate
- [ ] `CSL-0066` adiabatic_saturation_wet_bulb · **G** · adiabatic saturator; psychrometric chart with the line to the wet bulb
- [ ] `CSL-0194` humid_air_steam_injection · **G** · duct with steam injection; psychrometric chart

### Compressors, expanders, fans, pumps

- [ ] `CSL-0123` copeland_catalogue_correlation · **H** · power and capacity against evaporating temperature for three condensing temperatures
- [ ] `CSL-0136` polynomial_compressor_en12900 · **D** · compressor; two efficiencies against pressure ratio with the point
- [ ] `CSL-0157` reciprocating_catalogue_r717 · **F** · catalogue points against the model
- [ ] `CSL-0245` grasso_screw_rpm_efficiencies · **F** · efficiency at the two speeds against pressure ratio
- [ ] `CSL-0269` grasso_screw_catalogue_r717 · **F** · catalogue points against the model
- [ ] `CSL-0084` orc_expander_pump_empirical_maps · **H** · efficiency maps with the point
- [ ] `CSL-0117` double_stage_scroll_expander · **A** · two expanders in series, states; power by stage; p-h or T-s diagram
- [ ] `CSL-0189` r134a_turbine_power · **D** · turbine and compressor on one shaft; T-s diagram of R134a
- [ ] `CSL-0199` turboexpander_laval_wheel · **B** · nozzle and wheel with the velocity triangles
- [ ] `CSL-0207` turboexpander_parameter_identification · **F** · points against the model
- [ ] `CSL-0234` turboexpander_ideal_nozzle_laval · **B** · nozzle and wheel with the velocity triangles
- [ ] `CSL-0071` centrifugal_fan_reference_model · **D** · fan; pressure against flow with the point
- [ ] `CSL-0165` centrifugal_fan_paramid · **F** · four points against the identified curve
- [ ] `CSL-0187` fan_polynomial_identification · **F** · fan curve through the point
- [ ] `CSL-0072` centrifugal_brine_pump_refsim · **D** · pump; head against flow with the point
- [ ] `CSL-0183` pump_polynomial_identification · **F** · pump curve through the point
- [ ] `CSL-0203` variable_speed_pump_simulation · **D** · head against flow at three speeds, point
- [ ] `CSL-0240` sihi_pump_simulation · **D** · head and efficiency against flow, two charts, point
- [ ] `CSL-0021` piston_compressor_identification · **F** · two points, clearance factor and swept volume found; volumetric efficiency against pressure ratio
- [ ] `CSL-0167` reciprocating_polynomial_r22 · **A** · compressor in its R22 cycle; p-h diagram; efficiencies
- [ ] `CSL-0217` compressor_inlet_drop_speed_leakage · **D** · compressor with suction restriction and leakage arrow; volumetric efficiency against speed
- [ ] `CSL-0268` reciprocating_compressor_exponent_m · **F** · deviation against the exponent m, best one marked
- [ ] `CSL-0383` thermally_driven_micro_compressor · **B** · micro compressor in section, hot and cold ends
- [ ] `CSL-0020` dry_air_screw_compressor_leakage · **D** · two rotors and the leakage arrow; power and flow
- [ ] `CSL-0156` refrigeration_screw_compressor_r22 · **A** · R22 cycle, full and part load side by side; p-h diagram
- [ ] `CSL-0202` roots_compressor_10l · **B** · two lobes in the casing; p-V rectangle of the cycle
- [ ] `CSL-0260` scroll_compressor_reed_valve · **D** · scroll with its reed valve; losses as bars; as `CSL-0007`, without animation

### Turbines and turbomachines

- [ ] `CSL-0174` steam_turbine_isentropic_efficiency · **D** · turbine; h-s diagram of steam, ideal and real lines
- [ ] `CSL-0182` geothermal_steam_turbine · **A** · geothermal water, flash or boiler, turbine; T-s diagram
- [ ] `CSL-0224` steam_turbine_heat_loss · **D** · turbine with heat loss; energy bar
- [ ] `CSL-0282` steam_turbine_n2_compressor · **A** · steam turbine and nitrogen compressor on one shaft; power bars
- [ ] `CSL-0314` steam_turbine_baumann · **D** · expansion line in the h-s diagram, wet part shaded, efficiency corrected
- [ ] `CSL-0023` centrifugal_turbocompressor_performance · **D** · compressor; pressure ratio and efficiency against flow with the point
- [ ] `CSL-0035` centrifugal_compressor_lookup_map · **F** · map from the lookup table with the point
- [ ] `CSL-0069` centrifugal_compressor_design_similarity · **D** · wheel with its velocity triangle; similarity
- [ ] `CSL-0181` centrifugal_air_compressor_power · **D** · compressor; inlet and outlet states, power
- [ ] `CSL-0213` centrifugal_air_compressor_ke · **D** · compressor; power split into enthalpy and kinetic energy
- [ ] `CSL-0177` turbocompressor_similarity_laws · **K** · dimensionless curves with the optimum
- [ ] `CSL-0235` turbomachine_optimal_diameter · **K** · efficiency against specific speed, wheel diameter drawn
- [ ] `CSL-0318` cordier_specific_speed · **H** · Cordier line with the point
- [ ] `CSL-0327` axial_turbine_loss_models · **H** · loss shares as bars for the three models
- [ ] `CSL-0328` radial_machine_loss_models · **H** · loss shares as bars

### Power cycles

- [ ] `CSL-0141` gas_turbine_open_cycle · **A** · compressor, combustor, turbine, generator; energy bars
- [ ] `CSL-0204` brayton_cycle_cengel_9_76 · **A** · same; T-s from the entropies
- [ ] `CSL-0294` gas_turbine_inlet_air_chiller · **A** · chiller before the compressor; power with and without it
- [ ] `CSL-0296` regenerative_two_shaft_gas_turbine · **A** · two shafts and regenerator; as `CSL-0060`
- [ ] `CSL-0200` gas_turbine_reduced_quantities · **A** · two regimes side by side, reduced flow and speed
- [ ] `CSL-0218` gas_turbine_part_load · **A** · full and part load side by side
- [ ] `CSL-0220` gas_turbine_any_regime · **A** · regime against the nominal one; map with the point
- [ ] `CSL-0293` two_shaft_gas_turbine_expander_map · **A** · two shafts; as `CSL-0011`
- [ ] `CSL-0051` turbojet_ideal_260ms · **A** · engine in section with its stations; as `CSL-0295` without afterburner
- [ ] `CSL-0226` turbojet_component_efficiencies · **A** · same, ideal and real components
- [ ] `CSL-0153` orc_whr_refprop_cost · **A** ★ · exhaust gas, evaporator, expander, condenser; cost bars by component
- [ ] `CSL-0159` orc_void_fraction_charge · **A** ★ · cycle with the charge in each component as bars; T-s diagram
- [ ] `CSL-0312` orc_offdesign_scroll_expander · **A** ★ · cycle, plate exchangers with zones, expander losses; T-s diagram
- [ ] `CSL-0134` orc_preheated_recuperated_cyclopentane · **A** ★ · cycle with preheater and recuperator; T-s diagram of cyclopentane; source profile
- [ ] `CSL-0229` orc_r113_power_to_power_ratio · **A** · heat pump and ORC between the same levels, ratio of the powers
- [ ] `CSL-0248` orc_r113_turbine_outlet_temperature · **A** · cycle; T-s diagram of R113, dry expansion
- [ ] `CSL-0252` orc_double_stage_kirchstockach · **A** ★ · two ORC stages on one brine stream; two diagrams; profile of the brine
- [ ] `CSL-0191` steam_reheat_power_plant · **A** · reheat plant; T-s diagram; as `CSL-0029`
- [ ] `CSL-0208` steam_reheat_power_plant_arrays · **A** · same, from the arrays
- [ ] `CSL-0004` rankine_cycle_60mw · **A** · simple plant; T-s diagram; as `CSL-0029`
- [ ] `CSL-0053` steam_power_plant_elementary · **A** · simple plant; energy bars
- [ ] `CSL-0140` rankine_cycle_part_load · **A** · plant with condenser water; full and part load
- [ ] `CSL-0195` power_plant_cooling_river · **B** · plant beside a river, heat rejected, temperature rise of the river
- [ ] `CSL-0236` power_plant_river_carnot · **B** · same, compared with the Carnot limit
- [ ] `CSL-0038` orc_co2_polynomial_maps · **A** ★ · supercritical CO2 cycle; T-s diagram; maps with the point

### Absorption

- [ ] `CSL-0249` nh3h2o_absorption_chiller · **A** · refrigerant and solution loops, rectifier; energy bars; as `CSL-0043`
- [ ] `CSL-0347` nh3h2o_absorption_ideal · **A** · ideal cycle; energy bars
- [ ] `CSL-0354` nh3h2o_absorption_recirculation · **A** · cycle with recirculation; components on a temperature axis as `CSL-0375`
- [ ] `CSL-0360` nh3h2o_absorption_precooler · **A** · cycle with precooler; COP with and without it
- [ ] `CSL-0361` nh3h2o_absorption_rectifier_heat · **A** · cycle with rectifier heat recovery
- [ ] `CSL-0362` nh3h2o_evaporator_glide · **B** · evaporator tube with the temperature glide; temperature against quality if the arrays exist
- [ ] `CSL-0363` nh3h2o_absorption_rectifier · **A** · cycle with rectifier
- [ ] `CSL-0364` nh3h2o_absorption_precooler_ua · **A** · cycle with four exchangers and their UA; profile of each exchanger
- [ ] `CSL-0372` nh3h2o_two_stage_triple_effect · **A** ★ · two stages; components on a temperature axis as `CSL-0375`
- [ ] `CSL-0374` nh3h2o_gax_heat_transfer_loop · **A** ★ · components on a temperature axis as `CSL-0375`
- [ ] `CSL-0388` absorption_zero_order_double_effect · **A** · temperature levels and heat arrows, no property needed
- [ ] `CSL-0390` nh3h2o_reflux_cooler · **G** · reflux cooler and column, vapour up, liquid down, concentrations
- [ ] `CSL-0419` two_stage_mass_balances · **A** · two-stage flow sheet with mass flows as line widths
- [ ] `CSL-0431` nh3h2o_desorber · **G** · desorber with one inlet and two outlets, concentrations
- [ ] `CSL-0432` nh3h2o_absorber · **G** · absorber with two inlets
- [ ] `CSL-0433` nh3h2o_throttle · **B** · valve; temperature, quality, concentrations after it
- [ ] `CSL-0460` nh3h2o_condenser_valve_evaporator · **A** · condenser, valve, evaporator; states

### Heat pumps and refrigeration

- [ ] `CSL-0013` heat_pump_basic_tespy · **A** · cycle; p-h diagram; as `CSL-0133`
- [ ] `CSL-0171` r134a_condenser_heat_rejection · **G** · condenser with water; p-h diagram of R134a
- [ ] `CSL-0228` r113_heat_pump_second_law · **A** · cycle; exergy bars
- [ ] `CSL-0246` heat_pump_room_cop · **E** · house with its heat pump; power and COP
- [ ] `CSL-0344` r134a_heat_pump_effectiveness · **A** · cycle; profiles in both exchangers from the effectiveness
- [ ] `CSL-0033` heat_pump_r22_semihermetic_compressor · **A** · cycle; p-h diagram; losses of the compressor as bars
- [ ] `CSL-0054` heat_pump_r410a_air_evaporator · **A** · cycle with the air side; air on the psychrometric chart
- [ ] `CSL-0068` heat_pump_scroll_compressor_data_check · **F** · measured against computed values
- [ ] `CSL-0078` brine_to_water_heat_pump_refsim · **A** · brine loop, cycle, water loop; p-h diagram
- [ ] `CSL-0324` zeotropic_hp_propane_isobutane · **A** ★ · cycle; sectioned profiles with the glide (no saved diagram for a mixture)
- [ ] `CSL-0039` high_temp_heat_pump_pcm_storage · **A** ★ · heat pump and PCM storage; temperature levels
- [ ] `CSL-0251` high_temp_heat_pump_r245fa · **A** · cycle; p-h diagram of R245fa
- [ ] `CSL-0254` recuperated_brayton_hthp · **A** ★ · recuperated air cycle with molten salt; T-s from the entropies
- [ ] `CSL-0463` hthp_water_hot_water · **A** ★ · water heat pump; profile with the pinch; as `CSL-0465`
- [ ] `CSL-0464` hthp_zeotropic_hot_water · **A** ★ · zeotropic heat pump; profile with the pinch; as `CSL-0465`
- [ ] `CSL-0001` refrigeration_cycle_simple_compressor · **A** · cycle; p-h diagram of R22
- [ ] `CSL-0015` refrigeration_cycle_basic_r134a · **A** · cycle; p-h diagram of R134a
- [ ] `CSL-0148` scroll_volume_ratio_cycle_r134a · **A** · cycle; efficiency against built-in volume ratio with the point
- [ ] `CSL-0209` r134a_water_cooled_condenser · **A** · cycle with cooling water; p-h diagram
- [ ] `CSL-0216` refrigeration_compressor_r22_r134a · **F** · two fluids side by side, bars
- [ ] `CSL-0222` r22_unloaded_cylinders · **A** · full and unloaded side by side; COP
- [ ] `CSL-0382` thermostatic_expansion_valve_bulb · **B** · valve in section with bulb and diaphragm, three forces as arrows
- [ ] `CSL-0420` water_condenser_evaporator · **A** · condenser, valve, evaporator; p-h diagram of water
- [ ] `CSL-0077` aircooled_chiller_refsim · **A** · chiller with air condenser and water evaporator; p-h diagram
- [ ] `CSL-0212` reverse_brayton_intercooling · **A** · air cycle with intercooler; T-s from the entropies
- [ ] `CSL-0319` r22_chiller_r407c_heat_pump · **A** · two machines coupled at the condenser of the first; two p-h diagrams

### Solar

- [ ] `CSL-0083` parabolic_trough_loss_correlations · **H** · receiver in section; loss against temperature for the collectors
- [ ] `CSL-0129` parabolic_trough_collector_discretised · **C** ★ · trough and receiver in cells; oil, glass and absorber temperature along the collector
