# Is the record there when asked?

[Design](plan.md) · [Optimization extension](plateau.md) · [Steady clock extension](tick.md) · [Checks](audit.py) · [Log](audit.log) · [Lean](Clock.lean)

I received a finite path history clock, reversible gate proposal and demand for untimed readout. I test whether a random incoming request finds the result ready. I also give the distinct cost of a precise running clock. The hypothetical observer sees site and processed registers at a request. There is one launch at site 0, no overlap and no timestamp. Request hazard λ is constant and independent. It is an additional service process, which could be triggered by a prepared unstable system. Its own clock, readout and reset are resources. Only site n counts as ready. These are synthetic probabilities per preparation.

## Finite coherent path

The nearest-neighbor hopping on link i carries the bare-energy-preserving gate U_i and the reverse carries its inverse. The block diagonal change of basis using the successive prefix products removes every gate. Open-path hopping phases can also be removed. Thus the clock Hamiltonian can be taken real symmetric, including arbitrary real site energies. The probability of finding n at an exponential request is

    p = Σ_ab c_a c_b λ²/[λ²+(E_a−E_b)²],    c_a=⟨n|P_a|0⟩,

where P_a are its spectral projections. The real coefficients sum to zero. By Cauchy their absolute sum is at most one. Dropping opposite-sign terms and bounding the kernel by one leaves the sum of squares of positive and negative masses, **at most 1/2**. Lean checks this last inequality. This proof also works for mixtures of exponential waiting laws. For two sites with hopping J and zero detuning the result is 2J²/(λ²+4J²). Sampling at π/(2J) instead gives certainty, and at π/J it vanishes. Thus a supplied phase violates the request premise. A broad final region changes the measurement rank and is also outside this bound.

A finite closed Hamiltonian with an initially blank flag has arbitrarily late returns near that flag, by simultaneous approximation of finitely many eigenphases. An exact permanently set projector would contradict these returns. A single request yields a good checkpoint with probability p and an unfinished or returned state with probability 1−p. There is no monitored first-arrival history here. Reversing the launch recovers the inverse gate sequence. Two overlapping cursors writing one memory need new dynamics. An exclusion gate, a separate tape or an incident stream with guaranteed spacing would be extra hardware.

## Constructive thermal alternative

Let a_i be the forward rate on edge i, 0<a_i≤k. Its reverse rate is a_i q_i with q_i=exp(−x_i), x_i≥0. Site i is lower by x_i k_B T. Use jump operators √a_i |i⟩⟨i−1|⊗U_i and √(a_i q_i) |i−1⟩⟨i|⊗U_i†. This is a completely positive Markov model with local detailed balance for the stated energy gaps. Every return undoes its operation. There is no partial write error conditional on the site, assuming ideal jumps and no additional drift of the logical states in their interaction picture. The bath, rate cap and gate implementation are postulates.

Write g_i for request probabilities, T_i=Σ_{j≥i}g_j, p=g_n and z=λ/k. Integrating probability conservation up to the request gives

    a_i(g_{i−1}−q_i g_i) = λ T_i.

Thus g_{i−1}≥q_i g_i and T_{i−1}≥(1+z)T_i. For W=Σx_i,

    p ≤ min{1/(1+n exp(−W)), (1+z)^(−n)}.

An arrived traversal deposits W k_B T net in the bath. Returning to launch via reversed jumps recovers that heat. A commanded reset, rearming, bath maintenance and memory service are additional processes. W is an energy span, **not** an entropy bound for arbitrary cyclic devices. Even with the same request rate and kinetic cap a timing ambiguity remains. For n=2, λ=1, k=12 and W=ln 32 use

| q₁, q₂ | a₁, a₂ | full site record at calibration | terminal at λ=5 |
|---|---|---|---|
| 1/4, 1/8 | 12, 8/3 | (1,2,4)/7 | 4/19 |
| 1/8, 1/4 | 8, 4 | (1,2,4)/7 | 4/17 |

With identical gates, even the register conditioned on each site agrees. Observing heat by link would give extra information.

## Optimal placement

Maximal rates minimize 1/p since backward substitution expresses it as a polynomial with positive coefficients in λ/a_i and q_i. At those rates,

    D=1/p=(0,1) A₁ … A_n (1,1)ᵀ,   A_i=[[q_i,z],[q_i,1+z]].

D is convex in x as a positive sum of exponentials of affine forms. The [search](search.py) suggested the optimizer. Its first 32-link budget ceiling 20 was insufficient. I enlarged it to 40 and polished the active-face equations. The calculation of the certified bounds uses only [fixed integer witnesses](witness.json) in units of 10⁻¹⁰. For each center x choose m≤min_i ∂D/∂x_i, m<0. At any nonnegative y of total budget ≤Σx_i−10⁻⁶, convexity gives D(y)≥D(x)−∇D·x+m(Σx_i−10⁻⁶)>100/99. Adding 10⁻⁶ on the last link alone suffices. Arb checks both strict inequalities. These brackets do not rely on the optimizer converging.

