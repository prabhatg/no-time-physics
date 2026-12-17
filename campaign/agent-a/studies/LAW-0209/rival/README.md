# Six readings leave static stability undecided

[Forecast](plan.md) · [Follow-up](limits.md) · [Coefficients](check.log) · [Replay](replay.sh)

**Certified counterexample, conditional on an analytical static model.** The Thomson residue and five exact values of the propagator permit three passive completions. Two have zero bare kinetic term. One of those has an attractive point contact with unbounded static energy. The other has a lower bound and passes the 1% whole-spectrum binding test. The fitted visible spectrum and gravitational budget of the main study are additional constraints. These synthetic data test inference from the photon readings alone.

## The shared current and distinct ultraviolet spectra

Use electron units, \(Q=k_E^2/m_e^2,\ \alpha=1/137.036,\ Z=4\pi/\alpha\). Physical exchange between conserved unit currents is \(4\pi\alpha D(Q)/m_e^2\). Define

\[
 D(Q)={1\over QX(Q)},\qquad X(Q)=\eta+\int {t\over t+Q}\,dw(t),\qquad \eta+\int dw=1.
\]

All cases share the free Dirac contribution \(dw=(2v-2v^3/3)dt/(Zt)\) on \(4\le t\le10^{10},\ v=\sqrt{1-4/t}\). Let \(W\) be its norm. Set \(a=.01\), \(T_i=10^{10+2i}\) for \(i=1,\ldots,6\), \(T=T_6\). B has \(\eta=a\) and six weights \(b=(1-W-a)/6\) at these squared masses. The auxiliary inverse weights represent a current susceptibility. They are distinct from the observable photon pole residues.

Pin \(q=(\alpha^2/4,1/4,1,4,16)\). For \(V\ge T\) let \(R=(T_1,\ldots,T_5,V)\). Use

\[
 h_V(Q)={Q\prod_j(Q-q_j)\over\prod_i(Q+R_i)}
 =1-\sum_i c_i(V){R_i\over Q+R_i},\qquad
 c_i(V)={\prod_j(1+q_j/R_i)\over\prod_{\ell\ne i}(1-R_\ell/R_i)}.
\]

The equality follows by residues and the value at infinity. Evaluation at zero gives \(\sum c_i=1\). C uses \(X_B-a h_T\). I uses \(X_B-a\int_0^1 h_{T/y^2}\,dy\). Both have \(\eta=0\). At each finite V the first five increments have \(|a c_i|\le a|c_i(T)|<.0002\) while \(b>.16\). The last coefficient decreases from \(1.010204\) or below to 1, so the mobile pole always adds positive weight. B's original pole at T stays in I. The Dirac cut is unchanged. This proves passivity of the inverse measures with exact equality at the pins irrespective of rounding.

**Certified by exact rational identities and Arb.** The five shared X values are .999999997938, .999962286474, .999859633082, .999551088960 and .998909907018 to the shown precision. At \(Q=T\) the averaged perturbation is \(2(1-\pi/4)h_T\), so a sufficiently precise sixth measurement separates this trio.

| Case | η | X(T) | D(T) relative to B | \(\lim_{Q\to\infty}D\) | Static gate |
|---|---:|---:|---:|---:|---|
| B | .01 | .09274461 | baseline | 0 | ≤.894704% |
| C | 0 | .08779461 | +5.63815% | \(5.747670545165\times10^{-22}\) | collapse |
| I | 0 | .09062005 | +2.34447% | 0 | ≤.894704% |

## Gauge realization and positivity of D

**Analytical, with certified Schur algebra.** At finite quadrature take the Euclidean quadratic gauge action

\[
 {\eta\over4}F(A)^2+\sum_i w_i\left[{F(B_i)^2\over4}
 +{t_i\over2}(A-B_i-\partial\phi_i)^2\right]
 +i\sqrt{4\pi\alpha}\ J\cdot A.
\]

Independent gauge shifts of A and each \(B_i\) shift \(\phi_i\) by the difference of their gauge functions. A conserved external current couples only to A. Integrating transverse \(B_i\) gives the inverse \(QX\). In unitary gauge with positive η, canonically rescale each field by its square-root kinetic coefficient and orthogonally diagonalize the nonnegative mass matrix. The sole common shift mode is massless with norm squared \(\eta+\sum w_i=1\), so its coupling is the supplied Thomson charge. Quantizing the two Maxwell and three per massive vector physical polarizations gives nonnegative norm. With η zero, integrate the algebraic A first. For \(M=\sum w_i t_i\), the remaining mass form is the weighted variance of the \(B_i\) with weights \(w_i t_i\), and the source couples to \(\sum w_i t_i B_i/M\) with a local exchange \(1/M\). The common mode again has norm one. This quantizes the finite quadratic system. The electron cut is supplied as a susceptibility and cannot be counted again as a dynamical loop.

