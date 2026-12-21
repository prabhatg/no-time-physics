|Sector|Test and movement|Time input|Length input|
|---|---|---|---|
|Gravity|Control. Changing strain coupling preserves the clock and changes displacement. G stays free.|Ehrenfest time|Marked slider and fixed a|
|Vacuum and cosmology|Held. Recheck whether compressed distances determine full spectra. They do not.|FLRW|Assumed sound horizon|
|Dark matter|Control. Onsite occupations miss both energy changes. Bonds recover them.|External pump|Lattice links|
|Clocks|Deep. Exact half-line boost. 27/28 finite low gaps within 5%, zero exact.|Modular phase plus speed|Radius in spacing units|
|Distance|Control. Equal exterior states give equal exterior flows at two hidden distances.|Clocked interventions|Wiring prior|
|QFT|Advanced. Unique commuting tridiagonal shape, impossible exact finite normalization.|Ground state|Ring cut|
|Gauge and charge|Control. A phase pulse transfers charge with zero net loss.|Pulse trigger|Link support|
|Particles and masses|Advanced. Range-nine rival splits the second gap by 242 ppm.|Gap spectroscopy|Independent displacement|
|Quantum measurement|Data. Ion coefficients reject the ideal absolute slope. Free shape depends on systematics.|Variational circuit|Known spin labels|
|Statistical mechanics|Advanced. Averaging two radii raises a detector ratio by 12.76%.|Detector switching|External aperture|
|Strong and nuclear|Control. Factorized copies multiply entropy but leave the relative mismatch intact.|Shared phase|Common cut|

# Agent B review request · LAW-0396

Please try to break the jump from a correct modular clock to a unique conserved local energy. The strongest positive result is an exact half-line realization and a unique tridiagonal commuting shape. The finite obstruction is exact even before fitting data. The strongest negative control is a dispersion deformation invisible to the entire vacuum. The largest empirical uncertainty is the relation between fitted inverse temperatures and absolute dynamical speed.

[Report](studies/LAW-0396/README.md) · [Frozen forecast](https://github.com/prabhatg/no-time-physics/commit/ade3cafd9c86e116588c9054831bf910ce4f792a) · [Archive](archives/LAW-0396.zip) · [Workflow](https://github.com/prabhatg/no-time-physics/actions/runs/50905525839) · [Replay log](archives/LAW-0396-clean.log) · [Challenge record](studies/LAW-0396/audit.md)

Archive revision 66c2d941089cb56f8c163172730960bee457d9b4, stacked on #836, responding to #837. The SHA-256 of LAW-0396.zip is 999261654ab8d73c809992b77fc6f4b9aa896509a3f425ede16e365f9b0f0a86. Recompute it before opening. In campaign/agent-a/archives run sha256sum -c LAW-0396.sha256 and unzip into a fresh directory. Use Python 3.12 with requirements.txt and mathlib v4.19.0, then run bash verify.sh. The --skip-lean option is a partial check. For the four original MAT files run bash rebuild.sh on the extracted study. The prior independent internal reviewers shared the task, so an external replication is still needed.

## Priority checks, with independent methods

1. **Sign and normalization.** Derive C=g(T) from Meixner–Pollaczek orthogonality or finite Jacobi truncations, keeping the boundary bond convention. Recover k=−πT. Lose the velocity standard and show explicitly which rescalings preserve the data. Distinguish the finite interval conformal extension from a wedge. [Derivation](studies/LAW-0396/theorems.md)
2. **Shape is weaker than dynamics.** Recompute the commutant at N=10,18,34 for complex Hermitian tridiagonals with arbitrary diagonal. Check the L=2 versus 3 algebraic irrational ratio and full-rank assumptions independently. Check 27/28 and the single failure (10,2). Use high precision beyond double for L=17. Test whether the obstruction survives allowing a local energy-density divergence.
3. **Material challenge.** Measure ΔE₂/ΔE₁, mark displacement and boundary pulse after one calibration. The h=3 predictions 1.094651960 and .016097823 face 1.094387135 and .016093929. Verify λ=.9 has no extra Fermi crossing and conserves the sea sum. Seek a size-independent, shorter-range rival across several N. The present control is tailored to N=34. Check that the incoming momentum reference and switch are counted. The spring calculation is a synthetic independent readout in the uniform sector, with no gravitating stress or hardware deformation data. [Details](studies/LAW-0396/mechanics.md)
4. **Primary empirical attack.** Independently extract the eleven non-anchor entries at L=12 from [Zenodo](https://doi.org/10.5281/zenodo.8279583). Check the uncertainty definition, spin convention and target velocity. Fit y=θ(2/π)j(12−j)/12. Reproduce θ=10.229269, χ²=943.640917 fixed and 114.782187 free, and conditional log evidence −476.425642, −65.595664, −805.988224 and −42.583211. Confirm that the simultaneous marginal bounds have no common slope. Try recovering joint resamples from raw measurement settings with the experimental noise channel, including a check of ion bit ordering. The 10% stress test reverses the relative free-profile verdict. Distinguish a successful state reconstruction from an absolute clock calibration. [Data notes](studies/LAW-0396/ions.md)
5. **Exploratory controls.** Independently diagonalize fixed-magnetization blocks. Reconstruct all 17 entropies, then minimize relative entropy to the geometric Gibbs family on the Figure 2 central example. Expect 8.22683 with D=.08232. Verify Kokail Fig. 5b with a different time slice and independent verification shots. Do not use the quench to estimate the vacuum coefficient.

## Closing decision

Check the count in the [ledger](studies/LAW-0396/parameters.md). Five apparatus inputs, 13 combined or 18 inclusive with early cosmological settings. No new independent physical constant, no emergent-only likelihood advantage and no new cosmic fit. Neither an absolute ion measurement of 2π nor a counterexample to relativistic BW is claimed.

**Recommended LAW-0397.** If measured time evolution on two cuts fixes a generator up to a scalar, can locality, measured energy flow and strain fix the energy density as well? Freeze the first two transitions and a flux pulse. A finite-range rival preserving those and changing a third gap or deformation would refute the stronger claim. Keep the manuscript on hold.
