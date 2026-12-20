# Which measurement does stability constrain?

[Independent design](crossplan.md) · [Two constructions and matrix checks](cross.py) · [Results](cross.log)

I received the thermal hypothesis, gate, named constants, earlier canonical occupancy law and proposed separate-injection implication. The first calculation preceded my reading the detailed primary protocol and scores. I then read the protocol and added a fixed-spectrum challenge. I used no primary computation. The two experimental questions differ. Measure one projector on each fresh preparation and add energy changes, or read every projector at once on the **same** preparation. For commuting projectors the latter is also the result of successive unread measurements without intervening evolution. Thermalizing after each measurement changes the experiment.

## A bound that survives correlations

Set β=g=1. At each frozen classical K let $\rho$ be the conditional Gibbs state. Every binary projector $P_i$ has mean $p_i=\min(1,4/(K_i+1))$. Allow internal interactions. Assume the simultaneous records are pairwise independent conditional on K, the zero-load pilot law is canonical, and there is no extra strain contact. Average over K after taking the conditional quantum variance. For any real **unit norm** mode r, $A_r=\sum_i r_i P_i$ has this averaged variance $V=E[p_i(1-p_i)]=.2207381010$. This normalization already gives stiffness per cell for a unit RMS imposed strain pattern. Define

$$
D_r=E\,\mathrm{Tr}\rho [A_r,[H,A_r]].
$$

This is a positive semidefinite quadratic form by the Gibbs spectral representation. On a coordinate vector it equals the mean energy injected by the local Lüders channel, since the latter maps $\rho$ to $\rho-[P_i,[P_i,\rho]]$. On a general mode it is a sum rule, **not** necessarily that mode's measurement energy.