Equivalently \(QX\) has derivative \(\eta+\sum_i w_i t_i^2/(t_i+Q)^2>0\) on real gaps. Its interlacing zeros, including zero, exhaust the degree and give positive residues. In the continuum this yields

\[
 D=1/Q+C_0+\int d\nu(t)/(Q+t),\qquad \nu\ge0.
\]

Indeed, approximate dw by positive probability quadratures including the bare atom at infinity. The measures \(d\nu/(1+t)\) plus the contact at infinity have bounded norm from D(1), and subsequential weak limits on the compactified half-line preserve every positive-Q reading. The gap below 4 for the massive poles stays open. The contact is the large-Q limit by dominated convergence. This is a positive spectral realization for conserved sources. It does not construct an interacting microscopic charged theory or its stress tensor. In I, M diverges, so a direct algebraic elimination using finite M would be invalid.

## Whole-spectrum static test

**Analytical estimates with certified finite bounds.** Use \(H=p^2-\alpha/r\) plus the static corrections in electron units. At η zero and finite M, \(C_0=1/M\) by monotone convergence. In C this adds \(-4\pi\alpha C_0\delta^3(r)\). Smooth normalized packets of radius \(1/k\) with nonzero center have negative energy of order \(k^3\) against a positive kinetic cost of order \(k^2\). This rejects the unregulated static form without deciding the fate of a renormalized point interaction.

For B and I write \(Y=QD-1\). Jensen's inequality on the probability weights gives \(0\le Y\le LQ\) with
\[
 L\le (v_c^3/3-v_c^5/15)/Z+1/T_1<.000155,
\]
where \(v_c\) is v at the cut endpoint and L is the inverse t moment. Both cases obey \(X\ge a\int_0^1 (1+y^2 Q/T)^{-1}dy\). For \(Q\le T\) the integral exceeds \(2/3\) from \(1/(1+x)\ge1-x\). Hence \(Y\le149\). For \(Q>T\) integrate just to \(\sqrt{T/Q}\) to obtain \(Y/\sqrt Q\le2/(a\sqrt T)\). Thus \(Y\le A\sqrt Q\) using A equal to the square root of 149 times the certified L cap. This forces zero contact.

Since \(\nu([0,k^2])\le2Y(k^2)\), integrating the Yukawa weights by parts gives \(\int e^{-r\sqrt t}d\nu(t)\le2A/r\). The additional attraction is bounded by \(2\alpha A/r^2\). The three-dimensional Hardy inequality therefore gives
\[
 (1-c)p^2-\alpha/r\le H\le p^2-\alpha/r,\qquad c=8\alpha A<.008868.
\]
The Coulomb ground energies bracket the binding between \(B_0=\alpha^2/4\) and \(B_0/(1-c)\). The fractional increase is at most .00894704. This bound permits an infinite total massive residue, for which a bound through that total would fail.

## Two cutoffs and the order of limits

**Analytical follow-up after the initial scores.** Define \(I_\epsilon\) by clipping y from below at ε in I. The calibration remains exact. At every positive ε, η is zero and the first moment is finite. Since \(c_6(T/y^2)=1+O(y^2)\), the contact is asymptotic to \(\epsilon/(2aT)\) as ε tends to zero. Alternatively omit the interval \(0<y<\epsilon\) from the perturbation. This leaves bare fraction \(a\epsilon\), preserves every pin, and has the same uniform stability estimate as I because the missing part of the tail is replaced by bare weight.

For the clipped family also multiply the physical exchange by the parent Gaussian \(\exp(-Q/\Lambda^2)\). At fixed finite Λ, \(D\le1/Q+L\) gives an integrable Fourier majorant after smoothing. Pointwise convergence as ε vanishes therefore gives uniform convergence of the potentials and convergence of ground energies. Removing Λ next gives the ground energy of I. Indeed the smeared potential averages translated copies with a positive normalized Gaussian, so its ground energy cannot go below the unsmeared infimum. Smooth trial states approaching that infimum recover the reverse limit by the approximate identity and the Hardy form bound. Conversely, at fixed positive ε the smeared contact on a Gaussian packet with density transform \(\exp[-Q/(4k^2)]\) gives a negative term proportional to \(C_0(\Lambda^{-2}+1/(4k^2))^{-3/2}\). Taking \(k=\sqrt\Lambda\) drives energy to minus infinity. Sending ε to zero afterwards leaves minus infinity. The limits disagree in this literal Hamiltonian.

## Identifiability and scope

The construction works with arbitrarily many distinct positive pins by taking one additional heavy denominator, increasing its scale and spacing, and choosing sufficiently small a to retain positive weights. This gives counterexamples for any finite **design**, without claiming ambiguity for every possible data vector. For instance X equal to one at one positive reading forces all weight to infinity in this class. Values on a real interval, or exact points with an accumulation point inside the analytic domain, determine D by analyticity. Its large-Q limit then fixes the contact and Stieltjes inversion fixes the spectrum. An independent four-current coefficient in a different scattering action is outside that assertion.

