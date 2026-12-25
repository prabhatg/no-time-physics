# What an extra place would have to do

## Geometry from the transport word

Use the LAW-0483 free step-two group with horizontal integer coordinates $x$ and counters $a_{ij}$, $i<j$. Composition adds the ordinary coordinates and adds $x_i y_j$ to the sum of the two counters. An axis-aligned walk accumulates $\sum x_i\Delta x_j$. Comparing paths with the same starting and ending horizontal positions subtracts their sums, giving the oriented area by the discrete line integral. The rectangle $a^r b^s a^{-r} b^{-s}$ changes one counter by $rs$, independent of origin. A reversed path cancels. The numerical [word checks](checks.log) reproduce 833 and 128,841 endpoints through eight moves. That is the known ordinary lattice versus the free step-two group, with growth exponents 3 and 9. See [attribution](prior.md).

Now supply a physical area scale $\ell^2$ and extend to a continuous central coordinate $u$. This is an extra hypothesis. A circuit of signed area $S$ produces a relative translation $\Delta=S/\ell^2$. There is no implication that a sub-metre apparatus resolves lattice steps larger than itself. In fact a literal regular grid with spacing $\ell$ and no fractional moves cannot implement arbitrarily small loops. The smooth model treats $\ell$ as a response scale.

For unit-support packets and $|\Delta|\ge1$ there is zero overlap. For the amended smooth test take unit RMS probability width and $\psi(u)=(2\pi)^{-1/4}\exp(-u^2/4)$. Complete the square in the amplitude and density integrals to get

$$
V=\left|\int\psi^*(u)\psi(u-\Delta)\,du\right|=e^{-\Delta^2/8},\qquad
\frac{C(S)}{C(0)}=
\frac{\int|\psi(u)|^2|\psi(u-\Delta)|^2du}{\int|\psi|^4du}
=e^{-\Delta^2/4}=V^2 .
$$

$C$ is the weak, distinguishable-packet local collision probability with identical flux, relative velocities and external waveforms. A detector resolves the kick and sums incoherently over the collision site. Strong scattering, different motional modes, exchange enhancement, saturation and coherent summation over final sites can change this equation. A width $\sigma$ replaces $\ell$ by $\ell\sqrt{\sigma}$. The group does not select the packet. Multiple counters use the squared norm of the signed area vector in the chosen frame. Reversing both paths preserves the loss. Counter-circulating beams have opposite signed areas, so the difference doubles a one-way loop. A figure eight with zero vector area is a useful control.

## Gate 1 fails for location

A fixed gauge phase changes the fringe origin and leaves perfect intrinsic contrast. An unresolved Gaussian phase gradient $k$ of variance $1/4$ gives $\mathbb E\exp(ik\Delta)=\exp(-\Delta^2/8)$. This matches every contrast. A uniform deterministic magnetic flux would scale with charge. A random internal phase need not.

There is a stronger equivalence. For finitely many preparation words $i$, the Gram matrix $G_{ij}=\langle\psi_i|\psi_j\rangle$ is positive and has a factor $L$ with $\mathrm{rank}\,G$ columns. Internal states with those coordinates reproduce *all* coherent path measurements. A common encoding can serve atoms, neutrons and light. For distinct real offsets the Gaussian Gram is strictly positive definite. Its quadratic form integrates $|\sum_i c_i e^{ik\Delta_i}|^2$ against a strictly positive Gaussian density. If zero, differentiating at zero gives a nonsingular Vandermonde system. Thus no fixed finite dimension works on an unlimited continuum of distinct offsets. This is a dimension test only if a capacity prior is justified.

For a finite route budget there is also an exact unitary implementation. Reduce all integer coordinates and counters modulo a sufficiently large integer, larger than twice the maximum absolute coordinates reached including intermediate steps. This finite group has the same word answers within budget. At a fixed ordinary site the label holds only the counters. Use the same translations on the register. The Gaussian model on a finite set of prepared arms can likewise be embedded by its Gram isometry, taking the transported basis of states and the corresponding effects with it. Arbitrary intervening continuous translations would require more resources than this finite Gram statement.

Even the weak collision test has an internal mimic. Use the hidden wavefunction as an internal state and the same coordinate-diagonal contact. On a finite set its positive pair form can be compressed by the same isometry. It is a generally non-diagonal pair effect on the finite labels, which costs more control than a bare scalar phase. For a finite set of regular packet functions the density integral defines a finite positive matrix. Its rate can be made a probability by a sufficiently weak pulse. The [calculation](contact.py) checks five Gaussian states and the two overlap laws. A two-arm fit or even perfect $V^2$ agreement cannot force a spatial interpretation.

## Crossing the time of extraction

The delayed test uses a different physical input. The first carrier writes an address into a target, then leaves. A new carrier receives a random query only after extraction. On contact equal-mass packets with opposite momenta swap momenta, transferring $2p$ to the probe and $-2p$ to the target. Both free kinetic energy and total momentum are conserved. A label-controlled swap in ordinary space reproduces the same recoil. In a trap, the support and any excitation energy must be monitored.

Let $h,f$ be mean same-query and different-query hit fractions, with all launches counted. Let $D$ price the dimension of everything carrying the choice forward across extraction. For $M$ candidate sites and $t=h+(M-1)f$ in $(0,M)$ the [independent physical proof](physical-audit.md) yields

$$
D\ \ge\ 1+\frac{(M-1)^2(h-f)^2}{t(M-t)} .
$$

This rules out a carrier-only record if $h\ne f$ after all carrier paths are removed. Shared randomness independent of the choice is permitted. At perfect hit rate, Fourier frames attain the bound. A bank of fixed registers reproduces the entire delayed experiment as well. A word of $M$ independently chosen bits, read completely, instead needs $D\ge 2^M p_{\rm word}$. Querying one bit per preparation cannot be substituted for complete recovery. Zero imprint gives zero retrieval even in real space.

The stronger physical question is which systems can reach that stored information within a specified budget. Introducing separate probes with known separation and a communication deadline adds an external ruler and clock. A finite memory bound alone cannot establish the origin of either.
