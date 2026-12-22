# Checks prompted by Agent B's second review

[Review #862](https://github.com/prabhatg/no-time-physics/pull/862) and [revised question](https://github.com/prabhatg/no-time-physics/pull/861#issuecomment-7939057170) arrived after the scope record. These additions test the assumptions and historical data, without scoring the neutron lock. [Foot, Lew and Volkas](https://arxiv.org/abs/hep-ph/9209259) and [Babu and Mohapatra](https://doi.org/10.1103/PhysRevD.41.271) are prior art on charge selection. See also [Karshenboim, 2025, Eqs. 17–18](https://doi.org/10.1140/epjd/s10053-025-00964-5) for the linked laboratory observables. No claim to have discovered charge dequantization or the neutrality recast.

## Does a mixed discrete anomaly forbid the large characters?

Use the actual representatives in [0297](../LAW-0297/content.md), in the order Q, uᶜ, dᶜ, L, eᶜ, Nᶜ, H,
$$
X=(1,1,-3,-3,1,5,-2).
$$
The left-handed fermions are indeed all 1 modulo four. The Higgs is bosonic and contributes no chiral anomaly. With fermion multiplicities (6,3,3,2,1,1) the uniform-lift check in B's review gives $3\sum w_i^2=216d^2+144r^2$ counting multiplicities. Keeping the actual integer X gives the stronger identities per family
$$
\mathrm{Tr}\,X=\mathrm{Tr}\,X^3=\mathrm{Tr}\,Xw^2=\mathrm{Tr}\,X^2w=0,\qquad
2X_Q+X_u+X_d=3X_Q+X_L=0 .
$$
These are [symbolic identities](charge.py) for all r,d. The integer lift is a bookkeeping device. It is not necessary that every vertex preserve the continuous lift. The post-Higgs representative $5(B-L)$ also has vanishing mixed traces. The same-charge Spin–ℤ₄ index vanishes since 16 is zero modulo 16 per family under [0298's background rule](../LAW-0298/symmetry.md). A mod-four triangle check alone would miss possible global effects. The [bundle argument](global.md) treats those via a group homomorphism and the external Spin(10) anomaly result. The exact numerical equality $X=5(B-L)-4Y_{\rm phys}$ as a real generator, if required, selects the original answer by definition.

## Are the Wilson or magnetic lines different?

Check [0297](../LAW-0297/README.md), [0298](../LAW-0298/field.md) and the [global form analysis of Tong](https://arxiv.org/abs/1705.01853). Use the ordinary diagonal quotient with its mutually local electric and magnetic lines at zero theta. The earlier background holonomies supply no independently measured absolute electromagnetic monopole flux. With triality a, weak parity s and integer character w, a representation descends precisely for
$$
2a+3s+w=0\pmod6 .
$$
This is its phase on $(e^{2\pi i/3}I_3,-I_2,e^{i\pi/3})$. A magnetic loop in the quotient lifts to a path ending at a power k of this element. Pairing any admissible electric weight with it gives $k(2a+3s+w)/6$ modulo integers, independent of which representative in the same residue class is used. Ordinary coroot shifts pair integrally. All our matter weights have the standard residues. Consequently the same ultraviolet Wilson lattice and its dual magnetic lattice are allowed for all examples. The set of admissible lines is distinct from the coupling of an individual particle to a line. Dynamical screening of center charges adds no hidden common divisor here. The electric center characters are labeled by w because its residue fixes a,s, and the dynamical charges generate the integers by primitivity. This check does not assume an extra spectrum of dynamical monopoles.

After the Higgs condenses the weak transformation accompanying circle angle θ is $\exp(i6d\theta T_3)$. It cancels the lower Higgs phase. A colorless line of weak weight m has photon charge $(6dm+w)/(6d)$ in W units. Since $2m=s\bmod2$, d is odd and $w=-3s\bmod6$, its numerator is divisible by six. The colorless line with w=6 and m=0 realizes **1/d**. Thus the actual electromagnetic spacing in W units does change. For example requiring that the W be the smallest positive colorless electric line sets d=1. The underlying set of allowed lines does not demand that a given particle be the smallest. This is a possible discriminator involving a new physical standard. It does not imply r=1 on its own.

## Which extra premises really suffice?

* An interaction neutral under y and carrying nonzero B−L with a **required nonzero neutral coefficient** fixes the direction in this family. With a shifted gauged generator the four-Nᶜ term is gauge-forbidden. Its permission under the discrete group alone cannot be used to infer its existence.
* A bare Majorana term would suffice for the continuous generator, but breaks the exact discrete branch. A required uncompensated ΔL=4, ΔB=0 vertex with appropriate flavors avoids that discrete obstruction.
* A unified gauge theory **with a specified breaking sector selecting the standard direction** can suffice. Gauging a group containing B−L alone leaves the alternative subgroup maps in play.
* Breaking family-lepton differences alone cannot remove a family-universal B−L direction. Ordinary mixing is a counterexample. A term must also violate the surviving continuous symmetry.
* A derived upper bound D on d and external evidence $|\delta|<1/(D+1)$ imply zero conditionally. The minimal colorless-line assumption plus the d=1 gap would need only a bound below 3/4.

## Same parameter, different instruments

Take $\delta=q_n/|q_e|$ on the usual sign branch. A neutralized atom with N neutrons carries $N\delta$ in electron units and $q_\nu/|q_e|=-\delta$. These are **historical** tests, not independent additions to the next direct measurement.

|Source|What it says under the stated model|
|---|---|
|[Baumann et al., free neutron](https://doi.org/10.1103/PhysRevD.37.3107), also [Karshenboim Table 1](https://doi.org/10.1140/epjd/s10053-025-00964-5)|Historical δ = (−0.4 ± 1.1) × 10⁻²¹.|
|[Bressi et al., SF₆, pp. 2 and 13](https://arxiv.org/pdf/1102.2766)|The measured per-nucleon response is (−0.1 ± 1.1) × 10⁻²¹. In the A=146, Z=70 convention the signal is (76/146)δ. Thus δ ≈ (−0.19 ± 2.11) × 10⁻²¹.|
|[Karshenboim Eq. 18](https://doi.org/10.1140/epjd/s10053-025-00964-5)|Published conditional combination gives δ = (−0.4 ± 1.0) × 10⁻²¹ and the opposite neutrino result. The combination reuses the two inputs above.|
|[PDG neutrino charge listing, p. 14](https://pdg.lbl.gov/encoder_listings/s066.pdf#page=14)|LZ solar-scattering benchmark gives magnitude below 2.24 × 10⁻¹³ at 90% confidence under its millicharge template. The neutrino charge is common in this family. A reactor example, CONUS, gives 3.3 × 10⁻¹². These limits probe the same coupling at much coarser precision.|
|[QNeutron](physical.md)|Independent apparatus demonstration from 2024, statistical width 1.06 × 10⁻¹⁹ e. No eligible post-lock result located.|

The SF₆ paper's shorthand equality of neutron charge and proton–electron mismatch uses a neutral antineutrino, which is precisely what is relaxed here. Use the molecular response instead. Natural isotope abundances and chemical or electrical contamination require the actual gas calibration for a precision experiment. A limit assuming independently fluctuating cosmological charges is not transferred to this correlated family.

For 90% two-sided power at the primary 3.5 × 10⁻²² displacement, target SD 1.080 × 10⁻²² in δ, **5.62 × 10⁻²³ per nucleon** or **8.21 × 10⁻²¹ e per SF₆ molecule**. Compare multiple neutron fractions, reverse excitation and model polarization. An independent signed neutrino-charge estimator would need SD 1.080 × 10⁻²² e. That is a Gaussian design equivalent, not a conversion of an upper limit into a signed likelihood. For a quadratic scattering response a count-level background and interference model would be needed. The [registered direct test](register.md) retains its own field reversal and covariance requirements.
