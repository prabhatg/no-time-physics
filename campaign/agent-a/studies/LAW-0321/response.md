# The finite source experiment

[Protocol](plan.md) · [Agent B extension](B-plan.md) · [Hamiltonian](ensemble.py) · [Mobile source](mobile.py) · [Interval proof](bounds.py) · [Results](bounds.log)

## What was held fixed

Each patch has n=3,…,7. Sort one null coordinate and permute the ranks on the other. Count intervals with k interior points as $N_k$. For each n average $\exp[-.05(n-2N_0+4N_1-2N_2)]$ over all labeled permutations and multiply by $5^n/n!$. There are 5,910 permutations summed over sizes. The product of the three patch weights is $\pi(g)$. A frame and three marked regions are supplied. This is a positive statistical construction. Use $W_i=n_i/5$, lapse and length $N_i=a_i=\sqrt{W_i}$, site lapse $r_i$ the mean incident lapse and dual volume $v_i$ half the sum of incident lengths. A subdivision retains the lapse and splits length. These assignments, $\beta=2$, $e=m=c_{\rm light}=\hbar=1$ and the absolute zero of energy are inputs.

Open, half-filled, four-site staggered matter has charges $d_i=b_i-(1-s_i)/2$ for binary occupation $b_i$ and $s_i=(-1)^i$. Set $L_i=\sum_{j\le i}d_j$, $X_i=L_i-s_i/4$ and take the inherited [centering convention](https://arxiv.org/abs/2206.05308). With $T_i$ exchanging adjacent unlike occupations, use

$$ H(q)=\sum_i r_i s_i d_i+\frac12\sum_i W_i(X_i+q_i)^2-\sum_i\frac{N_iT_i}{2\sqrt{v_iv_{i+1}}}. $$

The two color factors have diagonal entries $k\sum W_i$ and $a_0+a_2$, off-diagonal .1, with $k=j(j+1)/2$ for j=1/2,1. One copy has 6×2×2 states. The neutral weight $P_0\propto\pi Z^2$ includes an identical spectator. It reproduces the parent [joint table](joint.dat). Changes to visible matter multiply this weight by its partition ratio. The mobile extension replaces four degenerate neutral labels by four heavy-pair configurations. It does not change the spectator. All thermal sums include ground energies.

## The sign rule

Write $R(g)=Z_{\rm on}(g)/Z_{\rm off}(g)$, $n=n_1$ and $f(n)=-\log E_0[R\mid n]/\beta$. Then

$$ \Delta E[n]=\frac{\operatorname{Cov}_0(n,R)}{E_0R},\qquad
\frac{d}{dt}E_t[n]\bigg|_{0}=-\beta\operatorname{Cov}_0(n,\Delta F),\qquad
P_t\propto P_0\exp(-t\beta\Delta F). $$

Here $\Delta F=-\log R/\beta$. The derivative refers to a statistical interpolation. Actual changes in a Hamiltonian may have nonlinear free energy. The finite shift is nonpositive when f increases, since every pair contributes $(n_i-n_j)(R_i^{\rm cond}-R_j^{\rm cond})\le0$ to the symmetrized covariance. Strict inequality needs a strict pair of positive mass. The opposite ordering reverses the bound. Positivity of f alone has no implication. If exterior weights are independent, common monotonicity at fixed exterior suffices. With correlated exteriors use conditional averages, as illustrated by [Z3](gates.py). [Lean](Mean.lean) proves the finite inequality, product averaging, normalized algebra and first-order algebra conditional on the quotient derivative. The calculus and physical identification are analytical.

[Agent B](https://github.com/prabhatg/no-time-physics/pull/682) found the single-chain zero of the source-even response. We reproduce −.46871885 in contact units $c W_1 q^2$, and −.45732225 with the joint prior. For the latter the no-contact shift is −.213286 versus linear −.241401. Adding c=−1 gives +.312506. The threshold depends on matter content.

## A source that can move

Place a heavy particle p on 0 or 2 and a hole h on 1 or 3. The signed unit path between them supplies q by Gauss's law. Add $M(r_p+r_h)$ and a positive graph Laplacian for either endpoint moving two sites, conductance $(r_l+r_u)/(4M(\sum_{i=l}^{u-1}a_i)^2)$. The electric path follows the endpoint. This projection omits pair creation and relativistic recoil. The rest energy is supplied. No contact is fitted. Signs are equally weighted **after** normalizing each orientation.

| M | Frozen estimate | Negative orientation | Positive orientation | Mean | Absolute miss |
|---|---:|---:|---:|---:|---:|
| 1 | −.40195 | −.19987 | −.16855 | −.18421 | .21775 |
| 2 | −.54148 | −.32450 | −.31242 | −.31846 | .22302 |
| 4 | −.72809 | −.49501 | −.50678 | −.50090 | .22719 |

The frozen tilt used $.47117+M/2$ per central W with endpoints bracketing that link. **All three missed the .2 tolerance.** The central pair configuration has probability .295 for M=2 positive orientation. Its mobile conditional costs run 3.6934, 3.8549, 3.9914, 4.1099, 4.2150. The endpoint slope is .652 per W against the proxy 1.471. The linear covariance for this orientation predicts −.36471. Half the ground energy increment is 1.74547 with geometry SD .08464. It includes binding, kinetic and lapse effects. It is not a pole mass. [Full rows](mobile.dat) give counts, M, sign, probability, log ratio, work mean, relative exponential variance, extrema, half gap, entropy change, odd flux, central pair probability, gap, ratio, four paired echoes and excess excitation change.

A fixed external q with c=0 has no mass input and predicts −.21329 at every M. Its mean absolute error over the three computed responses is .141, better than the frozen proxy's .223. It cannot resolve the mass dependence. The exact mobile calculation uses M as an independently set control and no per-run fit. A scalar equal to the measured global mean work gives zero response. One free energy per geometry can copy the geometry law at the cost of 124 independent relative values per setting. Comparing these parameter counts avoids awarding a fit for interpolating exact outputs. One count alone cannot separate M, contact and scale. Resolve them with gap and endpoint records, geometry-conditioned absolute work and independent scale tests. No joint identifiability theorem follows.

## Screening changes the direction

Raise only the string diagonal by $k W_1$. This is a positive semidefinite increment for each g. The two channels have mean work .25154 and .19023 and strictly positive free-energy costs everywhere. Yet the shifts are −.110833 and +.0588405. [Arb](bounds.py) builds the permutation prior afresh and traces matrix exponentials by occupation strings, at 144 bits for these tests. It encloses both shifts, all 25 conditional signs for each channel, monotonicity of both conditional ratios and the six mobile ratios, and all six mobile shifts. Scenarios 0,1 denote color, followed by ascending M and −,+. Internal shift radii are below $10^{-25}$ before display rounding.

At fixed exterior let P be the unbroken-state probability, u the central weight and b=0,1 the switch. Differentiating the trace gives $\partial_u(F_1-F_0)=k(2P_1-P_0)$ since the broken energy has no u dependence. This can be negative as the excited string depopulates. For example at unit weights and zero mixing, $P_b=1/(1+\exp[2(k(3+b)-2)])$. The adjoint gives $2P_1-P_0<0$ while the fundamental gives a positive value. Ensemble probabilities at .1 mixing change .84012→.74722 and .25766→.07963. [Coefficient scan](color.log) replaces only the visible fundamental, keeping spectators fixed. A numerical root occurs near .67962 and ranges .56894–.77272 under the [stress tests](stress.md). This is a model parameter scan. Adding a scalar central contact reverses the actual adjoint at +.11095. Full dynamical SU(2) remains open.

## What changes the count physically

For an input eigenstate i and final j let $T_{ji}=|\langle j|i\rangle|^2$ and work $w=F_j-E_i$ using energy levels here. Store $B-w$ in a battery with output labels i,j and a switch flag. A swap between the input and its normalized output superposition acts inside one total energy shell. [Explicit 42-state check](dynamics.py) at unit geometry verifies the involution. The battery has designed levels and degenerate memory. There is no reset mechanism. The sharp B=128 reservoir and an independent 50–50 mixture at 96 and 160 give identical work laws by construction. This comparison tests energy bookkeeping, without claiming robustness to an arbitrary reservoir.

The row sums of T give $E[e^{-\beta w}\mid g]=R(g)$, the [quantum work identity](https://arxiv.org/abs/0811.0973). [Work.lean](Work.lean) proves the finite weighted identity and collision algebra given their hypotheses. The switch leaves the geometry marginal locked. Postselection would succeed only about $4.77\times10^{-6}$ of the time for q=+1 with the global minimum-work envelope. Replacing exponential work by exponentiated conditional means incurs .00666 total variation there.

A separate equilibrium realization uses $U=E_{\rm visible}+E_{\rm hidden}-\log\pi/\beta$. Refresh the 576 internal labels thermally at fixed g. Pick a coordinate and lower-count parity uniformly, pair neighbors in that matching, and exchange equal-index states via a thermal bit with probability $1/(1+\exp(\beta\Delta U))$. Detailed balance follows pair by pair. Seven fixed-source or color tests reach TV ≤.00167 at 120 collisions. For q=+1 the shifts after 1,12,120 updates are −.01513, −.13415, −.29654 against equilibrium −.29753. Slowing by ten gives −.13197 at 120. See [paths](dynamics.log). This requires a refreshed bath and schedule. Mobile results use equilibrium reweighting only. No Lorentzian gravitational evolution follows.
