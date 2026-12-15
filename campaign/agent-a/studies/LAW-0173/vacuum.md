# A conditional route from a quantum vacuum phase to the Einstein action

**CONDITIONAL proposal.** Work in four dimensions, signature −+++, natural units. Start with an oriented finite order of N events at density $\ell^{-4}$ and equal-volume histories. Each related pair $i\prec j$ has n events strictly between. Let $N_n$ count those pairs and set

$$
w=(1,-9,16,-8,0,\ldots),\quad W=\sum_n w_n N_n,\quad c=4/\sqrt6,\quad
\ell^2 B f(j)=c[-f(j)+\sum_{i\prec j}w_n f(i)].
$$

The stencil and its mean $B\to\Box-R/2$ under continuum assumptions come from [Benincasa and Dowker](https://arxiv.org/abs/1001.2725) and [Belenchia, Benincasa and Dowker](https://arxiv.org/abs/1510.04656). The experiment asks what quantum rule could supply its action. We need the phase $c(N-W)$ because $-\ell^2\sum B1$ tends formally to $\int\sqrt{-g}R/(2\ell^2)$. A correct coefficient means **$M_{\rm ind}^2\ell^2=1$**, with Einstein convention $M^2=1/(8\pi G)$. The comparison to laboratory G still uses the inherited length. No meter value is derived.

## Why the propagator determinant fails

**VERIFIED.** With causal labels, a strictly retarded link L is nilpotent. The determinant of $I+bL$ is exactly one. Any triangular kinetic matrix with fixed scalar diagonal has a volume-only determinant. Even $\det(K^T K)=(\det K)^2$ keeps the failure. This does not rule out in-in quantum response, which needs a state and a second branch. For an advanced return $D=L-L^T$ the $t^2$ coefficient of $\log\det(I+tD)$ counts links, since $-\mathrm{tr}(D^2)/2=\#L$. In a flat cone of depth T in ℓ units the mean link count per root grows as $\pi\sqrt{6}\,T^2$, see [direct quadrature](cone.log). The bare second coefficient cannot be a local bulk curvature density. Higher orders or compensating layers could change that conclusion.

## Why these four layers

**VERIFIED calculation in a bulk test.** Use ℓ=1, a flat past cone $-T<t<0$, a root at zero, $y=t^2-r^2$ and $v=\pi y^2/24$. Under Poisson averaging the kernel is $K(v)=e^{-v}\sum w_n v^n/n!$. Its Mellin transform is $\Gamma(q)F(q)$. Cancelling the first three light-cone moments requires $F(1/2)=F(1)=F(3/2)=0$. For four layers and unit direct coefficient,

$$F(q)=1+w_1 q+w_2q(q+1)/2+w_3q(q+1)(q+2)/6
=-(q-1)(2q-3)(2q-1)/3.$$

This fixes the three remaining weights. It is a minimal polynomial assumption. More layers allow other stencils. With $I_j=\int_{\sqrt y}^T t^j\sqrt{t^2-y}\,dt$ for j=0,2, the root measure is $2\pi I_0dy$ and insertion of time squared replaces $I_0$ by $I_2$. Expansion at fixed y gives growing and constant polynomial terms proportional to the three moments plus $y\ln y/4$ in $I_0$ and $y^2\ln y/16$ in $I_2$. Integrate on $y<T^2/2$ and bound the rest by the exponential tail. Differentiation of the Mellin identity gives $\int y^j\ln y\,K\,dy=2/\pi,-4\sqrt6/\pi$ respectively for j=1,2. Thus $B1\to0$, and requiring $Bt^2\to-2$ fixes c from the scalar kinetic normalization alone.

**VERIFIED first variation.** Change the metric to $(1+\epsilon t^2)^2\eta$, hold coordinate cut and physical density fixed. At the origin $R'=12$. The endpoint measure varies by $4t^2$. The mean of time squared inside the interval from the integration point to the root is $(9t^2-y)/30$. This follows by boosting the centered rest-frame variances $y/60$ in time and $y/30$ per spatial axis and adding the midpoint square. Consequently

$$
\partial_\epsilon B1=2\pi c\int_0^{T^2}
\left[4I_2 K+(18I_2-2yI_0)vK'/15\right]dy \longrightarrow -6.
$$

Integration by parts multiplies the surviving second log moment by −3/2 in the $vK'$ term. The limit is three times the kinetic response. This takes a derivative at zero before sending T to infinity. [Quadrature](cone.py) at T=64 gives −2.002287 and −6.004877 with flat residual −2.8×10⁻⁷. This tests a trace curvature variation. It cannot detect an independent propagating tensor.

**VERIFIED fixed-count refinement.** In a uniform N-event sample, conditional on the two locations, replace the Poisson weights by Binomial$(N-2,v/N)$ at density $N/V_{\rm tot}$. For N≥5 the full Mellin moment on $0<v<N$ gains $N^q\Gamma(N-1)/\Gamma(N-1+q)$ by beta integration. Include the candidate-density factor $(N-1)/N$. All three roots persist. The first log moment is unchanged. The second acquires $\sqrt N\Gamma(N)/\Gamma(N+1/2)=1+1/(8N)+O(N^{-2})$. [Check](wire.log). These are full-support kernel facts. Physical boundaries truncate the integrals. They do not prove the same integrated action on a finite diamond, where null joints also matter.

## Quantization and the missing factor

**CONDITIONAL.** On each active pair take d identical channels with $[x_i,p_i]=i$. A passive exchange gate has $U=\exp(-iH)$, with
$$
H={c w_n\over4}\sum_{\alpha=1}^d
[(x_i^\alpha-x_j^\alpha)^2+(p_i^\alpha-p_j^\alpha)^2]
=c w_n\sum_\alpha (n_-^\alpha+1/2).
$$
Here $a_-=(a_i-a_j)/\sqrt2$. It is a rotation, with either sign of angle allowed. A fixed negative weight need not define a lower-bounded stationary Hamiltonian. The common vacuum is an eigenvector of every gate, even if the gates fail to commute. Its exact phase is $-dcW/2$. At fixed N the extra $dcN/2$ is common. With varying volume it is a cosmological term that needs an independent prescription.

**VERIFIED conditional result.** The ratio of the vacuum action coefficient to the target is **d/2**. For the original shared registers, the derivative at zero pulse area of the coherent quadratic generator uses the graph Laplacian. Its incoming part on f is $\ell^2[(B1)f-Bf]$ including c, with the outgoing part given by the time reverse. In a smooth two-sided bulk mean each tends to $-\ell^2\Box f$. The relative oscillator uses half the sum, so the constant field is null and the sign is fixed. This motivates using the scalar c. Extending that normalization to a unit finite pulse or to independent wires is an input.

**CONDITIONAL selection test.** Requiring the full quadratic oscillator Lie algebra without central term gives $[a^2,a^{\dagger2}]=4n+2$, fixing the symmetric half shift. Requiring in addition that *diagonal* passive basis changes acting on all d copies descend to an honest representation of U(N) gives vacuum character $\det(U)^{d/2}$ for the one-particle U. A 2π single-mode loop forces d even. The smallest positive representation then has d=2 and yields the target. None of these three conditions follows from the commutator of the observed scalar. Independent rotations of each copy still see the sign. A metaplectic double cover allows odd d. Passive normal ordering gives zero, and integer determinant twists shift the answer with unchanged matter transfer. Even full oscillator kinematics permits adding a purely geometric action to the history weight. Minimality was explored **after** finding the two-channel match.

## Failure and causal repair

**REFUTED as an autonomous spacetime update.** On a V with one base and two incomparable tips, using the shared base mode for both exchanges transfers a single excitation between tips with probability $\sin^4(c/2)=.282044$ in one ordering and zero in reverse. [Enumeration](orders.tsv) tests every naturally labelled order through five vertices. Of 357 at five vertices, 331 change their one-particle product on reversal. Moreover for a finite closed unitary with amplitudes allowed only from i to j≥i, $P_{ji}=|U_{ji}|^2$ is bistochastic and $\sum(j-i)P_{ji}=0$. All off-diagonal forward terms vanish. [Lean reduction](Induced.lean). Retarded Green functions are not themselves closed unitaries.

**CONDITIONAL repair.** Give each possible directed interval its own independent pair of ports per copy. Leave absent intervals idle. Send the base port forward, apply the relative-mode rotation at the receiving endpoint with a fresh auxiliary and keep both outputs there. No output is sent back to the base. The interval count is available in the target's past, assuming full records. Independent pairs commute and have the same product vacuum phase. To compare coherent histories use a fixed inventory over labels, including idle pairs, and a specified phase reference. This provision is expensive, up to quadratic in N. It does not require knowing which receivers will exist if all potential wires are provisioned, but routing, memory, and a causal preparation of the superposed orders are unsolved.

**VERIFIED link readout.** Equivalently carry the relative mode itself along the interval, with the sum mode idle. In one copy read its input x at the base and $-x'=-x\cos c-p\sin c$ at the tip **for links**. Sum the incident readings at each event and divide by $\sqrt{\sin c}$. This is a correlation prescription on the completed record. The restriction to links uses the interval test, not a prospective local choice by the base. Different wires are independent. Thus
$$
D=L-L^T,\qquad V={\operatorname{diag}(\deg)-\cos c\,|D|\over2\sin c}
$$
in future-row convention. The same vacuum gives the massless retarded commutator up to the LAW-0172 field units. A fixed antisymmetric rotation gives the same result for each copy. The other layers affect the vacuum phase but are not read as scalar links. Recovering the matter kernel does not fix how those layers are rotated.

**VERIFIED sample.** [All 72 orders](wire.dat), [script](wire.py), [summary](wire.log). At T=8 one copy gives 305.309 nats for 106 marks. Two copies yield **5.7605 nats per mark**, versus 36.276. Of 91 joint modes per copy 90 pass the small-step screen. For the chosen principal subsystem the bound per mark per copy is $1+\ln[(N-1)/(2\sin c)]$ by the same determinant proof. It grows faster than the earlier SJ ceiling. The small-sample deficit does not imply an asymptotic exclusion. Shared endpoints are counted once and central entropy is omitted. This measures the reduced algebra, not the conical response of a covariant gauge theory.

**VERIFIED coherence warning.** At fixed N=256 in 256 iid flat diamonds, the unwrapped phase standard deviation is 677 radians and the complex visibility is .0599, with complex standard error .0625. The mean phases at N=16 through 256 are all below .09 in modulus. [Raw draws](phase.dat). They are compatible with strong dephasing. A local mean coefficient cannot be exponentiated in place of averaging the phase. No dynamical measure on orders was inferred.

**CONDITIONAL discriminator.** Coherently control a chain or V on three labels with empty ports. The two values W are −7 and 2. Read a Ramsey plus port after uncomputing routing with phase fixed independently. The predicted probability is $(1+\cos 9c)/2=.234504$ for the minimal lift and 1 for passive normal ordering. Confirm identical one-particle gate angles, vary a squeeze loop, reverse the routing and include failed records. A programmed simulator tests the implementation. Absolute phases on two histories with uncontrolled branch phases would have no such interpretation. Neither result alone measures spacetime gravity.
