# A common classical cone permits different quantum dispersion

[Analytical targets](loopplan.md) · [Exact algebra](loop.py) · [Output](loop.log) · [Previous constrained kernel](../LAW-0371/foliation.md)

I received the previous common-speed gravitational exchange and a proposed minimal scalar test vertex. The scalar check came first. The photon and Dirac comparisons extend it after the scalar calculation. Two exact reductions check the same vertices, so the agreement tests the algebra and leaves the physical assumptions open.

**Result.** In a minimally coupled low-energy example with all free fields moving at one speed, the coefficient of the one-loop ultraviolet logarithm of the spatial fourth-power term differs for a Dirac field and a photon. In the convention below their difference is $g^2/(48\pi^2)$ per log of squared scale in the inverse two-point function. The result tests radiative protection of a tree-level relation. Finite local coefficients are still independent matching data. A common low-momentum speed is possible even if the fourth-power terms differ.

## Assumptions and matching

Use signature (+−−−) here, preferred unit vector $u=(1,0,0,0)$, $B_{\mu\nu}=2u_\mu u_\nu-\eta_{\mu\nu}$, $\hbar=c=1$. The extra massless scalar mode of the 0371 linear exchange couples on conserved sources to $B_{\mu\nu}T^{\mu\nu}=T^{00}+\sum_i T^{ii}$. A canonical scalar mediator χ with vertex $g\chi B_{\mu\nu}T^{\mu\nu}$ reproduces the extra quadratic source term if
$$
 \frac{g^2}{2}=\frac{a}{4f(2-a)},\qquad g^2=2\pi G_N a.
$$
This compares actions including the factor 1/2 before the source square. It assumes the old static dust normalization, $\beta=0$, $0<a<1/2$, $\lambda=a/(1-2a)$. Its Einstein part has Lorentz-invariant exchange and does not yield the preferred anisotropic polynomial on shell. We quantize the positive common-cone poles in the flat vacuum with the Feynman prescription. The classical retarded calculation alone did not fix a quantum state.

First take the stated scalar mediator as an explicit effective theory. Below, a longitudinal check explains which logarithms also transfer to the two-derivative metric model. The calculation is at order $g^2$, including one matter and one mediator line. Fields are free apart from these vertices for this comparison. Further gauge, Yukawa and strong interactions, preferred direct matter operators and matching to high energy are separate questions.

## Observable and computation

Let $p=(E,\mathbf p)$, $P=|\mathbf p|$, $M=m^2$, internal mediator q and matter $k=p-q$. Define the scalar inverse as $p^2-M+\Pi$ with 1PI insertion $i\Pi$. Use the same convention on a physical photon polarization, and project a Dirac inverse correction with $\bar u_s(p)\Sigma u_s(p)$ averaged over spins, with $\bar u_s\gamma^0u_s=2E$. These are all insertions with dimensions of squared mass. The corresponding first-order displacement of $E^2$ has the opposite sign. Only the *local ultraviolet pole* is projected to $p^2=M$. In $d=4-2\epsilon$ factor out $g^2/(16\pi^2\epsilon_{\rm UV})$. The resulting polynomials for the extra scalar exchange are

|Field|$M^2$|$MP^2$|$P^4$|
|---|---:|---:|---:|
|Minimal real scalar|4|16/3|16/3|
|Dirac fermion|7/4|29/6|17/3|
|Transverse photon|—|—|16/3|

The mass column is only the scalar-mediated piece. A free Lorentz-invariant mass renormalization shifts that column. Rest subtraction does not remove the $MP^2$ term. At equal nonzero masses the scalar and fermion coefficients there differ by 1/2. In units restoring the mediator normalization, the **Dirac minus photon** fourth-power residue is $G_N a/(24\pi)$. Its absolute magnitude is gravitationally suppressed. Multiplying by $P^2$ converts that coefficient to a dimensionless dispersion difference per log of squared scale. This is not an unsuppressed fraction of order a.

