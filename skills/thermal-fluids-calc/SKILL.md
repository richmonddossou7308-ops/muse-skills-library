---
name: thermal-fluids-calc
description: Thermal-fluids design calculations — pipe and duct pressure drop and pump head, heat exchanger rating and sizing (LMTD / epsilon-NTU), fin design, and fluid properties. Use when the user asks about pressure drop, pump sizing, heat exchanger duty or area, cooling fins, or properties of water, air, refrigerants, or oils. Do not use for two-phase detailed design or safety relief sizing.
---

# Thermal-Fluids Calculator
Source: BaratiLab/mechanical-engineering-skills (MIT, 2026), text-only adaptation; use CoolProp if available, otherwise stated property tables, never remembered values without a source.
## Workflow
1. Classify: internal flow, heat exchanger, extended surface (fin), or properties only.
2. Convert all inputs to SI and state conversions (L/s to m3/s, inch pipe to inside diameter in m).
3. Get properties at the right temperature: mean bulk temperature for heat exchangers, film temperature where the correlation requires it.
4. State density, viscosity, cp, conductivity and Prandtl number with their temperature.
5. Calculate with the formulas below, showing Reynolds number and regime.
6. Check energy balance, temperature cross, velocity reasonableness and pressure-drop magnitude.
7. Report assumptions, results table, checks, and a recommendation with margin.
## Pipe flow
- Velocity V = 4Q/(pi D^2); Re = rho V D/mu.
- Laminar Re < 2300: f = 64/Re. Turbulent: Haaland or Moody with stated roughness epsilon/D.
- Darcy-Weisbach: delta_p = f (L/D) rho V^2/2 + sum K x rho V^2/2 for elbows, valves, entrance, exit.
- Pump head H = delta_p/(rho g) + static lift + exit velocity head if applicable.
- Typical minor-loss K: regular 90 degree elbow about 0.9, gate valve open about 0.15, globe valve about 10; state values used.
- Sanity: water in pipes usually 0.5-3 m/s; much higher means noise, erosion and large delta_p.
## Heat exchangers
- Duty q = mh cph (Thi-Tho) = mc cpc (Tco-Tci); the two sides must close within a few percent.
- LMTD method when all four temperatures are known: q = U A F delta_Tlm.
- Epsilon-NTU when outlet temperatures are unknown: Cmin, Cmax, Cr, NTU = UA/Cmin, effectiveness from the correct arrangement correlation.
- Typical U ranges must be stated as ranges (water-water plate high, gas-gas low); fouling margin 10-25 percent on area.
- No temperature cross in a simple exchanger; if computed, the inputs or arrangement are wrong.
- Automotive link: radiator and oil cooler are crossflow exchangers; air-side resistance usually dominates, so fin area matters more than tube area.
## Fins
- Straight fin: m = sqrt(h P/(k Ac)); efficiency eta = tanh(m Lc)/(m Lc) with corrected length Lc = L + t/2.
- Fin heat rate q = eta h A_fin (Tb - Tinf); overall surface efficiency when fins plus prime area both count.
- Check Biot-type assumption: fin thin and k high, otherwise 1-D model is weak.
## Worked example pattern
- 50 m of 52.5 mm ID steel pipe, 4 L/s water at 20 C, sum K = 3.2: compute V, Re, f, friction and minor losses separately, then head in metres.
- Exchanger: mh 0.5 kg/s, mc 0.8 kg/s, Thi 80 C, Tci 15 C, UA 2500 W/K: rate with epsilon-NTU, report both outlet temperatures and q.
## Success criteria
- Properties sourced at a stated temperature, Re regime named, energy balance closed, margin and fouling stated, recommendation is a purchasable size.
## Property and correlation discipline
- CoolProp names: Water, Air, R134a, R1234yf, Nitrogen, CO2, glycol mixtures as incompressible blends; verify the name exists before use.
- Refrigerant properties near saturation need pressure and quality, not temperature alone.
- Oil viscosity changes strongly with temperature; a room-temperature value ruins a cold-start pressure-drop estimate.
- Air at high temperature or pressure: check compressibility before using incompressible formulas.
- Duct flow: hydraulic diameter for non-circular sections, roughness of galvanized steel stated.
- Natural convection: state the correlation and its Rayleigh range; do not borrow a forced-flow coefficient.
- Radiation: include it when surfaces are hot or emissivity high; q = epsilon sigma A (Ts^4 - Tsurr^4), temperatures in kelvin.
## Automotive cooling example
- Radiator duty from engine heat rejection estimate, coolant flow, air flow and approach temperatures.
- Check coolant-side and air-side balances separately; the smaller capacity rate limits effectiveness.
- Fan operating point is where fan curve crosses system resistance curve, not the fan free-delivery flow.
- Thermostat, cap pressure and boiling margin belong in the report for a vehicle cooling case.
## Reporting template
- Inputs and conversions, properties with temperature, regime numbers, results, checks, recommendation with margin.
- Check cavitation margin for pumps: available NPSH above required NPSH with margin stated.
- Insulation and heat loss from hot pipes estimated when energy cost or burn risk matters.
- Water hammer risk flagged for fast valve closure in long liquid lines.
- Fouling, scaling and corrosion allowances revisited for local water quality.
