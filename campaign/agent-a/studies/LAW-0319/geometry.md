# What a vacuum can identify

## From flux records to a Hamiltonian

Use the half-filled staggered ring of [LAW-0318](../LAW-0318/cuts.md). Fix $e=\hbar=c=1$. Give the observer the ordered link labels, the sea convention, boundary and regulator, the positive sign of the ground amplitudes, and this operator list:
$$
H(q)=\frac12\sum_i [A_i(D_i+q)^2-B_i T_i],\quad
D_i=L_i-(-1)^i/4,\quad
D_i-D_{i-1}=n_i-1/2 .
$$
Here $T_i$ is the two-way unit hop on link i, including the electric change, and both coefficients are positive. Work at zero bare mass. In this basis all off-diagonal entries are nonpositive. A nodeless ground state allows amplitudes to be obtained by taking square roots of flux probabilities. This would fail for an unknown phase structure. Winding sectors obey $|\mathrm{mean}(L)+q|\le3$.

[Reconstruction](recover.py) centers each feature vector $O_i\psi$ by subtracting $\langle O_i\rangle\psi$. The coefficient vector of an eigen-Hamiltonian lies in the kernel. This uses the established [single-eigenstate reconstruction principle of Qi and Ranard](https://arxiv.org/abs/1712.01850). If the kernel is one-dimensional it fixes A,B up to one common factor. The numerical singular-value test does not prove that rank for all states.

**Geometric law under test.** With positive primal lengths a, a local rate N multiplying both terms and site volumes $v_i=(a_{i-1}+a_i)/2$, the raw law uses
$$A_i=N_i a_i,\qquad B_i=N_i/\sqrt{v_i v_{i+1}}.$$
No absolute energy or time scale occurs in their ratio. The fitted N is a relative Hamiltonian coefficient. Its interpretation as a gravitational lapse would require independent evidence about how physical clocks couple.

**Proved in Lean.** [Mesh.unique](Mesh.lean) shows that the squared ratios determine a unique positive mesh if a solution exists. Four times the squared reading is $a_i^2(a_i+a_{i-1})(a_i+a_{i+1})$. Suppose two solutions differ. Choose the largest ratio in either direction over all sites. Call it $a_i/b_i>1$. For each neighbour j, $a_i a_j\ge b_i b_j$, while $a_i^2>b_i^2$. Both factors $a_i(a_i+a_j)$ strictly increase, contradicting the reading. This holds even for arbitrary given left and right neighbour functions on a finite index set. Existence is supplied by generating the data from the law. The recovered rate is $A_i/a_i$ up to one constant.

**Failure of model independence.** For any alternative positive mesh one may choose the new rate to reproduce B and choose a positive local electric coupling $g_i$ to reproduce $A_i=N_i g_i^2 a_i$. This extra field fits even complete Hamiltonian data. Uniformly multiplying every rate rescales all energy gaps while leaving the vacuum fixed. Absolute clock speed and a theory-independent metric are both undetermined.

## The price of smoothing

The second law replaces $a_i$ in the electric term by $b_i=(v_i+v_{i+1})/2$. The kinetic term stays the same. Exactly one alternating length mode drops out. For even cycles replace $a_i$ by $a_i+(-1)^i\delta$ within the positive cone. Every v, b, A, B, full circumference and event-count step remains unchanged. The ambiguity survives all source spectra, time evolution and record readouts built strictly from those quantities. A separate direct length measurement or a law coupling to the raw edges could distinguish the two geometries.

The site volumes remain identifiable. The squared readings, multiplied by four, are $F(v_i,v_{i+1})=v_i v_{i+1}(v_i+v_{i+1})^2$. F is strictly increasing in either argument. A discrepancy in one volume forces the next discrepancy to have the opposite sign. A full cycle would have all even differences of one sign and all odd differences of the other. Both volume lists arise from meshes with equal even and odd volume sums. Contradiction. Equal v implies that every difference in a is the negative of the preceding difference. [Lean](Inverse.lean) proves the local strict comparison, opposite sign, parity contradiction and alternating recurrence. Traversal of the cycle is analytical. The equal-sum premise is essential. On the 18 fresh test rings, volume and relative rate recovery from exact coefficient ratios agreed within 2×10⁻¹³. Six additional 12-site pairs at spacing 8/12 verify exact coefficient equivalence to numerical tolerance for opposite perturbations of .1 mean spacings. This test used coefficients directly, separate from noisy vacuum inversion.

## Exact and noisy records

The generator supplies a planted ring of eight anchors, future thickness 60 and density 48. The separate [cut protocol](cuts.md) specifies the geometry. Rates are independently log-uniform in ±.25. The exact study has 12 independent hosts at each boost 1,4,16, event counts 544–619. The truth is the count weight, not the hidden coordinate length. Full output and sufficient data are in [recover.log](recover.log) and [recover.dat](recover.dat).

* All 36 centered matrices had one relative singular value below 1e−9. Maximum relative length and normalized rate errors were below 9×10⁻¹¹. The first gap and total quarter-source cost in units of mean N agreed within 3×10⁻¹². They use the same geometry and a different source setting. Rest RMS length error against the hidden coordinates was .0879 ± .0042. The inferred normalized rates differed by .0514 ± .0037 RMS from independent Poisson counters averaging 256 ticks per unit rate. This counter response was assumed.
* With 100,000 multinomial draws the smallest singular vector had mixed signs on 36/36 hosts. Such a result cannot describe positive coefficients. Failed rows have a flag and −1 sentinels. The full-precision inverse is poorly conditioned.
* The exploratory [positive fit](fit.py) instead minimizes squared distance between measured and predicted square-root probabilities over 15 log ratios relative to the last hopping coefficient. It uses the bordered eigenvalue derivative, checked by a finite difference. First-host per-shot Fisher eigenvalues range from .0000343 to 2.258. Corresponding local information lower bounds on individual log-coefficient standard deviations at 100,000 shots range from .058 to .264 for unbiased estimation. These are local diagnostics. The solver can converge to a bound, as at 10,000 shots.
* In the [two-preparation study](contrast.py) the total count is split between zero and quarter twist. Relative rate error worsens. The planned half-twist prediction agrees at machine precision but is non-discriminating because reflection fixes it. This is a failed choice of holdout.

| Experiment | Hosts | Median worst length error | Median worst rate error |
|---|---:|---:|---:|
| Positive fit, 10,000 draws | 18 | 52.43% | 65.55% |
| Positive fit, 100,000 | 18 | 11.25% | 18.76% |
| Single twist, fresh 100,000 | 18 | 12.45% | 19.21% |
| Two twists, same fresh hosts | 18 | 11.85% | 22.93% |
| Active probe, 99,996 | 18 | 2.42% | 1.22% |

Each independent set has six hosts per boost, density 48, cap 60. Count ranges are 549–612, 528–640 and 549–617 respectively. Medians are over hosts after taking the largest fractional error across sites. These are synthetic draws, one data realization per host. [Fit uncertainties](fit.log), [paired contrasts](contrast.log), [active uncertainties](active.log). The active experiment has much more control.

## Separate physical readout

[Active protocol](active-plan.md) · [Evaluator](active.py) · [Raw counts](active.dat). Prepare sea occupations and zero integer field. For each of the two disjoint bond matchings, use 16,666 copies for each of three settings. Isolate the hopping terms or the electric terms by a switch. A matched, unknown exposure τ produces
$$
p_{\rm hop}=\sin^2(B_i\tau/2),\qquad
p_\pm=[1+\sin(A_i\tau(1/2\pm1/4))]/2.
$$
The latter pair uses controlled opposite unit insertions with the positive sine convention of the return interferometer. The two phases interchange with parity. Sum the two principal arcsines of $2p_\pm-1$ to read $A_i\tau$. Twice the arcsine of the square root of the transfer probability reads $B_i\tau$. A common exposure cancels from the ratio. All 18 hidden exposures in [.65,.95] obeyed the branch limits. Injecting twice the exposure produced up to 38.9% length error. A known branch or shorter reference is necessary.

At q=.13 the absolute source cost and first-gap errors in normalized units averaged .00184 ± .00040 and .00286 ± .00082. The errors of the worst length and relative rate per host averaged .02357 ± .00153 and .01289 ± .00149. The 20% longer kinetic pulse multiplies all apparent lengths by $1/\sqrt{1.2}$, an 8.71% bias, while leaving normalized rates unchanged. It mimics a common rescaling. This is a candidate simulator test, with independently switchable terms, source controls, phase reference and exposure equality as explicit resources. No independent derivation of duration, ħ, or a material-independent clock law follows.