Use the denominator $q^2(k^2-M)$ with the implicit vacuum prescription. The pole can be extracted before taking any mass shell by combining denominators and shifting $q=xp+\ell$, where x is the weight of the matter denominator. The mass parameter becomes $\Delta=xM-x(1-x)p^2$, hence $x^2M$ after projection. In units $i/(16\pi^2\epsilon_{\rm UV})$ the pole of $(\ell^2)^r/(\ell^2-\Delta)^2$ integrated with $d^d\ell/(2\pi)^d$ is $(r+1)\Delta^r$ for nonnegative integer r. This follows by expanding powers of $\ell^2-\Delta+\Delta$ and keeping the single and double poles. Tensor reduction uses $\eta_{\mu\nu}/4$ for a normalized second moment. The fourth moment has the sum of all pairings divided by 24. Evanescent trace terms affect finite parts only for these simple UV poles.

* A real scalar has the projected interaction $g\chi[2\dot\phi^2-M\phi^2]$. The numerator including both vertices divided by $g^2$ is $4(2E k_0-M)^2$. The shifted integrand of the residue is $4[(2(1-x)E^2-M)^2+2E^2x^2 M]$. Integrating from zero to one gives the scalar row.
* A transverse photon has $p^2=0$, $e^2=-1$, $e\cdot u=e\cdot p=0$. Its internal photon current divided by g is $2[(p\cdot k-2E k_0)e+(e\cdot k)(2E u-p)]$. It annihilates k. The second vector is null and perpendicular to e, so contraction with the Feynman gauge numerator gives $4(p\cdot k-2E k_0)^2$. Its leading pole follows from $k=(1-x)p$ because the projected $\Delta$ is zero. The fourth-power weight is $16(1-x)^2$.
* For a Dirac field the contracted symmetric stress gives, up to free equations of motion, $V=(E+k_0)\gamma^0-m$. The program also tests $V+h(\slashed p+\slashed k-2m)$ at $h=\pm 1/2$. These include retaining or dropping the Dirac Lagrangian in the metric stress. The trace $\mathrm{tr}[(\slashed p+m)V(\slashed k+m)V]/2$ at h=0 gives $(E+k_0)^2(4Ek_0-2p\cdot k+2M)-4M(E+k_0)^2+2M(p\cdot k+M)$. The shifted fourth-power weight at M=0 is $4(1-x)(2-x)^2$. Subtracting the photon leaves $4(1-x)x^2$, positive inside the interval with integral 1/3. This comparison keeps the spinor mass term for the two lower columns.

A second derivation expands $1/(q^2-2p\cdot q)$ on the external shell at large Euclidean radius. For each numerator monomial homogeneous of degree n in q only the term with $(2p\cdot q)^n/(q^2)^{n+1}$ contributes to the logarithm. Contract angular moments by recursively pairing u and p. The [program](loop.py) verifies agreement with a separate shifted calculation that uses a frame with $\mathbf p$ along axis 3. It also constructs the full Maxwell field-strength bilinear and checks transversality and its contraction. The numerical outputs require SymPy 1.14.0 and have no tunable data.

## Counterexample search

