# A finite mirror can remember when a photon reflected
Working manuscript section M01 • 6 December 2026 (Eastern)

**Question.** Can a local receiver recover 99% quiet matched-mode capture by reading the returned partner of a same-bin pair? The finite-source study found 0.284992 with the partner discarded and unity with an ideal mirror and perfect erasure. We retain its four bin weights and replace its mirror with a quantum oscillator. We evaluate a microscopic subassembly. We do not rerun the 128 accelerated laps.

**Apparatus and scale.** The source prepares a sum of same-bin left–right photon pairs with amplitudes sqrt(p), where p=(.4,.24,.144,.216). Four orthogonal memory addresses store the direct signal until the partner has returned. A local four-mode Fourier analyzer measures the partner. The outcome selects a phase correction on the stored signal before a matched-mode projection. All four outcomes count. The support supplies a harmonic potential with frequency Ω and mass M. For incident photon energy E the impulse approximation gives Q ≈ 2E/c in the mirror rest frame. The zero-point momentum and oscillator phase between adjacent reflections set the two independent scales η=Q/sqrt(2MℏΩ) and θ=ΩΔτ. Δτ refers to contacts on the mirror, distinct from adjacent return arrivals at the receiver. The prior quiet construction compressed receiver arrivals by a factor of 39 relative to the direct bins. We assume this bandwidth is available. Local memory dephasing multiplies bin-pair coherence by exp(−d|i−j|), realizable by independent Gaussian phase increments of variance 2d. The four-mode storage, phase correction, flat background, gap and trap are inputs.

**Prediction.** At a common read encounter the mirror branches are coherent states with amplitudes α_j=iη exp(ijθ), up to a shared rotation. Tracing the oscillator multiplies bin coherence by G_ij=exp(α_i α_j*−η²). A Fourier outcome adds a known linear phase which cancels under feedback. The predicted capture is the real sum of p_i p_j G_ij exp(−d|i−j|). The branch overlaps arise from unitary kicked-oscillator mechanics. No adjustable visibility enters the zero-dephasing grid.

| η | θ=π/6 | θ=π/2 | θ=π |
|---:|---:|---:|---:|
|0.15|0.992629|0.979208|0.978169|
|0.50|0.914275|0.792123|0.804789|
|1.00|0.653516|0.413228|0.571016|

**Controls and falsification.** Only 1/9 frozen configurations reaches 0.99 with coherent storage. At d=0.02, 0/9 reach threshold and the best gives 0.967925. These are grid counts, not sampling probabilities. Every Fourier outcome has probability 1/4. Discarding its label gives 0.284992 in all cases. At θ=2π the oscillator returns to the same branch state and coherent capture is unity even for η=1. Finite mass alone therefore does not require a loss. At θ=π, even and odd bins end in two distinguishable states with overlap exp(−2η²), giving (p_even²+p_odd²)+2 p_even p_odd exp(−2η²), with p_even=.544. Each branch has the same mean deposited energy Q²/(2M)=η²ℏΩ. Equal recoil energy does not certify equal mirror records.

**Can better electronics correct it?** Taking the absolute value of each term bounds capture after arbitrary diagonal phase corrections. At η=1 and θ=π/2 the ceiling is 0.497129. On both held-out grids the ceiling leaves the pass counts unchanged. This supplementary bound excludes phase offsets alone as the explanation for the failures. A joint measurement of the mirror would be a different experiment.

**Energy and interpretation.** The oscillator impulse is an effective externally driven unitary. We have not subtracted the deposited energy from a propagated photon spectrum or paid for trap preparation, switching, addressing and reset. Thus compatibility with the earlier total reserve of 0.00013 material-energy units is unresolved. The Fourier measurement and feedback require a physical implementation. This experiment supplies a falsifier for one proposed readout under specified quantum mechanics. It neither extracts an interval from event order nor establishes a gravitational mechanism.

**Reproducibility map.** From the archive directory run the commands below with Python 3.12 and NumPy 2.3.5. All 48 rows, including wrong-sign, randomized-sign, dropped-label and full-record controls, are in results.csv. The fully recorded control is the analytical diagonal-state value. bounds.csv contains the supplementary ceilings. The numbered Fock-state expansion truncated at 32 levels reproduced every analytic overlap to 3.35e−16 or better. All reduced states passed positivity and trace checks. There is no random seed; each branch and outcome is summed. The archive includes the pre-execution protocol and its digest.

    sha256sum -c manifest.sha256
    python mirror.py
    python bounds.py

**Next geometry comparison.** Change the source mass and hold out both radii and masses. Freeze the source update, clock coupling, probe response, calibration, tolerances and null controls before scoring. Compare differential clock rates and radial relative acceleration to the static weak-field limit. Include a second probe species and a coupling-change counterexample. Track which inputs fix length, energy and clock scales. Agreement obtained by assigning a potential-dependent lapse or common probe response is conditional. Derivation of the 3+1 Einstein equations, spatial curvature and gravitational radiation remains open.
