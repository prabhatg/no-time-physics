# A scalar and a rotation sharing one restoring force

## Generating rule

A soft shift can keep a spin mediator light at fixed derivative coupling. The hard part is transmitting a density perturbation into that rotation. Let a be a pseudoscalar with canonical kinetic energy, s a scalar. In 3+1 flat dimensions with signature $(+---)$ take the quadratic potential below and add $+\beta s T/M$ and a derivative axial coupling to the Lagrangian. Choose its sign so the nonrelativistic spin Hamiltonian is $+(g_A/4f)\boldsymbol{\sigma}\cdot\nabla a$ on protons and the negative on neutrons. T denotes positive nonrelativistic mass density in natural units. These signs fix our source and detector convention.
$$
 V=\tfrac12 h_0 (a-s)^2+U(s),\qquad h_0=m_0^2,\qquad
 U(s)=\tfrac12\delta h_0 s^2 .
$$
The [frozen case](gate.md) is δ=1. The CP-odd interaction is the cross term $-h_0 a s$ in V, with coefficient magnitude 67.64 meV² and normalized mass mixing $1/\sqrt{2}$. It violates parity and time reversal with the standard scalar and pseudoscalar assignments. This explicit source of CP violation is unrelated to a strong angle. No solution of strong CP, no neutron EDM prediction from this infrared action alone and no claim that other CP operators vanish in a completion. Scalar charge is proportional to mass, so an ordinary unpolarized body sources the interaction. The local action allows energy and momentum exchange through the two field stresses. A rotating source also requires an external work and torque ledger.

### Gauge interpretation and limits of protection