Improve the scalar stress by $\xi(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\phi^2$. Its contraction adds $\xi(2q_0^2+q^2)$ to the projected vertex divided by 2g. This term is conserved identically and vanishes in a zero-transfer dust test. In the projected mediator model allow the more general addition $Uq_0^2+Vq^2$. The coefficients in the table divided by **four** become
$$
 c_4=\frac43+\frac U3+\frac{U^2}5
     =\frac{43}{36}+\frac{(U+5/6)^2}{5},\qquad
 c_2=\frac43-\frac{5U}6+U^2+2UV.
$$
In the ordinary improvement family $U=2\xi$, $V=\xi$ the latter is $359/288+8(\xi-5/48)^2$. Thus this improvement cannot erase both logarithms or even either individually. More general projected couplings can undo the sign of the kinetic residue. At U=1, V=−1 the program gives $c_2=-1/2$. This example only asserts a vertex for the specified mediator. A gravitational completion of new vertices requires its own Ward and contact analysis.

## How far does the propagator substitution go?

A conserved-source formula by itself cannot replace the metric propagator off shell. The following argument applies only to minimal vertices, massless homogeneous two-derivative free metric kernels with a common vacuum prescription and integrable Wick-rotated angular dependence, and a renormalized flat background.

1. At fixed Euclidean loop momentum project each tensor index onto the plane perpendicular to q. Since 0371 gives the same bilinear for *all* conserved tensors, the difference of the full propagator and the Einstein plus projected scalar representative has vanishing doubly transverse block by polarization. A contraction of the remainder therefore contains at least one factor $q_\mu T^{\mu\nu}$ divided by the Euclidean radius. This comparison can use an ordinary Euclidean projector on the rotated components since only its image must be conserved. The propagators scale with degree −2.
2. For the scalar matrix element $T^{\mu\nu}=p^\mu k^\nu+k^\mu p^\nu-\eta^{\mu\nu}(p\cdot k-M)$, contraction with q gives $(p^2-M)k^\nu-(k^2-M)p^\nu$. The first term drops upon external projection of the UV polynomial. The second cancels the internal matter propagator. The Dirac contraction contains $\slashed q(p+k)^\nu$ and $(p^2-k^2)\gamma^\nu$ plus a trace equation-of-motion term. Against the external spinor these likewise factor the internal inverse on the correct side. The Maxwell identity follows by taking the divergence of its stress. The free external equation vanishes and the internal Maxwell inverse cancels the propagator up to the longitudinal photon projector, annihilated by the other field-strength vertex.
3. With the matter denominator removed, the remaining factors are polynomial vertices, a degree −2 metric kernel, angular projectors and the single inverse radius from extracting the divergence. Even the least divergent radial power is then $Q^3 Q^{-2} Q^{-1}=Q^0$ for Euclidean radius Q. There is no $dQ/Q$ term. In the 0371 lapse, curvature and longitudinal-shift scalar block, use the spatial shift component as variable with overall spatial momentum squared factored out. At imaginary frequency the dimensionless matrix has the form in [the rational check](../LAW-0371/foliation.py), $w=i\omega_E/|\mathbf q|$. Its lapse and shift diagonal subblock is constant and nonsingular for a and λ positive. The curvature Schur complement is proportional to $1+|w|^2$ on the common-speed branch. Its inverse has bounded entries even at large |w|, since each curvature-shift mixing brings at most one w. The vector and tensor blocks are also bounded after removing $1/|\mathbf q|^2$. That worst angular singularity is integrable with three spatial dimensions. This argument does not cover arbitrary singular gauges.
4. Minimal two-metric seagulls at one loop have no internal matter line and no inverse matter scale. With a homogeneous massless internal kernel they contribute power integrals, scaleless in dimensional regularization. Flat-space one-point shifts are assumed cancelled. A hard cutoff, extra scales, nonlinear matter couplings or a different high-energy theory can change matching and power sensitivity. The log calculation makes no assertion about those terms.

**Infrared limitation.** A null external massless bubble can be scaleless if put on shell before regulating, so the vanishing of the full dimensionally regulated integral would conflate ultraviolet and infrared poles. The quantities here are the UV subtraction polynomials evaluated on the free shell. A finite momentum Green function requires an infrared prescription, dressing or inclusive probes. Dispersion measurements additionally require independent matching of finite local operators and reference clocks. Even if the preferred kinetic coefficients vanish at one matching scale, equality of the minimally coupled higher-order coefficients is not protected by a shared free pole speed alone. A finite derivative expansion cannot establish a front speed or a new high-frequency degree of freedom.

## Prior work

[Kimpton and Padilla](https://arxiv.org/abs/1301.6950), particularly the discussion near Eq. 76, examine induced higher temporal derivatives in scalar matter. [Burgess et al.](https://arxiv.org/abs/hep-ph/0201082) compare photon and fermion dispersion in a model with a modified graviton speed. [Pospelov and Shang](https://arxiv.org/abs/1010.5249) and [Coates, Melby-Thompson and Mukohyama](https://arxiv.org/abs/1805.10299) address the Lorentz-violation and power-sensitivity problem with Hořava gravity. [Eichhorn, Platania and Schiffer](https://arxiv.org/abs/1911.10066) study induced preferred operators for Abelian fields. The mechanism of radiative transmission is established. This calculation isolates a particular common-speed, low-energy, minimally coupled residue and does not claim priority.
