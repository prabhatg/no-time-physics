# An interacting past erases the fresh-patch fringe

[Independent plan](patch-plan.md) · [Python](patch.py) · [Draws](patch.dat) · [Log](patch.log)

The finite visibility of the [fresh rectangle](../LAW-0339/continuum.md) depends on its preparation. **With a macroscopic past the same patch switch has visibility tending to zero in probability**, even though the patch area still scales as $1/r$. This result concerns the prescribed independent oscillator inputs and a coherent comparison with the same exterior. It uses neither a whole-square inverse convergence theorem nor typical-order simulations as a premise.

## Which intervention?

Take the primary unit square, and a centered null rectangle of area $1/r$ with equal side lengths. The ket runs the full circuit. The bra turns off only the couplings whose two endpoints both belong to the patch. The input records, all interval counts and external gates are identical between the histories. This compares two controlled circuits, since removing a comparability in an actual order could also change the exterior intervals.

All gates outside the lower rectangle bounded by the patch's upper corner can run last. Their common unitary cancels in the overlap, even if it changes the outgoing state. Inside this lower rectangle the events outside the patch form a past-closed set E. Run E first and denote its input positions by e, distributed as a centered Gaussian of covariance I/2. The branches share the same wavefunction on E. The later patch gates use only its positions as controls, so one can integrate over e without a physical measurement. In the notation below C is the internal patch coupling matrix, D=I−C, G its inverse, B the direct coupling from E into the patch, $H=B G_E$ and $h=He$. The full inverse from E to the patch is $F=GH$. The two conditional centers are h and F e.

## Exact reduction before taking a limit

In the bra, patch position $x=y+h$ with y the independent fresh Gaussian, covariance I/2. Dividing the ket by the bra gives the factor

$$
\exp[y^TCx-\|Cx\|^2/2-i x^TCx/2].
$$

Set $R=I+HH^T$ and $W=I-C/2$. Given x, y has mean $R^{-1}x$ and covariance $(I-R^{-1})/2$. Thus the exact overlap is

$$
z^{-2}=\det R\det S,\qquad S=W^T R^{-1} W+C^TC/4+i(C+C^T)/4.
$$

Choose the continuous square root by summing the individual arguments of $1+i\lambda$ for generalized eigenvalues of the imaginary part relative to the positive real part. No inverse of a symmetric action is required. This identity also gives the complex phase when finite. Setting H=0 recovers the fresh calculation. Conditional on the two histories the balanced port probabilities are $(1\pm\operatorname{Re}(e^{i\theta}z))/2$ for one real field. Both outcomes count.

A useful sharper bound follows from the Gaussian phase-space density. At fixed e, each pure conditional state is a phase-space displacement of its fresh version. The squared modulus of their overlap is proportional to the integral of the product of the two Wigner densities. This follows by inserting their position-wavefunction definitions and doing the momentum Fourier integral. Completing the square gives the centered squared modulus times $\exp[-\Delta^T(V_P+V_Q)^{-1}\Delta/2]$, where Δ is the difference of phase-space centers and V are the symmetrized covariances. Minimizing the quadratic form over the momentum displacement keeps the inverse of the sum of position covariance blocks. With $L=F-H=CF$ and $M=I+GG^T$, the conditional modulus is therefore at most $|z_{fresh}|\exp[-e^TL^TM^{-1}Le/2]$. Average over e after applying the triangle inequality. This proves

$$
|z|\le |z_{fresh}|\,\det(I+L^TM^{-1}L/2)^{-1/2}
\le \left(1+\frac{\|L\|_{op}^2}{2\|M\|_{op}}\right)^{-1/2}.
$$

The first bound was added after the initial numerical comparison. All saved trials check it. Extra incoming columns of L cannot weaken the bound because $LL^T$ adds their positive Gram contributions. The phases or the signed coefficients themselves need no positivity assumption.

## A proof using finite exterior boxes

