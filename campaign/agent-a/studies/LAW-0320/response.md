# What survives eliminating interacting matter?

## Source and accessible state

Use the [LAW-0319](../LAW-0319/transfer.md) open staggered chain at half filling. Set $e=c=\hbar=1$. For signs $s_i=(-1)^i$, integer field $L_i$ determined by $L_i-L_{i-1}=n_i-(1-s_i)/2$ and zero exterior flux, write $X_i=L_i-s_i/4$. Write $a_i$ for the link lengths, $v_i$ for half the sum of incident lengths, L for the open length and $T_i$ for the Hermitian unit hop with matching flux change. The model is

$$H_0=m\sum_i s_i(n_i-n_{\rm sea,i}) +\frac12\sum_i\left[a_i X_i^2-\frac{T_i}{\sqrt{v_i v_{i+1}}}\right],\quad D=\sum_i a_i X_i,\quad H(q)=H_0+qD+Lq^2 I/2.$$

An externally imposed uniform flux shifts the boundary sector. Supplying this drive requires work and an extended source or correlated endpoint operations. In a sudden switch from the neutral ground state the mean injected work is $q\langle D\rangle+Lq^2/2$ and its variance is $q^2\operatorname{Var}D$. Both are checked in [field.py](field.py). The static field is the ground energy derivative divided by L, $q+\langle D\rangle_q/L$. A new source self-energy $\lambda q^2 I$ changes work and its derivative without changing any gap or fixed-source probability. We assume its absence. No fit at the test source is used.

## Two meanings of elimination

**Literal site elimination.** Insert four sites on the central bond by two nested third splits. Keep the 20 configurations where sites 3–6 have their sea occupations. In the remaining 232 configurations the two neutral pairs can fluctuate and exchange particles with the exterior. For blocks A, B, C of H the exact equation for the retained component u is

$$[A+B(E-C)^{-1}B^\dagger]u=E u.$$

It holds off the poles of C. The eliminated component is $(E-C)^{-1}B^\dagger u$. In the time domain it contributes both an initial-state term and an integral over earlier u with kernel proportional to $B\exp(-iCt)B^\dagger$. This is a direct consequence of solving the eliminated linear equation. The spectral parameter cannot simply be dropped. A nonzero negative derivative $-B(E-C)^{-2}B^\dagger$ detects this dependence on pole-free intervals. [Lean](Response.lean) checks the scalar elimination identity.

[Independent bit-string construction](audit.py) assembles the q=.13 matrix directly, checks it against the shared generator, eliminates the two pairs in both orders and together, and reconstructs the first two eigenstates. Block differences are below 1e−7 and eigen-equation residuals below 1e−9. The evaluator uses the full eigenvalues in this check. It verifies the identity, without predicting those eigenvalues. At m=.02 the retained ground and excited weights are .20966 ± .00048 and .15560 ± .00199. At m=1 they are .40007 ± .00384 and .25149 ± .00128. Mean operator-norm changes in the effective Hamiltonian between these energies are 9.92 ± .50 and 29.16 ± 1.97, respectively. The E-dependence can be strong near discarded poles.

**Dressed spectral approximation.** Instead retain the lowest k neutral modes P and write $Q=1-P$. Add up to four directions at zero source, orthogonalizing on Q. For i=0,1 these are

$$u_i=[Q(H_0-E_i)Q]^{-1}QD|i\rangle,\qquad b_i=QD|i\rangle.$$