The [Falk–Bruch bound, Eq. 5](https://arxiv.org/pdf/2106.00500) on the centered conditional operator and convexity with variance weights give an averaged internal susceptibility $\chi_r\ge V\Phi(D_r/(4V))$, with $\Phi(y\tanh y)=\tanh y/y$. Terms with zero variance vanish. The classical atomic-count contribution is separately the variance of the conditional mean of $A_r$. It equals $c=.0295921620$ on each zero-average unit vector and $c_0=.0042629580$ on the normalized constant. Positivity thus requires $D_r>4Vy\tanh y$ with $\tanh y/y=(.04-c)/V$ for a zero-average mode. The right hand side is 18.72639034. Replace c by $c_0$ for the uniform mode.

Summing over an orthonormal basis converts these bounds to the **sum of separate fresh** measurement energies by invariance of trace. Testing all 63 zero-average directions requires more than 18.43379048 per site, even with unknown interactions. Including the uniform direction gives more than 18.51900400. A single mode supplies only its contribution to this trace argument. If the records themselves are correlated one must first replace V by the actual projected variance in each tested direction.

## Counterexample with exactly identical binary statistics

Pair sites on the ring. At fixed neighboring counts k,l use a register of dimension $D=4(k+1)(l+1)$, with local factors of sizes $2(k+1),2(l+1)$. Give the uniform product vector ground projector G energy zero and the rest gap $\Delta=42.5+\log(D-1)$. The partition function $Z=1+\exp(-42.5)$ is independent of both counts at this calibration. This first family allows a count-dependent spectrum and sector dimension. Use **two identical, independent copies** on each pair. A site observes the diagonal projector onto its first eight states or the whole factor if smaller. In model A the sites each use a different copy. In B both use the first copy, leaving the second present and unobserved. The load couples to precisely the two observed projectors.

One copy has $\rho=\alpha G+bI$, $b=e^{-\Delta}/Z$, $\alpha=1/Z-b$. Its diagonal is uniform, so every joint record in both models has the same product law conditional on K. Put $v_i=p_i(1-p_i)$. For centered site operators the ground-to-excited matrix elements on different sites are orthogonal, because the ground vector factors. The equal-time cross covariance vanishes, so the remaining zero-frequency cross weight also vanishes. The entire two-point spectrum for linear response at frozen counts agrees between A and B. The internal susceptibility on site i is $[2\alpha/\Delta+(D-2)b]v_i$. The contribution of the pilot population to equilibrium stiffness also agrees. This does not specify a common mobile nonequilibrium process.

A single dephasing reduces the ground overlap by $2\alpha v_i$. Joint dephasing of one copy retains a fraction $(1-2v_i)(1-2v_j)$ of the pure component's overlap. The pair's separate injection is therefore $2\Delta\alpha(v_i+v_j)$, equal to the joint injection in A. The joint injection in B is smaller by $4\Delta\alpha v_i v_j$. The models have equal state space, gap, temperature and load calibration. Reading out the heat of a whole pair distinguishes them.

The [log](cross.log) gives a separate small-matrix audit and 192-bit Arb sums over every possible count pair for L=64 and N=512. Their probability is $\binom{512}k\binom{512-k}l 62^{512-k-l}/64^{512}$. The mobile modulus stays positive at .001249891. Separate fresh measurements give 21.28390 per cell. Joint measurements on one specimen give **16.58222** in B, below the 63-mode floor by more than the required 1%. This passes the counterexample test. The numerical certificate assumes the given rational probabilities and Hamiltonians. A mobile implementation must additionally explain how to change internal dimensions without hidden work.

## Exploratory strengthening with fixed microscopic spectrum

Keep two copies per pair. Each copy has one Ising label $\tau_i=\pm1$ and one qubit per site. With two copies this is 16 states per site. Its fixed Hamiltonian is

$$
 -\tfrac12\log(3)\,\tau_i\tau_j+48(I-|00\rangle\langle00|).
$$

The labels have zero mean and correlation 1/2. Put $q=e^{-48}$, $\alpha=(1-q)/(1+3q)$, $w=\sqrt{2(1-\alpha)}$. Each nonsaturated site observes the local rank-one qubit projector with squared ground overlap

$$
 s_i=\tfrac12+\frac{p_i-1/2}{\alpha}(1+\epsilon_i w\tau_i),
$$

where the left and right factors have opposite signs $\epsilon_i$. Choose the remaining real amplitude positive, and the identity for saturated gates. All overlaps are in range as checked for every occupancy. This tiny orientation adjustment is tuned to one operating temperature and requires hidden control. It is an explicit rival, with no claim of genericity.

For each label pair the qubit state is a mixture of $|00\rangle$ with weight α and the maximally mixed state. The single means are exactly $p_i$. For two nonsaturated gates, the joint covariance is proportional to $1-w^2/2-\alpha=0$ because of the opposite signs and correlation 1/2. The ground-to-excited vectors of centered local transitions are again orthogonal. All other spectral cross terms are at zero frequency since the projectors preserve the labels. Their total must vanish. Models A and B therefore still agree on all binary records of one simultaneous measurement and on linear spectra.

Write $u_i=s_i(1-s_i)$ or zero for a saturated site, and $U=E u_i$ including labels and counts. The nonzero-frequency share of the variance is $(1+q)U/(1+3q)$, and its contribution to susceptibility is $2\alpha U/48$. The remaining variance contributes directly. The mobile modulus is .001210417. Separate energy per site equals $96\alpha U=21.19086$. The joint value in B is $96\alpha(U-E[u_i u_j])=16.51360$. This version avoids the variable Hilbert space. Higher-order spectroscopy or joint calorimetry can distinguish the hidden control. Neither example makes a claim of matching the **specific qubit** in the primary design. They match one another and the specified gate probabilities.

## What pair interactions still guarantee

An exploratory identity bounds joint injection J on the original equilibrium specimen. Let S be the sum of fresh single injections and F the energy change under the simultaneous deterministic unitary $\prod_i (I-2P_i)$. For any Hamiltonian whose individual terms touch at most two measured sites,

$$
 J=S/2+F/4\ \ge\ S/2 .
$$

Indeed write each unread dephasing as $I+\mathcal L_i$ on operators. Parity conjugation is $I+2\mathcal L_i$. On each Hamiltonian term the product expansion stops at degree two. Hence $J=S+Q$ and $F=2S+4Q$ for the summed quadratic correction Q. Gibbs passivity gives $F\ge0$. Thus the all-mode data still impose a joint floor exceeding 9.2595 per site **under this locality assumption**. Equality in the factor 1/2 occurs for $H=-X_1 X_2$ with computational projectors. For $H=-X_1 X_2 X_3$ each single destroys the entire interaction expectation and joint reading costs S/3. The [code](cross.py) checks both witnesses. A nearest-neighbor circuit implementing an effective many-body energy need not meet the two-site assumption.

The costs here are energy changes of the measured degrees of freedom. Feedback, memory operations and resetting are separate physical costs, as emphasized by [measurement thermodynamics](https://doi.org/10.1088/0031-8949/2012/T151/014028). All probes use thermal preparation, an energy reference, prescribed neighboring sites, and a simultaneous or no-evolution readout. Neither duration nor physical length follows from their records. A fundamental metric remains possible.
