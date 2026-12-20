# How to test whether counted events carry stress

[Protocol](protocol.md) · [Exhaustive drive](drive.log) · [Wave numbers](modes.log) · [Interval test](bracket.log) · [Interferometer](port.log) · [Independent finite-size proof](check.md)

## A loading rule with a causal response

Use a ring of L reference cells containing N distinguishable conserved calibration particles called pilots. A probe succeeds with probability $p(k)=\min(1,m/(k+1))$ at local occupancy k. Postulate a reversible work cost per cell with positive compression e,

$$
H_i=B e_i^2/2+e_i f(K_i),\qquad f=g(p-A)+a(K-\lambda),\qquad \lambda=N/L.
$$

A is the unstrained mean. The reference hypothesis fixes a=0. The challenge changes a. The counts have canonical weight proportional to $\exp(-\beta\sum H_i)/\prod K_i!$ at fixed total. The compressive stress per reference volume is $B e_i+f_i$. B, g, bath, support and unit cell are physical inputs. Permitting the number of slots to vary with physical volume changes the answer, as the [volume attack](stress.md) quantifies. The interaction is a hypothesis about work and can be false even for a perfect detector. A passive readout with g=a=0 produces exactly the same unstrained counts and a flat B.

To make the time response unambiguous we specify a local update. Split every pilot independently to an adjacent bond with equal probabilities. Let $Y_i$ be the total on bond (i,i+1) and $x_i$ the number from site i. Then $K_i=x_i+Y_{i-1}-x_{i-1}$. At fixed Y, the equilibrium joint weight of orientations is

$$
w(x|Y)\ \propto\ e^{-\beta\sum H_i}\prod_i {Y_i\choose x_i}.
$$

Indeed the site factorials cancel the numerators of the independent split binomials. Resample the x on even bonds, then odd, then even, each from its exact conditional distribution. Update all disjoint pairs simultaneously. Return x pilots to the left endpoint of each bond and the remainder to the right. For labels choose subsets uniformly. The two site energies and a binomial supply each conditional. Each matching is self-adjoint in the joint weight. The palindrome is therefore self-adjoint. Equilibrium splitting and forgetting the bonds are adjoints, proving detailed balance for the projected step. At e=0 all final orientations are fresh fair choices, giving a lazy walk with probabilities (1/4,1/2,1/4). The conserved mass stays on material cells, pilot charge travels at most one edge per layer. **Information** can propagate through successive matching updates within the layer. The walk speed alone cannot set a light cone. The assumed parallel primitive has bounded spatial depth, with potentially large local computation. It requires bath randomness, orientable matchings and a schedule.

During a sudden imposed change the work on a frozen site is $\Delta H_i$. During fixed strain the bath pays the energy change in each rerouting. For matching heat baths the ratio of forward and reverse labelled path weights is the Boltzmann factor for the energy change. Counting indistinguishable states adds the factorial entropy. An equilibrium volume weight by itself says nothing about the cost of building the apparatus. No inertial energy or cosmological stress of that bath has been derived.

## Predicting one instrument with another

Impose $e_i=h r_i$ with $\sum r_i^2=L$. Let $F_r=\sum_i r_i f_i$. Start from zero-load equilibrium π. Differentiating $\pi_h P_h=\pi_h$ gives $\pi P'_0=\pi'_0(I-P_0)$. The derivative of $\pi P_h^t$ is then $\pi'_0(I-P_0^t)$ by telescoping. Inserting $\pi'_0=-\beta\pi(F_r-\langle F_r\rangle)$ gives

$$
M_q(t)=\partial_h\langle \sum r_i \sigma_i/L\rangle_0
=B-\beta [C_q(0)-C_q(t)],\qquad C_q(t)=\operatorname{Cov}(F_r(0),F_r(t))/L .
$$

Here $r$ is a real Fourier mode. Replace the second force in the covariance with a different readout for its signed response, omitting B. This is equilibrium fluctuation response. Detailed balance is sufficient and stationarity with differentiability already gives this step identity. No delayed quantity was substituted into an action. For scorekeeping a step and its inferred covariance on the same trajectories supply one constraint.

[Direct construction](drive.py) sums 330 orientation states and all 35 site compositions for N=L=4, m=1, checking the independent walk by enumerating each labelled step. The maximum row, equilibrium and balance discrepancy is $3.33\,10^{-16}$. Across three modes and four lags the largest small-amplitude discrepancy in either stiffness or density is $4.08\,10^{-9}$, below the declared $10^{-6}$. Both drive signs and sizes are retained. These checks concern model consistency, with no laboratory data.

## The missing density mode

Set g=β=1 in the benchmark. With $u=1/L$ write the free walk kernel as $P_t(x)$, $q=2\pi n/L$, and put

$$
d_j=E[\Delta^j p(\mathrm{Bin}(N-j,u))],\quad b_{j,L}={N\choose j}u^j d_j^2.
$$

Expand in centered single-particle indicators as in the [independent derivation](check.md). Orthogonal subsets of size j give the force covariance exactly,

$$
 C_q(t)=\sum_{j=1}^N {N\choose j}u^j
 (d_j+a\,{\bf1}_{j=1})^2 \sum_x\cos(qx)(P_t(x)-u)^j .
$$

Each Fourier coefficient is a sum of products of nonnegative eigenvalues $\cos^{2t}(\pi n/L)$ with the zero mode removed before convolution. Consequently every lag covariance is nonnegative and nonincreasing. At q=0 the entire j=1 contribution vanishes. At any nonzero q the j=1 multiplier is $\cos^{2t}(q/2)$. This explains the singular static limit. At fixed lag, the **drop** from this mode vanishes with q. If the lag goes to infinity first it is $\lambda(d_1+a)^2$. A closed uniform loading cannot determine it.