Translate the lower patch corner to zero and rescale both null coordinates by $\sqrt r$. The patch becomes $[0,1]^2$ with intensity $1/\epsilon$. For any fixed K, the box $[-K,1]^2$ eventually lies inside the physical square. Every interval between two points in this box stays there. Thus its internal couplings and all inverse entries with those two endpoints agree exactly with the full calculation. The inverse entry is a finite sum over increasing chains, each confined to that interval. Additional incoming points outside the box do not alter these columns of F.

On this fixed box the law of large numbers gives convergence of the rescaled C to the integral operator with kernel

$$
k(u,v)=2(1-2uv+(uv)^2/2)e^{-uv}
$$

on positive null differences, zero otherwise. In detail, match sample cells to points in a fine finite grid with vanishing unmatched fraction, then refine the grid slowly. Empirical rectangle counts times ε converge uniformly to areas by bounding rectangles between grid approximations. The scaled matrix kernels then converge in measure except on null coincidence boundaries, and are uniformly bounded on count sequences with the expected limiting density. This implies Hilbert–Schmidt convergence in probability. Both the patch and each fixed exterior subrectangle can be included by cutting the grid along their boundaries. The same argument applies at fixed total count n with $r=n\epsilon$ since the number in each fixed rescaled box concentrates. Every fixed $m^2$ gives the same limiting kernel because $m^2/r$ vanishes. Powers of the limiting operator are bounded by ordered simplex integrals with a factorial per axis. The Volterra inverse exists and the bounded inverse perturbation identity gives convergence in operator norm for each fixed box. Its strictly causal part converges in Hilbert–Schmidt norm by multiplying by C. In particular M on the patch has a finite deterministic limit in operator norm.

For a fixed rescaled exterior the determinant also converges. Let $S_0$ be S with R=I. Then $S-S_0=W^T(R^{-1}-I)W$ converges in trace norm since H converges in Hilbert–Schmidt norm, and $\operatorname{Re} S_0\ge I/2$. The additional determinant factors relative to the fresh result are ordinary Fredholm determinants of R and $I+S_0^{-1}(S-S_0)$. They are finite and nonzero since W is invertible and $R^{-1}$ is bounded below. Continuity along H multiplied by a number from zero to one selects the root. Any fixed K>0 gives strict suppression, since the short positive intervals near the lower corner make CF nonzero. This separates a freshly prepared patch from one with a finite surrounding region.

For **growing** available past, we need the continuum inverse only on successively larger fixed boxes. Here is an independent argument for the large-area behavior. The double Laplace transform of k is $H_0(z)=\int_0^\infty t^2e^{-t}/(z+t)\,dt$ with z the product of the two transform variables, by integrating one axis first. Hence

$$
1-H_0(z)=z\int_0^\infty\frac{t e^{-t}}{z+t}\,dt .
$$

To see why $H_0/(1-H_0)$ is the Stieltjes transform of a positive measure, approximate the probability density $te^{-t}$ by positive finite point masses $w_j$ at positive $t_j$ preserving the limits of its first and reciprocal moments. Truncation and ordinary quadrature followed by normalization suffice. The rational function $f(z)=\sum_j w_j z/(z+t_j)$ has positive derivative on each real interval away from poles, one zero in each consecutive pole gap and one at zero. These exhaust its zeros by degree. Thus $1/f-1$ is a sum of positive simple fractions. Their total weight is $\sum w_j t_j\to2$, and the residue at zero is $1/(\sum w_j/t_j)\to1$. Take a weak subsequence of the measures on the compactified nonnegative half line. The kernels $1/(z+t)$ for z positive extend by zero at infinity. In the limit taking z to infinity and to zero in $zH_0/(1-H_0)$ gives total finite weight 2 and mass 1 at zero. The strict inverse kernel is consequently

$$
g(u,v)=\int J_0(2\sqrt{tuv})\,d\nu(t),\qquad g(u,v)\longrightarrow1\quad(uv\to\infty).
$$

