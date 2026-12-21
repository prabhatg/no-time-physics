# One Weyl field and one Maxwell field in a ball

The lowest angular channels reproduce the geometric rate to better than 0.004% at 64 radial sites. Their bulk modular flows cannot fix an absolute gauge entropy assigned to the boundary. The curved-space gauge determinant has a definite contact term once the kinetic operator, ghosts and regulator are specified.

[Forecast](gauge-forecast.md) · [Calculation](gauge.py) · [All scores](gauge.log)

## Two independent free-field checks

Use a flat vacuum with c=ℏ=1. For a conformal field the ball modular operator up to a constant is the energy weighted by $2\pi f(r)$ where $f=(R^2-r^2)/(2R)$ inside and zero outside, as in [Casini, Huerta and Myers, Eq. 2.20](https://arxiv.org/abs/1102.0440). We build each restricted ground state from its **unweighted** Hamiltonian before testing the candidate. The spacing is one, the first radial site i=1, the last M, the first n sites form the region and R=n+1/2. Test site potentials at f(i) and bond terms at f(i+1/2). The band of angular modes is a separate cutoff.

**Weyl.** One chirality in 3+1 dimensions has angular momentum j=k−1/2 with k=1,2,… and degeneracy 2k. Each magnetic quantum number supplies one two-component radial spinor, from the two orbital harmonics j±1/2. After absorbing the radial measure and choosing phases its Hamiltonian has derivative and k/r terms multiplying two anticommuting Pauli matrices. A Dirac field would double the count. See [Huerta and van der Velde](https://arxiv.org/abs/2307.08755) for the free Dirac reduction and the corresponding modular operators.

Take centered derivative matrix D with upper diagonal 1/2 and lower diagonal −1/2. The radial one-body matrix with diagonal blocks ±k/i and off-diagonal blocks D and −D splits by the conserved sign $(-1)^i\sigma_z$. Each block after site phases has hopping 1/2 and potential $\pm(-1)^ik/i$. They are related by a sign reversal and a sublattice phase. The cut and weighted operator preserve the split. Restrict to one block to remove the central-difference doubler. The code checks the split explicitly, with and without weighting. Equivalently, the hopping dispersion cos p has unit speed at ±π/2, the two envelopes of a single radial spinor. This is a regulator of radial channels, with no claim of a local three-dimensional chiral gauge lattice.

Fill the negative eigenvalues on an even open chain and restrict the projector C. For candidate weighted one-body matrix b let ε be its absolute eigenvalues. Entropy is the sum of binary entropies of the eigenvalues of C. Compute $U=\mathrm{tr}(bC)-\sum_{b_i<0}b_i$ per channel using signed eigenvalues $b_i$. This measures the expectation above the candidate ground energy. It is checked again using the candidate mode occupations.

**Maxwell.** Impose the sourceless constraints and regularity at the origin. The electric and magnetic monopoles are absent. For each k=1,2,… there are 2(2k+1) real oscillators per radial site. For example the radial field $q=r^2 E_r/\sqrt{k(k+1)}$ pairs with a tangential magnetic mode p and the dual pair gives the second copy. The density in each channel is

$$
\tfrac12[p^2+(\partial_r q)^2+k(k+1)q^2/r^2].
$$

The reduction is local in r even for nonconstant weights, from [Casini and Huerta, Eqs. 34–38](https://arxiv.org/abs/1512.06182). In contrast to the scalar written as q=rφ, there is no integrated radial cross term to improve. Here we use the propagating channels alone. The regulator coincides with two copies of [0398's scalar construction](../LAW-0398/ball.md) at ξ_m=1/6 with ℓ=0 removed. This equality of radial generators does not attribute a scalar curvature coupling to the photon.

Vacuum link stiffness is one with Dirichlet ends at 0 and M+1. Add k(k+1)/i² to the diagonal, giving V. Restrict $X=V^{-1/2}/2$ and $P=V^{1/2}/2$ after taking the powers. The interval entropy is the sum of oscillator entropies at mean occupancy $\sqrt{\mathrm{eig}(XP)}-1/2$. The candidate uses the diagonal matrix F of site weights on momenta and the matrix B of midpoint-weighted gradient squares plus weighted site potential on q. Set $\epsilon=\sqrt{\mathrm{eig}(F^{1/2}BF^{1/2})}$ and $U=(\mathrm{tr}(FP+BX)-\sum\epsilon)/2$.

## Results and scope

The relative entropy in nats is the multiplicity-weighted sum of
$\beta U-S+\sum\ln(1+e^{-\beta\epsilon})$ for fermions, with the last sum replaced by $-\sum\ln(1-e^{-\beta\epsilon})$ for bosons. Differentiate with respect to β to match the mean energy. The Hessian is the thermal energy variance, positive at any finite positive β here. The unique fitted root and the fixed geometric value therefore have a direct comparison. The code checks the score equation to 10⁻⁸, with near-zero occupations clipped only for roundoff. The entries below are numerical estimates for M=8n.

|Field, n=64|Largest k|Fitted β/(2π)|D at fit|D at 2π|D at π|
|---|---:|---:|---:|---:|---:|
|Weyl|1|1.0000071|.00000117|.00000117|.44409|
|Weyl|16|.9926971|.00193|.00625|37.059|
|Weyl|64|.9096455|2.67146|11.26855|320.824|
|Maxwell|1|1.0000327|.00000008|.00000008|1.44037|
|Maxwell|16|.9980152|.00033|.00105|92.250|
|Maxwell|64|.9757711|.40508|1.24093|761.926|

Both registered lowest-channel tests pass. From n=8 to 64 the corresponding D at 2π drops from .00006813 for Weyl and .00003033 for Maxwell. At n=16 moving M from 4n to 16n shifts the first fitted ratio from 1.00101 to .99977 for Weyl and from 1.00088 to .99969 for Maxwell. The through-n fit fails a 2% criterion for both at n=64. Modes at the angular cutoff probe distances comparable with the radial spacing. One should not infer continuum violations by increasing that cutoff together with n. β free costs one parameter per fitted ensemble. An optimistic BIC comparison would require $m[D(2\pi)-D_{\min}]>\ln(m)/2$ for m independent copies. Population relative entropy supplies no measured odds or copy protocol.

## What the gauge contact means

In four dimensions a dimensionless scalar improvement of T needs a gauge-invariant local scalar of dimension two. The elementary free Weyl and Maxwell algebras lack such a nontrivial scalar. A spinor bilinear has dimension three, $F_{\mu\nu}$ is a tensor, $F^2$ has dimension four and $A^2$ is gauge dependent. Higher-dimensional curvature operators introduce new scales. The [Kabat contact](https://arxiv.org/abs/hep-th/9503016) has a different origin. With the [0173 proper-time convention](../LAW-0173/induction.md), the heat coefficient of $-\nabla^2+E$ is proportional to $\mathrm{tr}(\mathcal R/6-E)$. For the parity-even Einstein term normalize a real minimal scalar to one.

* A Weyl field contributes $-6\cdot 2(1/6-1/4)=+1$ from the fermion sign and the spin curvature in the squared Dirac operator.
* The one-form Laplacian has Ricci endomorphism. Including the complex scalar ghost gives $6(4/6-1-2/6)=-4$. The −6 shift from the propagating count +2 is fixed by this prescription. Varying that coefficient while claiming an unchanged covariant determinant would be inconsistent.

The edge-mode interpretation and its regulator dependence are discussed by [Donnelly and Wall](https://arxiv.org/abs/1412.1895) and in their [extended calculation](https://arxiv.org/abs/1506.05792). A full gauge calculation has boundary information beyond the radial propagating Hamiltonian. Only the **flat bulk** determination of the absolute contact is challenged here.

**Explicit boundary challenge.** On a regulated electric-center algebra with sectors e, write the state as $\omega(O)=\sum p_e\mathrm{tr}(\rho_eO_e)$ with normalized $\rho_e$. A choice of trace $\tau_w=\sum w_e\mathrm{tr}_e$ represents this state by densities $p_e\rho_e/w_e$. Replacing w by w′ adds $\ln(w'_e/w_e)$ to each modular block. It commutes with every block observable. All state probabilities, modular automorphisms and ordinary relative entropies are unchanged. Absolute entropy shifts by $\sum p_e\ln(w'_e/w_e)$. The two-sector check gives 1.19219450 versus 1.71205489 nats and identical relative entropies .02991630 and .69302370 for two challenge states. A common factor per boundary cell produces an area shift even at fixed sector probabilities and cancels from every state variation at fixed geometry. A change of geometry can detect it if the bare area coefficient is independently supplied.

This is a choice of trace or boundary completion. It does not change sector probabilities and cannot make distinct flux ensembles indistinguishable to an instrument reading the flux. Fixing the algebra, regulator and physical trace removes this ambiguity by input. Likewise a chosen regularization of the metric response gives a definite Einstein coefficient. The success of the bulk modular tests alone selects neither the trace nor a subtraction of gravitational counterterms.
