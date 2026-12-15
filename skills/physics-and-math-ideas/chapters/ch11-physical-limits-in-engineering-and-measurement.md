# Chapter 11: Physical Limits in Engineering and Measurement

## Core Idea
Earlier chapters deal with deep theory. This one collects the **applied** physics that decides what engineers and experimenters can do: limits that come from a conservation law, a geometry or a noise floor, and the habits that keep a measurement honest. In this model a good explanation names the limit first, then the engineering that works around it. Statements are established physics unless marked *general knowledge* or *(position)*; project-specific numbers are left out, and any figure given is an order of magnitude to re-check.

## 11.1 Energy carriers and chain efficiency
- **Thesis**: compare energy options along the **whole chain**, from source to useful work, not at the last step.
- **Mechanism**: electricity charged into a battery and drawn out loses little at each step; hydrogen made by electrolysis must also be compressed or liquefied, stored, moved and converted back (fuel cell or engine), and every step takes a share, so the round trip delivers a clearly smaller fraction than the battery route. Hydrogen is a **carrier and store**, not a primary source: it is "green" only if the electricity that split the water was renewable, while hydrogen made from methane is a fossil route. Its niches follow from the losses: absorbing surplus energy that would otherwise be wasted, long-duration storage, and heavy or long-range uses (ships, aircraft, freight) where batteries weigh too much.
- **Trade-off**: low round-trip efficiency against energy density by mass and refuelling time.
- **Does not hold when**: the hydrogen is a by-product that would be vented, or the energy used to make it was surplus with no alternative use; then the loss is not the relevant cost. Links to ch06 (second law).

## 11.2 The Betz limit and why turbines are big
- **Thesis**: a wind turbine cannot extract more than 16/27 (about 59.3%) of the wind's kinetic power passing through its rotor, in the ideal case.
- **Mechanism**: from momentum conservation, if the rotor stopped the air completely, no air would flow through; if it did not slow it, no energy would be taken; the best compromise slows the wind to a third of its upstream speed, giving the 16/27 bound. Power scales with the swept area (radius squared) and with the **cube** of wind speed (*general knowledge*), so longer blades and taller towers (stronger, steadier wind) pay off sharply. Three blades are a practical compromise between efficiency, stability and cost. Site choice depends on measured wind over a period, not on a guess.
- **Trade-off**: bigger rotors raise structural loads, transport and cost.
- **Does not hold when**: turbines sit in each other's wake (the real limit for a farm is lower) or the wind is too weak or too strong to run.

## 11.3 How a solar cell is limited
- **Thesis**: a single-junction cell wastes photons that carry too little or too much energy for its material.
- **Mechanism**: a photon with less energy than the band gap is not absorbed; extra energy above the gap is lost as heat; this fixes a theoretical ceiling of roughly a third of incoming sunlight for a single junction (*general knowledge*; the exact figure depends on the gap and the spectrum). Stacking layers with different gaps (tandem cells) uses more of the spectrum and can pass that single-junction ceiling; cells wired in series add voltage into strings, and an inverter converts the direct current to alternating current. Material purity at the first stages of the supply chain decides quality later, since defects trap charge.
- **Trade-off**: tandem and other new structures add cost and durability questions.
- **Does not hold when**: a laboratory record is quoted as a field result: area, temperature, ageing and shading all lower real output.

## 11.4 Light in fibre, radio in air
- **Thesis**: guided light and shared radio spectrum have different physical ceilings.
- **Mechanism**: light stays inside a fibre's core by **total internal reflection** (it strikes the boundary beyond the critical angle and cannot leave); glass fibre carries far more data than copper over distance and is not disturbed by electromagnetic fields. Radio shares a medium and limited spectrum with all neighbours, so very high speeds in the home need a cable, not a stronger wireless signal. Satellite links in low orbit give lower delay than high orbit but need a clear sky view and have short contact windows per satellite, so coverage depends on many satellites handing over (*general knowledge*).
- **Trade-off**: fibre needs a physical route; wireless needs only a receiver.
- **Does not hold when**: the claimed speed ignores the weakest hop (router, device, backhaul).

## 11.5 Ranging by time: how satellite positioning works
- **Thesis**: positioning is a clock problem; a small time error becomes a large distance error.
- **Mechanism**: a receiver measures the arrival time of signals from several satellites; distance equals the speed of light times the travel time. One microsecond of error corresponds to about 300 metres, so the satellites need extremely stable clocks. Three signals fix three coordinates, but the receiver's own clock is cheap and wrong, so a **fourth** signal is needed to solve for the clock error. At this precision relativity matters: satellite clocks run differently from ground clocks because of both their speed and the weaker gravity (ch02), by tens of microseconds per day in total (*general knowledge*), which would add up to kilometres of error if left uncorrected.
- **Trade-off**: accuracy depends on clocks, geometry of the satellites and atmospheric delay.
- **Does not hold when**: the signal is blocked or reflected (urban canyons, indoors) or jammed; then the fix degrades or is wrong, and other sources are needed.

