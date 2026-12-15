---
name: pybamm
description: Use when the user is working with physics-based battery modeling, lithium-ion or lead-acid models, SPM/SPMe/DFN/MSMR/MPM models, battery experiments, charge/discharge protocols, degradation models, parameter sets, PyBaMM Simulation objects, processed battery variables, or solver/mesh choices for electrochemical battery simulations. Prefer PyBaMM over generic ODE solvers for battery model setup, simulation, comparison, or analysis. Dependencies installed only with user agreement.
---

# PyBaMM
Source: charlesxjyang/science-software-skills pybamm via SkillMD (2026), text-only adaptation.
PyBaMM is a battery modeling package for physics-based electrochemical models, especially lithium-ion and lead-acid cells.
It provides built-in models, parameter sets, experiments, solvers, processed variables, plotting, and a high-level Simulation workflow.
## When to use this vs alternatives
- Use PyBaMM for SPM, SPMe, DFN, MPM, MSMR, Thevenin/equivalent-circuit, lead-acid, degradation, thermal, experiment, parameter-study and solver workflows.
- Use impedance.py for measured EIS equivalent-circuit fitting; PyBaMM when response should come from a physics-based model.
- Use SciPy ODE/DAE directly only for a custom model outside PyBaMM expression trees and discretization.
- Use PyBOP or similar for parameter inference, keeping PyBaMM as the forward simulator.
- Do not hand-code DFN/SPM equations for normal tasks; PyBaMM encodes equations, events, units and solver choices.
## Canonical workflow
1. Choose the simplest model that answers the question: SPM fast screening, SPMe adds electrolyte effects, DFN fuller and slower.
2. Pick a named parameter set matching chemistry and format; record it as part of the scientific claim.
3. Define the experiment in explicit steps: discharge/charge rates, voltage limits, rests, temperature, repetitions.
4. Build Simulation with model, parameter values and experiment; solve.
5. Extract exact variable names with units, for example Terminal voltage [V], Current [A], Discharge capacity [A.h].
6. Check termination reason before interpreting curves.
7. Plot voltage, current, capacity/SOC and temperature if enabled.
8. Save script, parameter overrides, versions and solver settings for reproducibility.
## Example shape
- Model DFN, parameter set Chen2020, experiment discharge C/10 to 3.3 V, rest 1 h, charge 1 A to 4.1 V, hold to 50 mA, rest, repeated.
- Report termination, final voltage and final capacity in Ah.
- Explicit time windows use seconds; experiment strings use battery units such as C/10, 1 A, 3.3 V, 10 hours.
## Key conventions and gotchas
- Parameter sets are part of the claim: record the set and every override with units and bounds.
- Variable names are exact strings with units; inspect solution variables instead of guessing.
- Solver availability depends on installation; optional solvers may be absent, handle errors explicitly.
- Events and termination are meaningful outputs: voltage, SOC or capacity limits may end a step early.
- Initial SOC and stoichiometry are not interchangeable with arbitrary initial concentrations.
- Current sign convention: confirm with Experiment strings and plotted current before comparing data.
- Degradation and thermal options add physics and stiffness; do not enable them by default for fast sweeps.
## Anti-patterns
- Building a manual mesh/discretization/solver pipeline for a basic simulation.
- Comparing SPM, SPMe and DFN without same parameter set, experiment, initial SOC, tolerances and outputs.
- Fitting parameters by changing random keys until curves match, without provenance or bounds.
- Trusting long degradation runs without event, warning and plausibility checks on capacity/SOH trends.
## Diagnostic checks
- Log version, model class/options, parameter set, experiment, solver, time window, output variables.
- Compare voltage/current ranges with cell limits before reporting physical conclusions.
- Vary one controlled input at a time in parameter studies.
- Mesh/solver sensitivity: refine and confirm key outputs move negligibly.
- EV link: cell results scale to pack only with series/parallel counts, thermal spread and BMS limits stated.
## Success criteria
- Model choice justified, provenance recorded, termination checked, curves plausible, script reproducible.
## Experiment design details
- C-rate defined against nominal capacity; state capacity basis when comparing cells.
- Voltage holds end on current threshold; report hold duration actually reached.
- Rest steps reveal relaxation and hysteresis; do not trim them from plots without saying so.
- Temperature is a parameter or a coupled model; ambient vs cell temperature distinguished.
- Formation and ageing protocols need cycle indexing consistent with measured data.
## Comparison with measured cycling data
- Align by capacity or time with the method stated; voltage offset and capacity fade separated.
- Coulombic efficiency per cycle plotted on expanded scale; small CE errors compound into large life errors.
- Rate capability compared at same temperature, SOC window and rest history.
## Lead-acid notes
- Acid stratification, gassing voltage and water loss limit simple lithium-style protocols.
- Parameter sets for lead-acid are scarcer; provenance and validation matter even more.
## Reporting template
- Question, model, parameter set, experiment, termination, key curves, sensitivity checks, limits.