All momenta, lengths, energies and clocks here use the supplied background metric and electron scale. No time or distance is inferred from records. A fundamental metric remains allowed. The charged spectrum, stress budget, experimental accessibility at T and ultraviolet validity of the static Hamiltonian remain open.

Run bash replay.sh with the parent pinned environment and Lean 4.19.0. [Lean](Guard.lean) proves the finite pin product, row and energy arithmetic. [Z3](guard.py) and [follow-up Z3](limits.py) certify local inequalities. [SymPy and Arb](check.py) certify symbolic residues and numerical enclosures. The continuum and quantization arguments are analytical and have no machine-checked proof.

## Extension to the fitted spectrum with its integrated stress held fixed

[Follow-up forecast](budget.md) · [Certified bounds](budget.log) · [Code](budget.py)

**Conditional analytical construction with certified margins.** Start instead with the matched k=5, η=0 solution of LAW-0208. Use its bounds \(53<M/{\rm GeV}<54,\ 16<g<17\). This construction applies to *any* five positive pins below \(10^{12}\) in electron units. One choice uses Bohr and electron momenta, then 1, 10 and 200 GeV. The alternative has η=.01 while matching those readings and the integrated induced stress coefficient exactly. It changes the allowed heavy spectrum.

Use only the five degenerate heavy hypermultiplet rows. In the following \(t\) and \(A_0=4M^2\) are in electron squared units. On their original unsuppressed band up to \(A_0+12/(g m_e^2)\), where \(m_e\) in the denominator is in tower units, each row has \(J=2v,\ T_s=v^3/6,\ v^2=1-A_0/t\). Hence stress per inverse weight is \(Z(t-A_0)/12\) times the fixed unit conversion. All seven intervals below lie inside the band since \(A_0<10^{11}\) and \(12/(g m_e^2)>10^{39}\).

Take \(s\) log-uniform on [1,10] and \(R_i=s\,10^{14+4(i-1)}\), \(1\le i\le7\). Use the same partial fractions as above with the first five poles and a sixth chosen at \(R_6\) or \(R_7\), denoting the two functions by \(h_6,h_7\). Set

\[
 H_j=\sum_{i=1}^5 R_i+R_j+\sum_\ell q_\ell-A_0,\qquad
 \lambda=H_6/(H_7-H_6),\qquad
 X_{\rm new}=X_{\rm old}+a\,\mathbb E_s[(1+\lambda)h_6-\lambda h_7].
\]

Expanding at infinity gives \(\sum c_i R_i=\sum R_i+\sum q_\ell\) for each six-pole choice. The stress change is therefore proportional to \((1+\lambda)H_6-\lambda H_7=0\) pointwise in s. Thomson and the five readings are unchanged by the numerator zeros. The extra bare fraction is a photon kinetic term, with no additional induced gravitational coefficient assumed here.

The original weight density of these five rows per \(d\log s/\log 10\) exceeds .01336 on each interval. We have \(0<\lambda<1/9000\), \(|c_i|\le(1.01/.9999)^5\), and on the first five intervals at least one denominator factor has magnitude ≥9999. The sixth interval only loses weight. Thus any loss is below .011 and any increase below .000002. The resulting density is positive. On the seventh interval the increase is strictly positive, **violating the fixed k=5 unit filter cap**. With six identical rows instead, use the same filter for all six equal to the new density divided by the unfiltered six-row density, extended as 5/6 elsewhere inside the band and zero outside. It lies in [0,1] and weights stress and current identically. This is a broader model class than the optimized threshold rule.

The electron inverse moment is at most \(4/(15Z)\). All other weights have \(t>160000\) from the muon threshold upward, so \(L\le4/(15Z)+1/160000\). Now \(Y\le99\) everywhere from η=.01. The preceding Hardy argument bounds the whole static binding shift by **.742747%**. The compact η=0 starting spectrum retains its contact collapse. This extension keeps the other rows, including the original magnetic compensation, fixed by construction. It does not establish magnetic cancellation after adding a species, a fully regulated action for that filter, the same finite-wave stress, identical production, or agreement with charged-particle data.

More generally, for n prescribed positive pins use n+1 separated heavy bins of positive mass in a compact η=0 measure. Average the corresponding rational perturbation by drawing one pole independently from each bin with its conditional measure. The coefficients are uniformly bounded on separated compact bins. A sufficiently small positive bare increment preserves positivity, and the resulting separated spectral weight has finite norm \(1/\eta-1\), so even the Coulomb comparison gives a finite lower bound. This general argument requires freedom to reweight the bins and guarantees neither 1% precision nor a stress constraint.