At z=.0001, 99% requested completion gives the following budgets. Uniform and last-only controls use the central value. Missing means no visit before demand. Revoked means visited but absent at demand. Revisits count as ready if present. Both means ready at demand and at a second independent exponential delay, allowing intervening excursions. For the classified Markov histories we use the request resolvent λ(λI−L)⁻¹ for a column generator L. Replacing the last column by zero gives the probability of ever reaching n before demand. Missing and revoked use the upper witness. They are evaluations of hidden paths, not extra flags available for calibration.

| n | Minimum W ±10⁻⁶ | p uniform | p last only | Missing | Revoked | Both |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4.60506918 | .99 | .99 | .000100 | .009900 | .98028 |
| 8 | 7.11661217 | .58871 | .99 | .003589 | .006411 | .98363 |
| 32 | 20.01767547 | .46207 | .94943 | .009384 | .000616 | .98938 |
| 128 | impossible | | | | | |

The speed ceiling at n=128 is .987283 or less. At n=32 the witness has two zero drops, then .382893, then 28 drops of .397846 and a last drop of 8.495087. Increasing λ tenfold reduces success to .91001. No undecoded or wrong logical outputs occur at a completed checkpoint in the ideal model. For conditional logical error e, unconditional correct and wrong fractions are p(1−e) and pe.

### Why the middle drops form a plateau

For the left row (a,b)=(0,1)A₁…A_i write L_i=a+b and l_i=b/L_i. For the right probabilities write r_i=g_i/T_{i+1} for i<n. Then l₀=1,

    l_i=(z+l_{i−1})/(q_i+z+l_{i−1}),
    r_{i−1}=z+q_i r_i/(1+r_i),   r_{n−1}=z+q_n.

The marginal benefit B_i=−∂D/∂x_i is L_{i−1} q_i g_i/p. Hence B_{i+1}−B_i=L_i T_{i+1}(l_i r_i−z)/p. On a run of positive drops adjacent benefits must agree at fixed total. For three consecutive active edges centered at i this implies

    q_i=(z+l_{i−1})(1−l_i)/l_i=(z+l_i)(1−l_{i−1})/l_{i−1}.

The function (1−v)/(v(z+v)) strictly decreases on (0,1], so l_i=l_{i−1}. Thus the interior drops are constant. This characterizes any active run. The certificates above need no conjecture about its length.

## A repeatable tick has a different cost

Following [Barato and Seifert](https://arxiv.org/abs/1502.05944) on thermodynamic uncertainty and contrasting the autonomous ladder clock of [Erker et al.](https://arxiv.org/abs/1609.06704), take a homogeneous continuous-time ring with driven forward and backward rates r>l>0 and a signed crossing counter. It requires a maintained thermodynamic affinity. Define a tick as first passage of the unwrapped current to n net forward steps since the last tick. The winding counter and the tick tape have to be supplied. Local detailed balance assigns dimensionless entropy A=n log(r/l) to the medium per tick. This is exact since every backward step cancels one forward contribution.

One-step passage has Laplace transform f satisfying (s+r+l)f=r+l f² by first-step conditioning. Successive new levels have independent passage times. Thus mean interval n/(r−l), variance n(r+l)/(r−l)³ and relative RMS error δ obey

    1/δ²=n tanh(A/(2n)) ≤ A/2.

This derives the uncertainty inequality for this specific clock. For δ≤1% and n=20000, **A≥20000 ln 3=21972.24577**. No finite A works at n≤10000. The infimum 20000 over increasing n costs diverging step count. At fixed rate sum the mean interval grows with that count. Erasing a separate independent fair bit quasistatically in a degenerate memory adds ln 2 in entropy units if no side information or recovery is available. Neither the endpoint W nor an arbitrary quantum detector must obey this ring estimate.

For the full forward/backward sequence let p=r/(r+l). A completed path has score (N_forward−p N_total)/n for A. The mean number of jumps is n/(2p−1), so by stopped Bernoulli score variance or expected negative Hessian,

    I_A = p(1−p)/[n(2p−1)].

At the n=20000 threshold this is 1.875×10⁻⁵ per tick. The estimator needs the steps. An observer given only an unlabelled success token per completed tick, with no time reference, sees a constant law and zero information. Independent timing data could change that. The absolute rate sum cancels from this step experiment. Unknown step-dependent losses or hidden backsteps require a new likelihood.

**Emergence and scope.** In this calculation direction and progress are ordered records, while waiting times and dissipation rely on supplied Hamiltonian, hazard and thermal scales. Links have no derived physical length. Both metric realizations and unrelated arm calibrations with the same observations survive. [Replay](replay.sh) checks frozen inputs, Arb inequalities, numerical resolvents, six Lean implications and four Z3 exclusions with two controls. Lean certifies reduced algebra, not physical implementations. The 1% target is a design criterion. No empirical clock data enter.