## 11.6 Guarding a discovery against bias
- **Thesis**: a claim is stronger when two independent experiments see it and when the analysis was fixed before the result was known.
- **Mechanism**: large particle experiments use detectors built in layers (tracking, calorimetry, outer muon layers), each type measuring a different property; superconducting magnets bend charged tracks so their momentum can be read. A **blind analysis** hides the signal region (or shifts the result by an unknown offset) until the method is frozen, so analysts cannot tune cuts toward the answer they hope for. A discovery was announced only after two independent experiments, with different designs, agreed. The same logic applies to any field with many possible analyses (see `scientific-thinking`).
- **Trade-off**: blinding and duplication cost years and people.
- **Does not hold when**: both experiments share the same assumptions, software or calibration; then independence is partly illusory (ch01.9).

## 11.7 Antimatter: same mass, opposite charge, one open question
- **Thesis**: each particle has an antiparticle with the same mass and opposite charge; when they meet they annihilate into energy.
- **Mechanism**: the standard model treats matter and antimatter almost symmetrically, yet the observable universe is made of matter. That **asymmetry** is an open problem (a proposed explanation is not an established one). Experiments compare properties of the two with extreme precision; a result that does not fit is valuable because it points to new physics, which is why the method matters more than any single number.
- **Trade-off**: antimatter is hard to make and store, so experiments are small and slow.
- **Does not hold when**: used as an energy source: the energy needed to make it far exceeds what it returns (*general knowledge*).

## 11.8 Quantum computers: complement, not replacement
- **Thesis**: a quantum computer can speed up specific problems, not run all software faster.
- **Mechanism**: qubits are fragile; interaction with the environment (decoherence, ch03.4) destroys the quantum state, so operations must be fast and errors must be corrected with many physical qubits per reliable logical one. Classical machines stay better for most tasks. A claim of advantage names a specific problem and is checked against the best classical method, not an old one.
- **Trade-off**: more qubits help only if error rates stay low.
- **Does not hold when**: a headline counts qubits without quality, error rate or algorithm.

## 11.9 Floating, flowing and scaling: buoyancy as a teaching case
- **Thesis**: lift equals the weight of displaced fluid, and that makes airships a clean example of a balance.
- **Mechanism**: a gas lighter than air gives lift in proportion to the volume it fills minus its own weight; ballast and gas release adjust altitude. Helium is not flammable, hydrogen is, which is why safety, not lift, drives the choice (*general knowledge*). Huge structures are explained with real images and concrete numbers, which make a limit felt.
- **Trade-off**: large volume means large drag and wind sensitivity.
- **Does not hold when**: heat or pressure changes alter the gas density faster than the controls can compensate.

## 11.10 Computing at scale is a physical object
- **Thesis**: a supercomputer is many ordinary parts working together, and its limits are power and heat.
- **Mechanism**: thousands of nodes, each with processors and accelerators, linked by a fast network; performance is measured in floating-point operations per second. Efficiency depends on infrastructure: cooling, pumps, power conversion and generators. "The cloud" is a building of physical machines with electricity and water needs.
- **Trade-off**: more nodes give more peak speed but raise the share of time spent communicating and cooling.
- **Does not hold when**: a peak figure is quoted for a workload that cannot use all the nodes at once.

## 11.11 Sound reproduction: sampling, bits, transducers
- **Thesis**: digital audio is limited by sampling rate, bit depth and, most of all, the transducers at the end.
- **Mechanism**: sampling at more than twice the highest frequency captures it (*general knowledge*); bit depth sets the noise floor; **lossless** compression restores the exact data, **lossy** compression discards what is judged inaudible. In the playback chain the loudspeakers usually change the sound more than other components. Object-based audio places sounds in space rather than in fixed channels.
- **Trade-off**: higher formats use more storage and bandwidth for gains many listeners cannot detect (*position*).
- **Does not hold when**: the listener, room or source recording is the weak link; improving a format changes nothing then.

## 11.12 Explaining applied physics honestly
- **Thesis**: the explanation should be vivid without becoming wrong.
- **Mechanism**: analogies work when stated as analogies (a dish that focuses signals, a glass that rings at its own frequency, building blocks for particles, a sieve for detectors); put **safety first** for any hands-on suggestion. For solar observation, use only eye protection certified to the relevant standard for direct viewing, never improvised filters, and follow the manufacturer's rule for the partial and total phases of an eclipse; do not look at the sun through unfiltered optics. Give figures as estimates tied to an official source, and do not present speculation about controversial events as fact. Correct earlier mistakes in the open; geoscience and engineering explanations benefit from simplifying without simplifying into error.
- **Trade-off**: more caveats make a script less punchy.
- **Does not hold when**: the audience needs only the headline; then give the one-sentence version and offer the detail.

## Quick checks
- Which limit applies: conservation law, geometry, noise or material?
- Is the quoted efficiency for the component or for the whole chain?
- Is it a theoretical ceiling, a laboratory record or a field result?
- Were the analyses fixed before the data were seen? Are the experiments independent?
- Does the explanation carry its evidence level and a safety line where needed?

## Handoffs
- Evidence, bias and replication: `scientific-thinking`.
- Memory, power and heat inside a computer: `pc-hardware-fundamentals`.
- Distributed-systems and operational lessons from physical systems: `software-architecture` ch26.
