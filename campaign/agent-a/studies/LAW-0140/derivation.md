# A transfer relation across vacua

## Question and conventions

Does the same interaction that shifts a four-photon amplitude determine the delay of a different matter wave? This tests a coupling between fields. It is possible to answer conditionally even if no one knows the absolute two-loop coefficient.

Use the [LAW-0139 model and conventions](../LAW-0139/modes.md). One D3 is separated from N coincident D3s near a negative orientifold seven-plane with four D7s. The rigid gauge theory has eight real supercharges, group USp$(2N+2)$, four full massless fundamentals and an antisymmetric hypermultiplet. Strip out the free overall motion along the seven-branes. At N=1 this is USp(4) broken to USp(2) and U(1). Work on the neutral singlet slice with a complex vector scalar W and one relative quaternion Y. Take real fields of canonical kinetic norm. Define

$$V=W\bar W=f^2>0,\quad Z=Y\cdot Y,\quad t=Z/V,\quad D=t\partial_t.$$

Here t labels different vacua. It is **never** a coordinate along a trajectory. The same exactly marginal gauge coupling, subtraction prescription and pole residues must be used throughout a comparison. With $S=-F^2/4$, $P=-F\star F/4$ and Maxwell stress T, the local on-shell contact normalizations are

$$16\pi^2 f^4\mathcal L_4\ \supset\
 A(S^2+P^2)+B\,T^{ab}\partial_a y\,\partial_b y
 +\tfrac14 A(\partial x)^4+\tfrac14 C(\partial y)^4.$$

The fluctuations x and y are one radial DD scalar and one unit relative ND scalar. The notation $(\partial y)^4$ means the square of the contracted gradient. The vector forward Ward identity fixes the DD response to a photon pump to A. For distinct null momenta, contracting the conserved supercharges with spinors of one leg kills that leg in the forward map. The other leg then commutes with both supersymmetry oscillators. Within an irreducible multiplet it has a common parity-even forward coefficient. This requires a regular contact, no unremoved exchange pole and the stated normalization of the two conjugate copies. A scalar quartic with coefficient A/4 gives A on a null background by expanding in the countergradient. At full-measure order the hyper projection below is independent of the real direction. With additional tensors the trace and an individual scalar need no longer coincide.

For an incoming counterwave $e^{-i\omega v}$ across a weak null pump with $T_{uu}=p(u)^2$, the observable DD minus ND phase at leading order is

$$\Phi=\frac{2\omega\int p^2du}{16\pi^2 f^4}\,G(t),\qquad G=A-B.$$

This follows directly from the scalar kinetic density $\psi_u\psi_v+2B p^2\psi_v^2/(16\pi^2 f^4)$ and the DD analog. The sign convention is fixed by positive frequency, a positive fluence and crossing orientation. Reversing field polarity leaves this sign alone. A co-moving wave has no such interaction. A phase measurement would need a coherent reference. [The event comparison](records.md) instead uses probabilities.

## What is assumed about the quantum effective action

Match the regular, parity-even four-derivative part in a local patch with canonical free neutral two-derivative equations. Use a common supersymmetry-preserving removal of light cuts, poles and iterations of lower-derivative vertices. No dynamical graviton pole is included. Keep external quanta well below charged thresholds, and the pump in the perturbative, slowly varying limit. The massless stack sector is a real hazard for this subtraction. Use smooth dependence on V and Z, independent rotations of the complex vector plane and quaternion norm, and scale covariance of the physical coefficients. Do not assume the generating potential itself is globally scale invariant.

