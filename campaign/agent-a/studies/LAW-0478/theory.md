# What would tie the range of a force to its strength?

**The wager fails on sensitivity.** A vacuum pseudoscalar with two independent parameters is a familiar search. A more restrictive possibility is that the same two amplitudes that give a quark its mass also fix the restoring force and the spin coupling of their relative phase. This is a proposed relation within an effective theory. I know of no measurement selecting the two equal amplitudes. The [absolute test](size-gate.md) preceded the new numerical evaluation.

## Which part is new here?

[0262](../LAW-0262/README.md) supplied $f^2=\bar M_{\rm Pl}m_p$. Keep that numerical conjecture alone. [0454](../LAW-0454/README.md) tied chirality conversion to clock phase as an additional law. [0455](../LAW-0455/README.md) separated a beat from a radial gap. [0456](../LAW-0456/README.md) allowed opposite mass rotations with an unchanged strong angle. [0415](../LAW-0415/README.md) warns against inferring a mechanism for CP from real masses. [0457](../LAW-0457/README.md) showed how a spin shift can disappear at the energy center. [0476](../LAW-0476/data.md) tested an Earth coupling and proposed a driven compression phase. [0477](../LAW-0477/README.md) broke its proposed acoustic product. No support offset, lapse, sound speed or terrestrial field sources the proposed force here. The source is a second spin, in a separate vessel.

Use canonical kinetic terms for $a=f\theta$ and the neutral pion $\pi^0=F\phi$ in flat 3+1 dimensions, signature $(+---)$, natural units in this section. Postulate a low-energy mass spurion
$$
M_q=m_q(1+e^{i t_q\theta})/2,\qquad (t_u,t_d)=(1,-1).
$$
Unlike pure opposite rotations, this changes the magnitudes. The determinant is $m_um_d\cos^2(\theta/2)$. Assume zero bare strong angle. The phase does nothing to remove a pre-existing angle. There is no claim of QCD axion equivalence. Take positive quark masses, no independent phase potential and no extra axial vertex.

At leading chiral order use $-BF^2\,{\rm Re\,Tr}(MU^\dagger)$, with $U={\rm diag}(e^{i\phi},e^{-i\phi})$ and $P^2=B(m_u+m_d)$. The aligned direction maximizes the diagonal real trace even if $m_u\ne m_d$. Thus
$$
V=-P^2F^2\cos(\theta/2)\cos(\phi-\theta/2),\qquad
\min_U V=-P^2F^2|\cos(\theta/2)|.
$$
The local vacuum is at zero. Both pieces of the curvature matter. With $b=F/(2f)$ the quadratic energy is $P^2[(\pi^0-ba)^2+(ba)^2]/2$. Pure rotations would lose the second square. The determinant of the dimensionless Hessian is $b^2>0$, and its trace is $1+2b^2$. For the light pole,
$$
u=\frac{m_l^2}{P^2}=\frac{2b^2}{1+2b^2+\sqrt{1+4b^4}},
\qquad Z_\pi=\frac{b^2}{(1-u)^2+b^2}
=\frac{u}{(1-u)^2+u^2}\le 2u .
$$
The characteristic polynomial changes sign between 0 and 1/2. This establishes the light branch and avoids numerical subtraction. The pion equation fixes the component ratio $b/(1-u)$. At leading Goldberger–Treiman order the pion component gives $g_p=-g_n=g_A m_N\sqrt{Z_\pi}/F$ up to convention on the field. Do not add the same rotation again as a derivative source. Real vertices with the usual positive kinetic energy give a reciprocal static potential with identical coefficients upon exchange. In the full local model translation invariance conserves total four-momentum including field stress. A static point potential alone cannot account for work during a reversal.

**Testable constraint.** With $\alpha=g_p^2/(4\pi)$, $\kappa=m_l/(\hbar c)$ in inverse metres and $C=(g_A m_N\hbar c/(FP))^2/(4\pi)=2.88\times10^{-29}$ m²,
$$
\alpha/(\kappa^2 C)=[(1-u)^2+u^2]^{-1}\in(1,2).
$$
At macroscopic ranges this fixes $\alpha\lambda^2$ to C to high accuracy independently of f. A centimetre signal much larger than this would **reject** the hypothesis even if the relative isotope signs matched. In particular, at 10 cm the required coupling is about $2.88\times10^{-27}$ in α. The experimental injection is many orders larger.

## Absolute evaluation and an escape test

