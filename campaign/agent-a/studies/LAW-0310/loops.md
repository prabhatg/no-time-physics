# An alternative gauge measure with a count observable

[Rule and predictions](forecast.md) · [Enumeration and Arb](loops.log) · [SU(3) draws](color.log) · [Controls](controls.log)

## The field seen by a path

Use one independent SU(3) mark U at each point of the Poisson order, invariant in distribution under conjugation and inversion. For representation R set $q_R=\mathbb E\chi_R(U)/D_R$. A horizontal-then-vertical comparison crosses marks strictly left of its destination and in the half-open vertical interval (old,new]. Multiply on the left in increasing vertical rank. Reverse by the inverse. Restrict to covers for the Hasse test. The choice of two ordered null ranks, tie convention, boundary frame and mark distribution is extra structure. A straight chord in [the action test](action.md) and this routed comparison have different fluxes. This is a quenched random gauge field, with no fermion determinant or local backreaction. It can consult spacelike points in the chosen chart.

The benchmark is the familiar two-dimensional heat-kernel area law $\exp[-g^2 C_2(R) A/2]$ in a chosen positive area convention. See [Lévy on two-dimensional Yang–Mills](https://arxiv.org/abs/math/0101239), [Markovian holonomy fields](https://arxiv.org/abs/0804.2230) and [causal-set gauge constructions](https://arxiv.org/abs/0807.2066). Surface transfer does not supply a Lorentzian vacuum. For an ideal external rectangle, Schur's lemma gives scalar mean transport q per enclosed mark, hence $q^n$ at fixed n and $\exp(-\sigma_R A)$ for Poisson n, with $\sigma_R=\rho(1-q_R)$. This is a compound Poisson process. None of these identities establish confinement.

Exterior marks left of a subwindow require care. Use a frame defined by the accumulated exterior vertical product E(v). In that frame each interior jump becomes E⁻¹UE and retains its independent law conditional on the exterior. Simply erasing exterior factors from a given sample can change a trace from −1/3 to 1, as [the embedded Pauli control](controls.py) shows. Gauge transformations and averaging over a new field are different operations.

## Where the area goes on actual covers

Plant least and greatest endpoints. Order the n interior points by u, recording the permutation of v. Use all prefix maxima as one path, all suffix minima in forward order as the other. Between successive records no point can lie strictly inside their rectangle, including the first and last edges. Thus every step is a cover. The first path crosses no internal mark because each new vertical band has no earlier point in it. For a skipped point of the second path the first suffix minimum above it in v (possibly the top endpoint) lies to its right. Its mark is crossed exactly once. Suffix minima themselves lie on the excluded right boundary of their steps. Shared vertices are allowed.

Consequently the enclosed count is $K=n-R_n$ for R suffix minima. A strict two-point diamond always gives K=0. The relative ranks exposed from the right are independent uniforms on 1 through j, by the bijection from permutations to successive insertion ranks. Hence

$$G_n(q)=\mathbb E q^K=\prod_{j=1}^n(q+(1-q)/j),\qquad
0\le G_n(q)-q^n\le(1-q)H_n,\quad 0\le q\le1.$$

The bound follows by telescoping. At μ=ρA, Poisson averaging and Jensen bound the bias by $(1-q)[1+\log(1+\mu)]$. Fixed σA gives $O(\log\mu/\mu)$. At fixed q<1, increasing A instead gives an exponentially decaying mean with a different prefactor for q>0. An apparent finite-size tension must specify which limit is taken.

[Exhaustive comparison](loops.py) checks all 46,234 permutations through eight events against independent edge-band enumeration. For σ₃A=1 the ideal mean is .36787944. At μ=4,16,4096 the native means are .61895044, .45647637, .36867936. Arb at 150 bits sums through $2\mu+149$ with a geometric bound on the omitted probability and first two weighted moments. [Matrix trials](color.py) use 4096 independent loops for each of four laws at four densities, retaining 32 block totals, sums and sums of squares. No comparison failed the frozen six-SE diagnostic, maximum 3.46 SE across correlated tests. The two loop constructions use the same sampled marks per pair of observables.

## A transfer test which survives a perfect fundamental fit

Let $X=\mathrm{tr}_3(U)/3$ with real mean. Since $3\otimes\bar3=1+8$,

$$\sigma_8=\frac94\sigma_3-\frac{9}{8\rho}\sigma_3^2
-\frac{9\rho}{8}\mathbb E|X-\mathbb E X|^2.$$

The last two terms are an unavoidable shortfall from heat diffusion at nonzero σ₃ and finite ρ for this independent jump model. The upper bound is sharp on the tested range p=σ₃/ρ≤1. Take a random conjugate of diag(1,exp(iθ),exp(−iθ)), cos θ=1−3p/2. A center jump with probabilities p/3 for each nonidentity center element and otherwise identity has the same σ₃ and σ₈=0. No claim that the law of nature chooses either spectrum.

Even two fitted representations leave a test. Write D=diag(1,i,−i), J=diag(1,−1,−1). With probability 1−p do nothing. Otherwise A chooses J or D equally, B chooses D times a uniform center element. Conjugate randomly. Both have $q_3=q_8=1-p$. Because $\chi_6=(\mathrm{tr}_3 U)^2-\overline{\mathrm{tr}_3 U}$,

$$6\sigma_6=8\sigma_8-3\sigma_3+18\rho\mathbb E[(\mathrm{Im}\,X)^2].$$

The sextet ideal means are **.434598 versus .367879** at σ₃A=1. The finite path prediction replaces each Poisson exponential by the corresponding average of G. Lean and Z3 check the scalar character reductions after the stated representation identities. Higher representations create another obstruction. All jump energies lie in [0,2ρ] in these area units. Summing even one thermal weight per irrep on a circle diverges. A cutoff or unbounded diffusion term adds physics.

**Correlated rival.** Use the iid reference mixture of identity and Haar with Haar weight p. For a designated ordered pair multiply the joint law by $1+\epsilon[f(U)g(V)-g(U)f(V)]$ with $|\epsilon|\le1/2$. On the Haar part take $f=\mathrm{Re}\,\chi_3/3,\ g=\chi_8/8$, both zero on the identity atom. This preserves marginals. Conditional integration of a once-crossed marked point against either central weight is scalar and orientation independent, so the antisymmetric correction cancels on every simple single-loop character. On separately read one-mark faces the ordered cross moment changes by $\epsilon p^2/(18\cdot64)$ by character orthogonality. A two-face record is needed. This control assumes access to those faces.

## Counting, clock and ruler

For the external rectangle $W_R=\mathrm{Re}\,\chi_R/D_R$, conditioning on n gives

$$\mathrm{Cov}(N,W_R)=-\sigma_R A e^{-\sigma_R A}.$$

Independently tag a fraction η of the events and multiply this result by η. With an additional independent diffusion tension only the jump tension enters the prefactor, the total tension enters the exponential. For actual cover paths evaluate $\mathbb E[(N-\mu)G_N]$ instead. At μ=4 it is −.441291 at unit fundamental tension. A count-independent field on a fixed metric window predicts zero for the external test. Shared loss, fluctuating area, or a metric theory generating the same marked process can fake the response. At known μ the single-shot variance of $(N-\mu)W$ is at most μ. For fixed signal an order μ sample budget thus suffices, compared with order μ² for resolving an order 1/μ change of a mean with nonvanishing variance.

Separately, in a flat 1+1 diamond of duration T with area T²/2 use $\widehat T=\sqrt{2N/\rho}$. Two simultaneous identical diamonds spatially translated by d<T overlap in fraction $(1-d/T)^2$. Infer $d/T=1-\sqrt{N_\cap/N}$ when N>0. At the level of mean counts quarter-efficiency without recalibration halves the time estimate and preserves the ratio .25 at true d/T=.25. Selective half loss in the overlap changes its fraction from 9/16 to 9/23. These are large-count calibration tests, not unbiased finite-sample estimators. Absolute d needs T, synchronization and the assumed geometry. Neither instrument excludes a fundamental metric with identical joint records.