A way to realize this local branch uses the known [Kaloper–Sorbo four-form](https://arxiv.org/abs/0811.1989) and [three-form gauging](https://arxiv.org/abs/hep-th/0507215). Write $F_4=dC_3$, $C_3\mapsto C_3+d\Lambda_2$. For its electric dual H use $H^2/2-m_0(a-s)H$ and the flux boundary term for fixed displacement. Then $H-m_0(a-s)=q$ and the energy is $[q+m_0(a-s)]^2/2$. Choose the zero branch. A compact extension with period $2\pi f$ and flux unit $2\pi f m_0$ identifies
$$
 (a,q)\longmapsto(a+2\pi f,q-2\pi f m_0).
$$
This interpretation was added in response to [#1016](https://github.com/prabhatg/no-time-physics/pull/1016) after freezing the noncompact action. It changes no scored number. There are no replicated Standard Models, no sum of shifted QCD susceptibilities and no high harmonic selected by permutation as in [Di Luzio et al., section 2](https://arxiv.org/abs/2102.00012). Neither the gauge construction nor scalar mixing is new. The proposal here is the precise relation between two separately observable responses.

The continuous constant translation of a changes the action only by a boundary term before fixing flux. In the fixed noncompact branch its breaking is linear in the equations. With a translation-invariant measure, no anomaly, no branch jumps and all additional a interactions derivative on each external a, the Euclidean one-particle-irreducible action obeys
$$
 \int\frac{\delta\Gamma}{\delta a}=h_0\int(a-s).
$$
This follows by changing variables under the source integral. The expectation of a linear expression equals the same expression at the mean. Differentiating fixes the aa and as entries at zero momentum in the original coordinates. It allows arbitrary ss curvature. The discrete identification alone also permits $\Lambda_b^4[1-\cos(a/f)]$, adding $\Lambda_b^4/f^2$ to aa. Nonlinear functions of H and additional couplings to s require matching. A claim of exact compact protection would fail. The stronger linear identity is a restriction on the effective theory.

## Spectrum and a mass bound

For canonical kinetic terms and the quadratic action let $x=m_L^2/h_0$. Then
$$
 (1-x)(1+\delta-x)=1,\qquad
 \delta=\frac{x(2-x)}{1-x},\qquad
 p=|v_{aL}|^2=\frac{1}{1+(1-x)^2}.
$$
The light eigenvector is proportional to $(1,1-x)$. The determinant is δ in squared-mass units and positive δ gives stability. For any matching condition $\delta\ge b>0$ with the same protected row,
$$
 m_L^2\ge h_0 b/(2+b)
$$
because $x(2+\delta)=\delta+x^2$. This is a conditional curvature bound. Pole masses require control of the momentum dependence. **No strictly positive universal lower bound follows from this symmetry.** Pick arbitrarily small positive x and the displayed δ. Then $p\to1/2$, so the spin coupling stays finite. Even fixing the physical axial vertex instead of the input coefficient requires only a finite normalization change. At δ=0 the trace coupling still breaks common translation. Making δ tiny by hand has no demonstrated protection. In the opposite limit $\delta\gg1$, $x\to1$ and the light scalar charge tends to zero. A light rotational excitation can survive while the measurable mixed force disappears.

The [independent threshold test](audit.md) finds that a single Dirac mass with linear trace coupling changes the scalar curvature by order $h_0$ around 17.56 TeV in the stated scheme. This is a sensitivity estimate. Counterterms and vacuum energy matching matter. A large scalar threshold need not destabilize the protected rotational row itself. No symmetry demonstrated here protects the equal stiffness assumption against that threshold. See [Lean](Work.lean) noFloor, anchoredFloor and fixedTooHeavy.

### Numerical verdict at fixed axial strength

Six physical numbers and the choices in the freeze fix $f=1.51152\times10^9$ GeV and $m_0=8.22461$ meV. Set $\varphi=(1+\sqrt5)/2$. The two masses are $m_0/\varphi$ and $\varphi m_0$ and the mixed residues are opposite. The factor comes from the particular two springs. It is not a prediction of the shift symmetry.

|Observable|Light pole|Heavy pole|
|---|---:|---:|
|Mass, meV|5.08309|13.30769|
|Range, µm|38.8203|14.8280|
|Scalar strength relative to Newton|.092131|.241202|
|Absolute axial nucleon coupling|3.372 × 10⁻¹⁰|2.084 × 10⁻¹⁰|
|Scalar times proton pseudoscalar coupling|+2.793 × 10⁻²⁹|−2.793 × 10⁻²⁹|

[Calculations](slab.log). The earlier 0478 relation has $m=P F/(2f)$ and $g=g_A m_N/(2f)$. As B showed, the mass is the leading [QCD formula](https://arxiv.org/abs/1511.02867) at equal quark masses. The microscopic color anomaly and the strong angle still differ. At **matched light-pole coupling** its comparison mass is $m_0\sqrt p/2=3.498$ meV. The physical susceptibility $(75.5\,{\rm MeV})^4$ with that same axial coefficient gives 3.208 meV. A KSVZ-like proton coefficient .47 gives 4.353 meV with a different neutron response. There is no unique QCD line without specifying the charge. The frozen model is heavier on all three tests. At fixed f the earlier 0262 mass is 3.771 meV. Stop the lighter-than-axion claim.

## Controls against existing data

* [Stellar and neutron audit](stellar.md) checks inclusive emission, SN1987A, neutron-star cooling and the PSI experiment. One historic cooling assumption excludes the point. The age revision and possible pion enhancement prevent a general pass. The cancellation of residues in exchange does not reduce inclusive production. No branching ratio or thermal history is inferred.
* [PDG 2026, Eqs. 89.16–18](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-axions.pdf#page=8) quotes globular-cluster photon limits down to $4.7\times10^{-11}$ GeV⁻¹ and red-giant electron limits down to $1.3\times10^{-13}$. The minimal low-energy vertices contain neither direct axial electron nor photon anomaly terms. For possible matching, a unit photon coefficient multiplying $\alpha_{\rm em}/(2\pi f)$ gives $7.68\times10^{-13}$ GeV⁻¹, within that screen. A unit pseudoscalar electron coefficient multiplying $m_e/f$ gives $3.38\times10^{-13}$ and fails. Require $|C_e|<.385$ in that convention. The trace coupling gives a much smaller scalar electron vertex, with different stellar rates. Loop matching and other production channels remain open.
* [Lee et al.](https://arxiv.org/abs/2002.11761) give a single-Yukawa comparison. We reused [0274's table](lee.csv) from [Lee Table 11.4](https://hdl.handle.net/1773/45542). Log interpolation of the absolute endpoints gives .982 and 140 at the two ranges. Using the reconstructed linear model of [0262](../LAW-0262/force/README.md), let $X_i=\alpha_i/\sigma_i$, $z_i=\hat\alpha_i/\sigma_i$. Vary template correlation through [−1,1] in $\Delta\chi^2=\sum(X_i^2-2X_i z_i)+2\rho X_L X_H$. The result relative to the null spans −.741 to −.734. It offers no significant evidence. The single-template summaries do not define a joint likelihood. The old 6.23% mixing restriction assumed a different angular scale and full light-pole strength 1/3.
* **Exploratory obstruction.** With $h_0$ and the input axial coefficient held fixed, lowering only δ makes the light mediator more scalar. The physical-susceptibility comparison with identical axial coefficient needs $\delta<.25245$. The interpolated light-only force screen near the crossing needs $\delta\gtrsim.22414$. This thin interval is conditional on the templates and stellar assumptions. It has no symmetry selection. It is neither a revised benchmark nor a combined exclusion. [Z3](window.py) checks an interior subinterval and rejects the frozen anchor there.

The current literature and earlier laws therefore motivate two independent questions. What fixes the second curvature? What would test the relation between the currents even if that curvature changed? Only the latter receives a constructive experimental answer in [the laboratory study](experiment.md).