Indeed the double Laplace transform of each Bessel term is $1/(z+t)$ by single-axis integration, and bounded convergence applies since $|J_0|\le1$ and it decays at infinity. The transform verifies $g=k+k*g$ and Volterra uniqueness identifies the solution on every finite box. It also gives $g\to2$ at zero.

Now choose the unit-norm input constant $2/K$ on $[-K,-K/2]^2$ and zero elsewhere. For any patch point every incoming area from this source is at least $K^2/4$. Consequently the continuum F acting on this input gives $(K/2)(1+o(1))$ uniformly on the patch. L acting on it gives $(K/2)(C\mathbf1+o(1))$ in norm. The limiting $C\mathbf1$ is nonzero, for example near the lower corner. For any requested lower bound choose a **fixed** K large enough, then pass to high density in that box. This proves $\|L\|_{op}\to\infty$ in probability with no exchange of limits. The visibility bound gives $|z|\to0$ in probability and in mean by boundedness. Both output probabilities approach one half for any fixed number of positive copies, indistinguishable by this reading from total dephasing. The argument supplies no finite-density rate. It does not assume that all orders, or gravity-biased ensembles, have these statistics.

## Energy, resources and a rival

For the full branch the exterior increases mean patch position energy by $\|F\|_{HS}^2/4$ relative to the fresh ket in the supplied unit oscillator Hamiltonian. The corresponding bra contribution is $\|H\|_{HS}^2/4$. The ket contribution diverges in probability by the same test vector. Moreover every final mode has position and momentum variances at least 1/2 because its incoming position and momentum each enter with unit coefficient, from independent vacuum inputs. Thus the total work above vacuum in the full branch is at least the ket position contribution. These are conditional quantum means at a given order. They do not prove a divergent energy per mode or give a physical energy density without a conversion of oscillator units. Future pulses can change stored momenta and work even when their common action cancels in the fringe.

A rival prepares an incoming-reference correction. Compute the external contribution h coherently, use the earlier **residuals** $y_j=x_j-h_j$ as internal controls, and add h back to the outputs. Use the fresh phase on y plus the common phase $h^Ty/2$. Both branches then share the same exterior-dependent displacement and phase, so the overlap is exactly fresh. Every needed $h_j$ is in the causal past of an internal successor. This requires an additional separation of external and internal signals plus control of a compensating phase. An incoming displacement test distinguishes it. A source vector e drives the full ket by Fe in the original rule but by He in this rival. Their difference Le grows for the collective source above. Neither a classical record of h nor selection of successful erasures is free. If the exterior retains a branch label, coherence can be lost even with perfect compensation.

The patch selection, rank wiring, oscillator input and work reference, phase comparison and signal routes are supplied. Neither an autonomous duration nor a physical length follows. A fundamental metric with these records survives.

## Held fixed-count experiment

|n|m²|Embedded visibility|Fresh visibility|Paired loss ± 95% half-width|
|---:|---:|---:|---:|---:|
|64|0|.87451|.89974|.02523 ± .00649|
|64|1|.93828|.94544|.00716 ± .00203|
|2048|0|.82565|.89481|.06916 ± .00381|
|2048|1|.88549|.92074|.03525 ± .00215|

The registered .02 loss gate at 2048 passes at both masses. The direct full-order complex calculation and reduced determinant agree through n=128 within 1e−9. At n=2048 the ket's mean extra position energies are .80922 and .49753 respectively. The intervals use a Student multiplier over twelve independent draws and describe sampling variation. No per-trial port sampling or physical detector error is included.

Run `python -B patch.py >patch.log` with the study dependencies. The data rows give n, draw, mass squared, patch count, exterior count, the complex embedded and fresh amplitudes as real and imaginary pairs, embedded visibility, fresh visibility, paired loss, the sharpened upper bound and the ket and bra exterior position energies. The code uses ordered coordinate prefix counts, directly checked against matrix multiplication for n≤128. This evaluator was written independently of the other LAW-0340 implementations.