Consider a common full-superspace integral of a real H, normalized by the single vector quartic. The motivation is [Argyres et al., §6, especially (6.6) and (6.7)](https://arxiv.org/pdf/hep-th/0306118). On free neutral external states the linear hyper satisfies $D^{++}q^+=0$ in the central description with $q^+=q^iu_i^+$. Harmonic derivatives reduce to fixed harmonic contractions before integration. The holomorphic three-quarter terms there use W or its conjugate separately. Neither can directly supply both photon helicities for this contact in the free on-shell patch. A cubic $F^{\mu\nu}\partial_\mu x\partial_\nu y$ with an external on-shell photon vanishes by momentum conservation and transversality. This is not a proof that all possible lower-order exchanges vanish. [Potential-dependent supersymmetric terms](https://arxiv.org/pdf/hep-th/0411081), nonlocal light dynamics, nontrivial sigma-model coordinates, extra hypermultiplets or missing on-shell invariants require a separate analysis. For C require either this same full-measure projection or the radial anomaly completion below. A pure hyper term, if independent, must be checked separately. A scale-homogeneous coefficient depending only on Y with degree −4 would be singular at Y=0.

## Direct projection and the transfer identity

At forward momenta the two noncollinear momentum spinors define two independent Grassmann blocks. For one block, let $\theta_i,\bar\theta^i$ be the four odd components contracted with the momentum spinors, $T_\theta=\theta_i\bar\theta^i$, and $L^i{}_j=2\theta_j\bar\theta^i-\delta^i_jT_\theta$. A reversed momentum changes the sign of L. The free hyper wave on the bosonic external state is

$$U_\pm=(1-T_\theta^2/2)\mathbf1\ \pm L.$$

[projector.py](projector.py) verifies the symmetrized spinor constraints by left differentiation and all 16 top products. In our convention the derivatives on a wave of sign s are $\partial_{\theta_i}-s\bar\theta^i$ and $-\partial_{\bar\theta^i}+s\theta_i$, raising the latter with the antisymmetric tensor. The top product of the two hyper waves gives $-2T_\theta^2\epsilon^{ik}\epsilon_{jl}$. Represent the quaternion as

$$Q=\begin{pmatrix}y_1+i y_2&y_3+i y_4\\-y_3+i y_4&y_1-i y_2\end{pmatrix}.$$

Its determinant is Z. For a unit external polarization the two epsilons project the potential Hessian onto half the four-dimensional scalar Laplacian. For a unit real vector scalar, adding the two crossed chiral and antichiral waves gives the top of $e^{2T_\theta}+e^{-2T_\theta}$, namely $4T_\theta^2$. A hyper pair therefore replaces $\partial_W\partial_{\bar W}$ by $-\Delta_Y/4$. This fixes the relative factor before comparing with the weak determinant. The computation checks free external wave algebra. It assumes the common H representation and constant backgrounds.

On radial functions define $L=V\partial_V^2+\partial_V$ and $R=Z\partial_Z^2+2\partial_Z$. These are $\partial_W\partial_{\bar W}$ and $\Delta_Y/4$. With the stripped normalization,

$$A/V^2=L^2H,\qquad B/V^2=-LRH,\qquad C/V^2=R^2H.$$

One contribution $H=A_0\ln^2(V/V_*)/2$ produces $(A_0,0,0)$. The arbitrary reference $V_*$ disappears. Since L and R commute, $L(B/V^2)+R(A/V^2)=0$. For scale-covariant contacts this is

$$(D+2)\big[(D+2)B+A'\big]=0.$$

The bracket would equal a constant over $t^2$. Regularity at the origin rules it out. A second integration with $t^2B\to0$ gives the **photon-to-hyper transfer**

$$(t^2 B)'=-t A',\qquad
 B(t)=\frac{\int_0^t A(s)\,ds-t A(t)}{t^2},\qquad B(0)=-A'(0)/2.$$

Neither a small-coupling expansion nor a sign restriction is used here. At nonzero t the reconstruction uses a mean and one endpoint. An absolute uniform error e in A gives error at most $2e/t$ in B. Taking a derivative at the origin is ill-conditioned without further input. In a singular patch $h=\ln(t)/t$ contributes zero to A but $1/t^2$ to B. A missing regular endpoint therefore changes the result.

For the second projection the same argument gives $(D+2)C=-B'$. Combining the identities yields

$$A+2tB+t^2 C=A_0,\qquad C(0)=A''(0)/6.$$

With $\lim_{t\to\infty}tB(t)=0$ and a finite limiting photon coefficient,

$$\int_0^\infty B(t)\,dt=A(0)-A(\infty).$$

Indeed $A+tB=A_0-\int_0^t B$. The analogous integral of C is $B(0)-B(\infty)$ if $tC$ vanishes at infinity. The integral is over a family of theories in different vacua. It is neither a time integral nor a spectral density. The weak example gives $\int B=8N$. An exact finite-coupling value of $8N$ requires both endpoint matches and the decay assumption. It cannot be inferred from the origin anomaly alone.

## Separate anomaly test

Along a common scaling ray of the two vevs the unit dilaton direction is $(f,|Y|)/\sqrt{f^2+Z}$. The local scalar mixed contact in the tested tensor class is $B[(\partial x\cdot\partial y)^2-(\partial x)^2(\partial y)^2/2]$. One check is the mixed four-point supersymmetric vertex $\delta^4(Q)[13][14]\epsilon_{ab}$ with vector legs 1,2 and hyper legs 3,4. Projecting the scalar component gives the product of the two crossed Mandelstam variables up to sign. Writing those as u and v, the coefficient is proportional to $(u^2+v^2)/2-(u+v)^2/2=-uv$. The conjugate sector gives the same real coefficient. Odd hyper counts on this scalar ray have no corresponding degree-four Grassmann component. With these Ward structures and a single radial anomaly the combination on the ray is precisely $A+2tB+t^2C$ in units of the full radial scale.

[Komargodski and Schwimmer, (2.13)–(2.14)](https://arxiv.org/pdf/1107.3987) fix the on-shell dilaton quartic. [Aharony and Tachikawa, (4.10) and (5.1)](https://arxiv.org/pdf/0711.4532) give the group subtraction used in [LAW-0139](../LAW-0139/modes.md). On the D4 slice, subtracting the rank N theory and free probe vector and hyper gives $8\Delta a=8N+6$. The same IR content and absence of unresolved singularities must hold on the ray. If so, the radial relation alone forces $B(0)=-A'(0)/2$ for finite C. It does not by itself give the full integral prediction for B. This provides a second route to the slope and a check on the assumption about C.

## Weak calculation and a possible sign test

In the physical half-trace metric the canonical relative direction has entries $(N,-1,\ldots,-1)/\sqrt{N(N+1)}$. All short roots see a squared relative derivative $\kappa=(N+1)/N$. The image reverses the DD position and preserves the ND position. The charged mass squared in each of the $2N$ short sectors is $g^2 f^2(1+\kappa t)$. One maximally supersymmetric pair contributes 4 times the outer product of $(1,\kappa)$ divided by $(1+\kappa t)^2$. The long W pair and eight fundamental weights contribute $10/3+8/3=6$ to A only. Here the fundamental mass is independent of displacement along the D7. Thus

$$A=6+\frac{8N}{(1+\kappa t)^2},\qquad
B=\frac{8N\kappa}{(1+\kappa t)^2},\qquad
C=\frac{8N\kappa^2}{(1+\kappa t)^2}.$$

For the independent superspace comparison use [Buchbinder and Pletnev, (4.10)–(4.12) and example (ii)](https://arxiv.org/pdf/hep-th/0611145) with their rank $N+1$. Put $X=-\kappa t$. In addition to the vector logarithms the short-sector potential per unit coefficient has $h=\mathrm{Li}_2(X)+(1-1/X)\ln(1-X)$. In [identity.py](identity.py) the exact derivatives and 24 nonconstant Taylor orders per channel agree with the block result. The comparison uses the same microscopic spectrum. These are applications of previous effective actions.

The one-loop difference is $G=6-8/(1+\kappa t)^2$. Its derivative is positive. The sign changes once at

$$t_*=\frac{2/\sqrt3-1}{\kappa}.$$

For one background brane this is 0.07735027, or $|Y|/f\simeq0.27812$. It is a prediction for a tunable mixed vacuum, not a universal constant. The crossing is independent of the one-loop common gauge factor. Preparation error near the zero, shifts of external residues, additional charged scales or higher derivative responses can obscure it. The next calculation should change the marginal coupling and measure whether this zero moves, splits or disappears.

## What this says at two loops

If the subtracted expansion has $A=A^{(1)}+g^2 A^{(2)}+\cdots$ and likewise B, the transfer applies order by order with the same canonical variables. In particular $B^{(2)}(0)=-A^{(2)\prime}(0)/2$. A protected $A^{(2)}(0)=0$ alone gives no numerical value for that derivative. The [rivals](rivals.md) make this freedom explicit, including a deformation starting at order $g^2$. [Kuzenko and McArthur](https://arxiv.org/pdf/hep-th/0310025) discuss two-loop issues for different SU(N) theories. Their calculation does not evaluate this USp(4) mixed threshold. We have **not computed the microscopic two-loop coefficient**. The protection claimed here is of a relation in the specified local sector. Smoothness of the complete physical amplitude after IR subtraction is an outstanding test.
