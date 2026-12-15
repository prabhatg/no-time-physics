# A microscopic test using the matter propagator on the same links

**CONDITIONAL proposal.** Can one scalar field supply both the causal propagator and the entropy steps of the horizon, without a separate register? Use the massless retarded scalar link matrix on a finite four-dimensional sprinkling from [the matter study](matter/README.md). Let L be its past-to-future adjacency in the convention where row i, column j means j is a link-predecessor of i. The global hop normalization cancels in the symplectic eigenvalues. Use $D=L-L^T$, $[X_i,X_j]=iD_{ij}$, and the Gaussian state
$$
W=(iD)_+,\qquad V=\mathrm{Re}\, W=\tfrac12\sqrt{-D^2}.
$$
This is a finite [Sorkin–Johnston prescription](https://arxiv.org/abs/1611.10281). It is a supplied quantum state, dependent on the full outer region. No step size, temperature, spin or entanglement cutoff is fitted. Keep only endpoint operators of one-molecules at a marked cut. This tests a specific proposed horizon algebra, distinct from restricting all field points in a subdiamond. It does not address all causal-set entropy proposals.

## The steps are calculable

**VERIFIED within the proposal.** At a single link, $|D_{ij}|=1$. The two endpoint observables form a canonical pair up to sign. After a canonical change of variables the reduced Gaussian mode has
$$
\nu=\sqrt{V_{ii}V_{jj}-V_{ij}^2},\qquad
\bar n=\nu-\tfrac12,\quad z=\ln(1+1/\bar n),\qquad
s(\nu)=(\bar n+1)\ln(\bar n+1)-\bar n\ln\bar n.
$$
Indeed its symplectic covariance can be brought to $\nu I$ and geometric level probabilities $(1-e^{-z})e^{-jz}$ have that covariance. Thus the modular energy step is z nats. A pure mode is the infinite-gap limit. Identifying modular energies with physical heat at $T_H$ requires $E=zT_H$ and a physical implementation of modular flow. Retarded response alone permits other states.

**VERIFIED quantum exchange test.** Prepare the thermal mode, measure its modular occupation, apply a cyclic displacement of complex amplitude α, measure again and retain every result. The generating function follows from conjugating the displacement by the number rotation, composing displacements and taking the thermal Gaussian expectation. For the dimensionless change $z(n_f-n_i)$ it gives
$$
\ln E e^{t\Sigma}=|\alpha|^2[(\bar n+1)(e^{tz}-1)+\bar n(e^{-tz}-1)] .
$$
This is an instance of [forced-oscillator work statistics](https://arxiv.org/abs/0803.2808). The local upward/downward intensity ratio is $e^z$. It gives $K(-1)=0$ and $v/(2b)=\nu z=(z/2)\coth(z/2)$ exactly. For independent driven modes the multiplier is a **mean-work weighted** average, with $b_j=|\alpha_j|^2 z_j$. Thus a continuum of possible gap sizes cannot be replaced by its minimum. [Matrix check](oscillator.log) at 48 and 96 levels uses amplitude .5, a control only. The pulse supplies work and phase. A global energy-conserving implementation needs the source and its recoil. The modular work is entropy dissipated only after a suitable return to equilibrium. Unitary displacement alone preserves von Neumann entropy. This is how a continuous propagation phase and finite measurement steps can coexist.

## A finite-order obstruction, including noncommuting pairs

**VERIFIED theorem.** Let N be the number of events, B the number of marked molecules, and choose a nonsingular principal set of 2r field endpoints with $r\le B$. For instance remove the center by selecting pivot columns of the restricted skew matrix and the corresponding rows. The chosen columns span the image. Their coordinate vectors then span the quotient by the kernel, so the restricted form is nondegenerate. This choice omits commuting central variables. For this algebra and the state above,
$$
S_{\rm modes}\ \le\ r\left[1+\ln\left(\frac{\sqrt{N-1}}2\right)\right] .
$$

**VERIFIED proof.** The diagonal of $4 V^2$ equals the number of incident links, so $V_{ii}\le \sqrt{N-1}/2$. A nonsingular principal commutator $D_U$ is integral, hence $|\det D_U|\ge1$. For the r canonical pairs, $\prod\nu_i^2=\det V_U/|\det D_U|$. Hadamard's inequality bounds $\det V_U$ by the product of the 2r diagonals. Finally $s(\nu)=1+\int_{\nu-1/2}^{\nu+1/2}\ln x\,dx\le1+\ln\nu$ by concavity, valid by a limit at $\nu=1/2$. Taking logarithms proves the result. The independent pair entropy sum obeys the same upper bound with B in place of r. Overlap cannot rescue this particular coefficient by assigning mutually independent modes. A center with a classical probability law, extra fields, a different state, a massive hop, a different outer boundary or a UV projection are outside the proof. The unnormalized **integer link** property is essential.

**REFUTED at the chosen scale.** One such scalar endpoint algebra per marked set cannot give $c=20\pi/\sqrt3=36.276$ nats per molecule at the pivot-sized flat benchmark. It would need at least $1+4\exp[2(c-1)]>1.74\times10^{31}$ events. Take the supplied flat diameter $2M/H_*=311192$ in reduced units, chosen to span a Hubble diameter. Its Poisson mean is $1.228\times10^{21}$. At twice that mean even the relaxed single-mode bound $1+\ln[(1+\sqrt{2E N})/2]$ is below **24.934**. Probability to exceed twice the mean is bounded by $\exp[-(2\ln2-1)E N]$ with exponent magnitude above $4.74\times10^{20}$. The deterministic bound at given N does not use flatness. Transferring the population estimate and planar molecule density to a dynamical cosmological horizon is a separate assumption. This does not rule out a state defined on a much larger universe. Enlarging that region changes a putatively local prescription.

## Direct test and limitations

**VERIFIED sample statistics.** [Local design](mode-design.md), [generator](sample.py), [all link modes](modes.dat) and [joint reductions](subspace.dat). Unit-density 3+1 Minkowski diamonds, central planar horizon $x=t$ cut at t=0. Require a pre-cut base with $x>t$ and exactly one later pre-cut point, which must lie at $x'<t'$. The cut labels are supplied externally. All 24 preparations per row count, even when empty. Diagonalizing the full matrix checks $2\mathrm{Im}W=D$ and $4V^2=-D^2$. The joint audit finds the pivot sets by exact integer matrix reduction and computes the reduced symplectic spectrum numerically. The mode threshold is .410452 nats.

| Diameter | Molecules | Empty windows | Lowest separate gap | Mean separate entropy | Joint modes | Joint modes passing gap | Joint entropy summed |
|---:|---:|---:|---:|---:|---:|---:|---:|
|4|6|20|1.0521|.6744|5|0|3.09|
|6|56|4|.6361|1.1137|44|0|46.91|
|8|106|0|.4662|1.4339|91|1|128.22|

**VERIFIED counterpoint.** The age-8 trial 15 contains a collective gap .38837 with $\kappa=1.01254$, even though no individual pair passes. Six joint modes together carry 9.001 nats there for seven molecules. The displacement test applied to the small mode therefore passes the 1.4% screen, while the mean entropy fails. This trial was found in the sample, not selected in advance. Of the nonempty windows, 1, 7 and 9 by age have a center. No entropy has been credited to those unresolved variables. The numerical work checks finite samples. The size obstruction is independent of their extrapolation.

**UNRESOLVED next distinction.** A single link does not pick a unique physical Hamiltonian. A stronger construction should derive the modular generator, its relation to local boosts, a conserved energy source, and the normalization of the same field's stress correlations. Measuring a gap is insufficient without knowing which modes are driven and how new degrees of freedom cross the moving surface.
