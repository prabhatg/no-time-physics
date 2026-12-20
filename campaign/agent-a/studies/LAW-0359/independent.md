# What survives without reciprocity?

[Calculation](independent.py) · [Results](independent.log) · [Frozen reference](protocol.md)

I used only the protocol for this study, the inherited 0358 generator specification and the reference charged masses, before seeing any other estimator or scores. This check uses adaptive vector quadrature with a split at 4 and a single bright eigenphase. It does not independently determine whether the sources describe real particles.

Let $a_i$ be the three lower edges and $g_i$ the imaginary strengths prescribed at 4. With $z_j$ the neutral oscillator squared masses and $v_j$ their first-source coefficients, define
$$
 q_i=g_i\sqrt{\frac{(s-a_i)(12-s)}{8(4-a_i)}},\qquad Q=\sum_i q_i,
$$
$$
 D=(4-s)\left[1+.01\sum_j\frac{z_jv_j^2}{(z_j-4)(z_j-s)}
             -\sum_i\frac{g_i}{\sqrt{8(4-a_i)}}\right].
$$
The real semicircle resolvent inside its support is linear in s. Subtracting at 4 thus gives the last term exactly. The middle term is the neutral divided difference, retaining its finite pole slope. Only the bright direction $u_i=\sqrt{q_i/Q}$ changes eigenphase, by a factor $(D+iQ)/(D-iQ)$. Integrate the squared moduli of $I+2iQ uu^T/(D-iQ)$ over the specified common flat bin. All six width and coupling cases agree with the three-return estimator within $10^{-10}$. Refining the adaptive error target from $10^{-8}$ to $10^{-11}$ changes averaged probabilities by less than $10^{-10}$.

At the reference, the three nonreturn rates are (.7895405430, .6296606361, .5506974600). The withheld mixed fraction is .4499942233. For reciprocity subtract the three leaks from the true nonreturns before applying the formula. Multiply numerator and denominator by the shared gain. The resulting ratio is affine in each nuisance separately at fixed others, divided by another such expression with positive denominator. The extrema over the box occur at corners by successive one-variable monotonicity. Ignoring further feasibility conditions gives [.4451718867,.4545802317]. The 100-tag upper-tail test rejects at 58 with worst size .04207 and power .99958 against .76404 after the prescribed efficiency and wrong-tag shifts. Twenty tags fail the power criterion.

## Row capacity retains an exclusion

For one normalized mode per channel and energy, write $P_{ij}$ for the averaged probability to exit i from j. Full unitarity makes each row sum to one, even if additional ports are present. The same weighting for the three inputs is essential. Write $p,q,r$ for the true P, L, M nonreturns and $h$ for unobserved loss from P. Since $P_{MP}\le r$ and $P_{LP}\le q$,
$$
 1-\frac{q}{p-h}\ \le\ B=\frac{P_{MP}}{p-h}\ \le\ \frac{r}{p-h}
$$
when $p>h$. Clip to the unit interval. With nominal rates, zero leakage and exact gains the range is [.2024973996,.6974910470]. Allowing the stated additive tolerance and subtracting $.003\times1.02$ in the gain-scaled denominator widens it to [.1948039479,.7045394114]. **The reference still excludes .76404 without reciprocity.** A mixed incoming state with unresolved degeneracies or an unknown efficiency in the return readings can invalidate this capacity argument.

Two attacks preserve all three nominal averaged returns. First set $s_i=\sqrt{P_{ii}}$, $c=(\sum s_i-1)/2$ and $n_i=\sqrt{(s_i-c)/(1-c)}$. The real rotation by angle $\arccos c$ about n and its transpose have the same diagonal amplitudes. Their mixed fractions are .211022 and .688966. They are constant ideal unitary devices over the bin.

For sharp endpoints, partition the flat bin into fractions .2104594570, .1598799068, .2388430830 and .3908175532. Apply the identity, the PM swap, the PL swap and a three-cycle respectively. Reverse only the cycle to reach the opposite endpoint. The script uses unrounded weights. This is an exact construction for measurable energy-dependent unitaries. Sharp frequency switches do not demonstrate a causal finite-range realization. Neither attack assumes the specific rank-one generator, and neither is required to match added energy-resolved measurements.