At λ=8, m=4 and L=64 the [2048-bit computation](bracket.py) includes all N=512 orders, every occupancy and an integer recurrence for displacements. Its absolute enclosures for the two static costs are centered at .00426295796140 and .02959216199679. The following predeclared predictions hold at a=0.

|Elapsed layers|Uniform M|Longest wave M|Longest wave M at B=.04|Pilot slope per strain|
|---:|---:|---:|---:|---:|
|0|.016|.016|.040|0|
|16|.0120375|.0110744|.0350744|.017050|
|256|.0117703|.000108316|.0241083|.207518|
|259|.0117698|.000009449|.0240094|.209269|
|260|.0117696|−.000023347|.0239767|.209851|
|∞|.0117370|−.0135922|.0104078|.450643|

Thus step 260 is the **first** negative incremental stress for a held compression. This is neither the onset time of a freely moving instability nor a signal speed. The negative equilibrated curvature excludes a stable unconstrained minimum in that direction without more physics. [An explicit dynamic completion](stress.md) gives a growing wave and an independent high-speed constraint. Relaxing another passive variable at a positive minimum subtracts a nonnegative Schur complement. An added instantaneous stiffness, constraint or change of ensemble is required to restore the sign. The B=.04 control passes at λ=8. A Poisson scan finds it fails for approximately 4.18 to 6.41 pilots per cell. The B=.016 mobile failure spans approximately 2.43 to 10.48 in that scan. These are numerical roots, with no global uniqueness assertion.

## A sign test immune to mechanical calibration

For any finite N,L, change a from zero to $-2d_1$. All linear mechanical responses at all lags and wave numbers coincide, including phase and dissipation, because the single-particle coefficient changes sign and no other order changes. This extends the [continuum challenge](stress.md). Yet the nonuniform pilot slope is exactly

$$
 \partial_h E[K_r/L]=-\lambda(d_1+a)\,[1-\cos^{2t}(q/2)].
$$

Measure the sign in material coordinates with an independent counter. [Conditional binomials](port.py) give an independent static evaluation. Given k at one cell, another has law Bin(N−k,1/(L−1)). For zero-sum load the derivative of any site readout O per unit local strain is $-E[O(K_i)(f_i-E[f_j|K_i])]$. At a=.112660702 the count slope flips from +.450643 to −.450643 and the gate slope changes from −.0295922 to +.0211776. The imaginary quadrature of a probe with phase $\pi K/8$ changes from −.0997116 to +.0922322. These slopes need calibrated strain, readout orientation and phase. With only a mechanical probe this is an exact degeneracy. A sample-size claim needs independent detector noise, loss and temporal correlation data.

For a quantum control, a two-port rotation with first column $(\sqrt p,\sqrt{1-p})$ conserves inclusive probability and can route the same charge to either output. With a reference arm entering only the transmitted output, the unnormalized interference overlap is $E\sqrt p=.691828$. A path-specific orthogonal mark eliminates the cross term even at the same port counts. A common record of K on both arms alone need not identify the path. For a prepared color singlet loop contrast $\operatorname{Re\,tr}W/3$ with supplied $W=\operatorname{diag}(i,-i,1)$, the arm factor changes 1/3 to .230609. This toy transport respects conjugation invariance. Neither a dynamical color ensemble nor a confinement scale follows. Multiplying both arms by an identical phase would leave their relative interference unchanged. The mass controls in [the log](port.log) use externally calibrated relativistic dispersion. Equal k=1 gives delays per unit path $\sqrt2,\sqrt5$ for masses 1,2. A shared event count does not equate group delay and phase, or determine a common conversion to seconds.

## Exploratory long-wavelength test

Take N=8L, q=2π/L and let L grow. Write $V=\operatorname{Var}_{\rm Pois(8)}p=.02962804$, $b_1=.02533318$, $b_2=.00352127$ for the limiting coefficients and $B_c=V-b_1=.004294855$. For $B_c<B<V$, the first negative step obeys

$$q^2 t_* \longrightarrow 4\log[b_1/(V-B)].$$

At the threshold itself the model gives a different balance,

$$q^{4/3}t_* \longrightarrow
 \left(\frac{4b_2}{\sqrt{2\pi}b_1}\right)^{2/3}=.366426\ldots .$$

To see this, the static nonzero-mode variance is the one-site variance minus covariance of two distinct sites. Their joint multinomial converges to two independent Poisson counts with error $O(1/L)$ by coupling each particle's two-site hit to a Poisson of mean 2/L and splitting by color. This also controls the first two finite differences. For lag of order $L^2$ the quadratic and higher modes are $O(1/L)$ by [Parseval](check.md). For lag of order $L^{4/3}$ the j=1 drop is $b_1tq^2/4+o(L^{-2/3})$. The j=2 covariance is $b_2/\sqrt{2\pi t}+o(L^{-2/3})$. Indeed wrapping errors are exponentially small in $L^2/t$ by the binomial tail. Centering costs $O(1/L)$, while changing 1 to the cosine costs $O(q^2\sqrt t)$ using the maximum probability times the second moment. The remaining orders together are $O(1/t)$ by the maximum times the squared norm and the summable coefficient bound in the independent proof. Balance the two leading terms at $B_c$. Evaluating at fixed scaled lags on either side of the root and using monotonicity proves both crossing limits, including integer rounding.

At L=32768 the scaled crossings are 2.479982 and .365038 versus 2.479944 and .366426. [Numerical sweep](modes.py) uses floating transforms, orders through 84 and gate expectations through 192, rechecking each final bracket at all retained orders. This exponent describes a zero of a **clamped step response** with tuned stiffness. The underlying motion remains diffusive. A different walk, nonzero offset in B, a vanishing quadratic overlap or a higher dimension can change it. No new universality class is inferred.
