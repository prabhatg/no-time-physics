# Laboratory proposal · reconstruct the unseen pair

**First choice.** Look for tagged photon–deuteron records with measured proton four-momenta and neutral veto information. Start with a feasibility study of existing records before requesting beam time. [Photodisintegration at 240–320 MeV](https://doi.org/10.1103/PhysRevLett.22.430) establishes the ordinary channel in the energy range. It does not establish that suitable raw data, veto coverage or the required sensitivity exist.

## Two thresholds from one interaction

Use a stationary deuteron, a tagged photon and a reconstructed proton. The portal allows a virtual neutron to convert, giving

$$
\gamma+d\to p+\bar X+\bar X+\chi,\qquad
W^2=(k_\gamma+p_d-p_p)^2.
$$

The visible proton carries the original electric charge. The final baryon number decreases by one and D decreases by two. This is a laboratory change in baryon number conserving C. The free continuum begins at $W_0=2m_0$ for a negligible spectator mass. The minimum beam energy is

$$
E_{\gamma,\min}=\frac{(m_p+W_0)^2-m_d^2}{2m_d}.
$$

Use the 2022 [CODATA masses](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) in MeV. The observable eliminates halo density and velocity. It does not eliminate the hadronic matrix element, phase space or the strength of the coupling.

|Interpretation|Free continuum threshold W in MeV|Beam threshold in MeV|
|---|---:|---:|
|No free neutron conversion, lower boundary|939.565|2.226|
|No isolated bulk emission, upper boundary|1150.728|225.526|
|One-direction abundance, most permissive minimum|1600.641|780.587|
|Early equilibrated abundance at 28/79, minimum|1749.224|987.600|

The latter two are lower limits, not predicted peaks. At 250 and 300 MeV the observable missing mass extends to 1172.59 and 1216.56 MeV. A second setting near 1.2 GeV reaches 1893.58 MeV with substantially greater backgrounds. There is no finite upper edge for the unstable, unconstrained-mass alternative. An identified edge between 1151 and 1600 MeV would contradict both limiting assignments under their stated conditions. An edge in the low range cannot by itself establish stability, charge transfer or dark matter. A different invisible final state can mimic the onset. Require consistent invariant mass across beam settings, the same target dependence and an independent baryon-number test.

For a smooth nonzero hadronic factor, s-wave scalar pair, no threshold pole and a massless spectator with one spinor factor in the amplitude, the three-body spectrum at fixed W is proportional near threshold to

$$
\int_{4m_0^2}^{W^2}ds\ (W^2-s)^2\sqrt{1-4m_0^2/s}/W^2
\ \propto\ (W-W_0)^{7/2}.
$$

One power comes from recoil phase space and one from the spectator spin sum. This is a soft onset. A nearby neutron propagator pole, rescattering, another bound state or a massive spectator changes the template. Avoid the endpoint of proton phase space. [Numerical check](lab.log) tends to 3.5. No assumption of a narrow peak.

## Measurement and decision rule

1. Blind the signal region during response calibration. Measure the neutron peak in ordinary breakup at each setting, absolute proton acceptance, photon energy, coincidence timing and the probability for extra neutral and charged particles to escape detection. Seek resolution below 10 MeV and absolute mass bias below 5 MeV, design goals to be demonstrated with data.
2. Use empty targets, hydrogen, off-time tags and pion-enriched samples. Model neutral pion losses, radiative tails, rescattering and accidental coincidences. The lower edge can coincide with the neutron peak. Report that region as unresolved if tails dominate. A single impulse graph does not supply a gauge-invariant deuteron rate. Include nuclear currents and detector response before any interpretation.
3. For an illustrative first search, freeze ten contiguous 25 MeV missing-mass bins from 950 to 1200 MeV at 300 MeV beam energy. Use a disjoint pilot to qualify an upper bound on backgrounds in each bin. Preserve vetoed and missing counts per tag. If the envelope cannot be guaranteed, recompute the test with nuisance uncertainties and new held-out exposure. The second beam range requires its own confirmation plan.
4. Conditional on Poisson counts and true background at most one per bin, flag six or more in any bin. Bonferroni family size is at most 0.00595. At least **13.11 accepted mean signal events in one bin** guarantee power 0.99 even at zero background. For a ceiling of ten background events the threshold is 22 and 34.36 expected signal events suffice. These are detection powers, not precision on an edge. A background interval estimated from data must spend error probability too. At illustrative integrated luminosity 1 inverse picobarn and 20% efficiency the first target needs about 65.5 picobarns in one bin. No achieved rate is asserted.
5. A null sets a cross-section limit after efficiency calibration. It cannot reject an arbitrarily weak portal. Without a calculated cross section, event distribution and calibrated nuisance model **no finite exposure guarantees a decisive test of all couplings**. A halo search additionally needs a surviving mass and flux distribution. The relative density perturbation in [history.md](history.md) is the complementary cosmological test if a source spectrum is supplied.

## Independent low-cost analogue

Retain the [LAW-0465 gas protocol](../LAW-0465/bench.md). At fixed final attraction launch wavelengths with wave-number ratio 4/5, using 10 and 30 ms ramps. Predicted long-to-short amplitude ratios are 0.896 and 1.442. Under the earlier Gaussian log-error bound of 0.20 and systematic budget 0.03, use 24 paired blocks at 30 ms and 441 at 10 ms for the reversal, with joint size at most 0.01 and conditional power above 0.99. [Recalculation](lab.py). This tests formation history only. No baryon production, sterile emission or cosmological yield is inferred.