The inverse acts only on Q. The first two directions supply the omitted first derivative of each isolated eigenvector up to sign. The next two restore the action of D once on each target state. Project the *whole* source law onto this fixed space. This is a [reduced basis method](https://arxiv.org/abs/2203.05284). It takes the full neutral microscopic Hamiltonian, its eigenvectors and the specified D on **each finer chain** as input. The 20 neutral modes have the dimension of the old six-site chain. They are nonlocal dressed states. The trials do not infer the microscopic refinement from six-site readings alone.

For an isolated eigenvalue, solving the projected first derivative equation gives the exact full-space derivative with this basis. The residual projected out of the space is then second order. In a finite gapped neighborhood the Rayleigh error is fourth order and the derivative error third order by analytic expansion. This local argument supplies no uniform accuracy at finite q or a nearby crossing. Adding directions lowers each ordered Ritz eigenvalue, but a difference of two such bounds need not improve.

## Frozen comparison

[Protocol](plan.md) · [Data](field.dat) · [Results](field.log) · [Audit](audit.log). 36 independent irregular hosts (12 each at boost factors 1,4,16), no exclusions, 390–481 events, plus a regular control outside the summaries. The parent six-site ring is opened and the middle link divided into thirds once or twice. Both masses and all methods share each host. Quench to q=.13 from the neutral ground state, wait 288 arrivals, measure population outside the original 20 modes. All summary errors below are median absolute errors over hosts. Energies are in unit-coupling units and fields in unit-flux units.

| Sites, mass | Unchanged six-site gap error | 20-mode gap error | 24-mode gap error | 24-mode field error | 24-mode leakage error |
|---|---:|---:|---:|---:|---:|
| 8, .02 | .00876 | 1.45e−6 | 1.46e−6 | 1.36e−7 | 2.48e−8 |
| 8, 1 | .00798 | 1.11e−4 | 1.88e−5 | 4.58e−8 | 1.39e−8 |
| 10, .02 | .01058 | 5.03e−7 | 2.69e−7 | 5.42e−8 | 1.35e−8 |
| 10, 1 | .00604 | 1.04e−4 | 2.97e−5 | 3.81e−8 | 2.38e−8 |

The four 24-mode mean gap errors with one SE in table order are (1.56 ± .13), (19.31 ± 2.28), (.503 ± .072) and (28.59 ± 2.96) times 1e−6. Maximum moving-rest statistic 2.40. The k=2 control with four extra directions misses the light eight-site gap by .00180 median. At q=.37 the two heavy 24-mode errors reach .000444 and .000765, above the .13 threshold. A good static fit has a finite domain.

## Sharp records are more demanding than spectra

**Lean plus analytical reduction.** Suppose a fixed subspace containing the full-support neutral vacuum closes exactly under arbitrary switches between H(0) and H(q). Its orthogonal projector commutes with both Hermitian generators and hence with D for q nonzero. The real matrix identity in [Closure.two_sources](Closure.lean) checks this subtraction. For diagonal records separating every pair of configurations, a commuting projector has zero off-diagonal entries. Fixing a vector with no zero entry forces its diagonal to be one. **Closure.identity proves this finite implication.** On the connected half-filled hopping graph the neutral ground state has full support by positivity of the ground vector. Complex matrix entries obey the same commutation argument.

For generic independent positive link lengths, distinct occupations give distinct dipoles. The cumulative flux vector recovers the occupations, so each collision lies on a proper hyperplane. The present nested splits impose exact relations and full dipole separation is **not** assumed on them. Even on arbitrary positive lengths, moving r particles from left-packed to right-packed on 2r sites uses r² monotone hops, each decreasing D strictly. The powers of D on the vacuum therefore span at least r²+1 dimensions by Vandermonde independence. On ten sites this excludes exact 24-dimensional closure even for the split mesh. If every local field is retained sharply, the fields jointly separate configurations on every mesh. Z3 checks flux separation, uniform collisions and a separating power-of-two example for 4 through 12 sites.

**Measurement alternative.** Let V embed the 24-dimensional model. With $P'=VV^\dagger$, compressed fields need not commute. The missing products pass through $1-P'$. In the ten-site light runs the endpoint commutator has mean norm .22021 ± .00105, although its ground-to-first element is only .0000193 ± .0000030 in magnitude. This is a failure of the compressed operator algebra. The full theory respects equal-time commutation.

A joint positive measurement $F_x=V^\dagger|x\rangle\langle x|V$ reproduces all one-shot configuration probabilities on embedded states. Closure.frame proves normalization in real coordinates. This measurement retains the fine outcome labels. In the q=.13 ground-state test the joint endpoint distribution differs from the full answer by mean total variation (3.18 ± .37)×10⁻⁶ for ten light sites. Multiplying compressed marginals gives a mean absolute ++ error of (3.01 ± .29)×10⁻⁵ relative to the joint effect.

Now sharply read the full microscopic configuration in the **neutral** ground state and ignore the outcome. The probability of leaving the model is $\sum_x |\psi_x|^2(1-P'_{xx})$. It can vanish only for full support of the projector on every configuration with positive probability. Response.read_exit proves the positive-sum step. The ten-site means are .81944 ± .00092 at m=.02 and .53487 ± .00470 at m=1. This is a particular fine projective intervention. Reading just the endpoints or implementing a different instrument with the same effects need not cause this loss.

## A rival to moment-based dynamics

An independent mathematical reviewer supplied an exact five-gap example. Give integer gaps 1 through 5 dipole weights (1,0,54,0,25)/80 or (0,16,0,64,0)/80, with only ground-to-excited couplings. The two models agree on moments of orders −2, −1, 0, 1, respectively .1,.3,1,3.6. These fix the Gram and projected neutral and dipole matrices on the ground state, its dipole and inverse-gap derivative. At time π the second-order leakage coefficient $4\sum_j w_j\sin^2(\pi j/2)/j^2$ equals .4 versus zero. Exact fractions and Z3 check this distinction. This broader spectral rival illustrates the need for a dynamic holdout. It is outside the specified local chain family.
