# Why changing the layer coefficients cannot cure the four-dimensional obstruction

[Exploratory forecast](layer-plan.md) · [Lean](Scale.lean) · [Control](layers.log)

**Analytical extension with Lean integral and finite contradiction.** Replace the four coefficients by any bounded function b(j) of the number of intervening elements. Keep fixed finite sprinkling density n and a linear retarded sum over predecessors. In a homogeneous Poisson order the expected weight for a prescribed pair is

    W(V)=exp(−nV) Σ b(j)(nV)^j/j!.

Signs of individual b(j) are unrestricted. The bound |W|≤sup|b(j)| follows from the Poisson law. It covers every fixed finite set of layers, with prefactors absorbed into the kernel. The operator is linear in the test field and uses only a constant diagonal term plus this pair kernel. More generally all that follows needs a bounded off-diagonal mean kernel, even if the coefficient sequence itself is not bounded.

Use the Lorentz-invariant retarded Fourier–Laplace prescription of [Aslanbeigi, Saravani and Sorkin, Eqs. 3.2 and 3.8 and Sec. 3.3](https://arxiv.org/pdf/1403.1622#page=10). On the spacelike branch evaluate at purely imaginary temporal momentum, choosing the sign giving exp(−√Q τ) for positive past depth τ. The invariant is Q in mostly-plus convention. Equivalently this defines the analytic function of positive Q used for the comparison. The causal cone transform is holomorphic for timelike damping by exponential domination. Lorentz covariance and continuation give the same branch at real spacelike momentum. In the extension to general kernels we explicitly require this prescription. No assumption of an absolutely integrable undamped real plane wave is made.

With M bounding the full off-diagonal weight per four-volume, A the diagonal contact in the sign of H=QX and any Q>0,

    |H(Q)−A| ≤ M (4π/3) ∫₀^∞ τ³ exp(−√Q τ) dτ = 8πM/Q².

The integration uses ordinary three-ball volume and three integrations by parts. [Scale.cone](Scale.lean) proves the bounded-kernel inequality for a finite weighted measure. The dimensional integral and continuation are analytical. This recovers the four-dimensional ultraviolet power of the generalized causal-set wave operator, here used to constrain a common gravity response.

For positive matter, H_g(Q) is strictly positive and increasing, so A≤0 is impossible. Suppose A>0 and put C=8πM. Pick Q so that C<Q² A/2 and 10C<Q A². Then H(Q)>A/2, while

    H(Q)² ≤ 2Q[H(2Q)−H(Q)] ≤ 5C/(2Q) < A²/4.

[Scale.finiteLayer](Scale.lean) proves the contradiction. In the original unit-density case A=h and M=16h suffice. [Arb](layers.py) uses Q=4096. This coarse bound sacrifices precision for scope. The [single operator](shape/README.md) admits much lower tests. This argument covers bounded mean kernels at finite density, while [the scale-mixture argument](density.md) also treats some unbounded mean kernels with finite mean retained density.

**Dimensional control.** In 1+1 dimensions the cone integral scales as 2/Q. The [two-dimensional response, Eq. 2.9](https://arxiv.org/pdf/1403.1622#page=6) at unit density has X(Q)=∫₀^∞ t exp(−t)/(t+Q/2) dt, exactly a positive exponential law after rescaling. The four-dimensional no-go depends on the cone-volume power. This lower-dimensional control changes the spacetime model.

## Which term is missing?

For a probability measure with finite first moment,

    H_g(Q)=E t − E[t²/(t+Q)].

At finite second moment the deficit times Q tends to E t²>0 by monotone convergence. A bounded interior cone kernel has vanishing deficit times Q. A candidate repair is to generate the retarded massive resolvents themselves. For each t, couple a source with weight t to the retarded Green function of a Klein–Gordon mode at squared mass t. Eliminating the modes at linear order produces the displayed subtraction with a direct E t contact. In four dimensions an ordinary bounded interior kernel cannot implement that response. A null-supported distribution can scale as 1/Q, since integrating δ(τ²−r²) over three-space at τ>0 gives 2πτ. A massive light-cone term and its interior tail must be treated together. This is a candidate continuum prescription. Deriving its singular part, conservation laws and fluctuations from finite order data remains open. A new contact, sign-indefinite spectrum, nonlocal feedback or a spin-dependent inverse would change the premises.