[Calculator](model.py) · [all five nuclear responses](model.log). Six supplied physical numbers $\bar M_{\rm Pl},m_p,m_N,P,F,g_A$ are listed with units in the freeze. Equivalently these specify one mass standard and five dimensionless inputs. Additional postulates include equal shares, two signs, a unit scale relation and vanishing competing operators at matching. No new continuous fit. Conditional outputs are $f=1.51152\times10^9$ GeV, $m_l=4.11230$ meV, $\lambda=47.9845$ µm, $|g_n|=3.96396\times10^{-10}$ and $\alpha=1.25040\times10^{-20}$. Precision shown identifies the computation. It exceeds the accuracy of chiral matching.

Use the [trace normalization](experiment.md) $P_0=2N_s K a_s(w\cdot a)10^9/h$ in nHz m³. The last shell map gives $\log_{10}(|S|/{\rm nHz})=-647.906$ at 10 cm. Compute this using exponentially scaled sphere factors. Underflow to zero in a direct exponential would hide the result. For every pair at separation at least $D=0.10-0.02-0.01=0.07$ m and normalized positive kernels common to the detector species,
$$
 |S|\le |P_0|\,2 C\kappa^4 e^{-\kappa D}/D
 \le |P_0|\,2 C(4/D)^4e^{-4}/D=4.41\times10^{-17}\ {\rm nHz}.
$$
The derivative changes sign at $4/D$. This bound over all positive f concerns the light pole of the frozen mass matrix only. The heavy mode has at least the pion mass. In the small-mixing approximation, numerical maximization of the actual spherical response gives $4.02\times10^{-18}$ nHz at 2.397 cm. The largest of five projections raises the analytical ceiling by a factor 2.06. Even a much more generous comparison to a published **18 pHz** pair precision misses by over fourteen orders in this geometry. This is a scale check, with no transfer of instrumental covariance.

Could we simply close the gap? At fixed f, even filling all space up to the source polarized density $\rho_s=2.984\times10^{25}$ m⁻³ gives the separated trace integral at most $4\pi\rho_s$ because $\int_{\mathbb R^3}\kappa^2 e^{-\kappa s}d^3s/s=4\pi$. This gives $1.29\times10^{-9}$ nHz on the last map. This integral bounds nonoverlapping sources. Contact terms, different polarization densities, nonuniform sensor kernels or other observables require separate analysis.

## Literature and scope

* [Grilli di Cortona et al.](https://arxiv.org/abs/1511.02867) give the chiral spurion method for the QCD axion. This calculation substitutes a different mass matrix. [Neutral pion mixing and radiative corrections](https://arxiv.org/abs/2502.04060) and [mixing in a radiation bath](https://arxiv.org/abs/2304.13884) illustrate why a vacuum tree result is limited. The phase is color traceless. Its electromagnetic anomaly need not vanish. Pion admixture alone suggests a photon coefficient of order $\alpha_{\rm em}/(2\pi f)$, subject to matching.
* The most serious theoretical objection is an allowed local potential proportional to $\mathrm{Tr}(M^\dagger M)$ with an independent dimensionful coefficient. It changes curvature without the same linear mixing. An axial contact changes the residue independently. Electroweak completion, loop stability, two-body currents, spin-even mass responses and stellar evolution are unsolved. Equality of the two paths is a hypothesis, not a consequence of exchange statistics. An order-one modification cannot repair the sensitivity gap. A tuned additional potential breaks the new prediction.
* [Vasilakis et al.](https://arxiv.org/abs/0809.4700) and the [2025 review](https://doi.org/10.1103/RevModPhys.97.025005) set the terrestrial context. See [source audit](source.md) for the geometry, one-SD contour, approximate digitization and normalization. The legacy curve is insensitive at 48 µm. Its 10 cm neutron benchmark of order $3.5\times10^{-8}$ is a visual sensitivity reference, not a hard confidence boundary. Isovector helium transfers require both nuclear legs. The spin-gravity gaps in 0476 are different operators. A uniform Earth signal cancels under source reversal.
* [Di Luzio et al., II.7 and III.2](https://arxiv.org/abs/2111.06407) give $|0.16g_p+1.16g_n|\le1.89\times10^{-6}$ for their solar energy-loss assumptions. For opposite equal couplings this is $\alpha\le2.84\times10^{-13}$. [Bhusal et al., Eqs. 1–3 and SNO analysis](https://arxiv.org/abs/2004.02733) constrain the derivative isovector strength $|g_n|/m_N$. The exercise at $\alpha=10^{-10}$ gives $3.77\times10^{-5}$ GeV⁻¹, inside their excluded solar band for a light escaping particle. The fixed model gives $4.22\times10^{-10}$ GeV⁻¹. These checks do not certify the fixed point against every astrophysical bound. [Kumar and Nath (2026)](https://arxiv.org/abs/2605.24121) test a product with the photon coupling. It cannot be used as a pure nucleon bound. The last line of model.log independently compares the older solar combination in source.md.
