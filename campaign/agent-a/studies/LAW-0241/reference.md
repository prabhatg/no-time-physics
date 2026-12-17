# What survives when the same reference is used again?

[Design](plan.md) · [Collective extension](block.md) · [Calculations](sign.py) · [Numerical table](sign.log) · [Reduced proofs](Cycle.lean) · [Echo comparison](echo/README.md)

**A stream can keep its single-record accuracy, attain the best whole-word measurement and almost completely lose the initial reference state.** The hypotheses matter. Here someone else supplies the coherent signals. In the echo the same finite device prepares the relative excitation on which the signal acts. Those are different experiments.

## Model and permitted information

Let the independent, equiprobable hidden signs x_j=±1 be carried by c|0⟩+i x_j s|1⟩, c=cos(δ/2), s=sin(δ/2), 0<δ≤π/2. Use δ=π/3 for numerical tests. Each excitation carries gap ω. The source defines a common phase convention. It supplies no additional accessible pilot. All ancillary inputs except one reference are invariant under phase rotations of total excitation Q. All controls conserve Q. Output words are read in a degenerate register without subsequently consuming the returned reference. Supply the reference |r⟩ with amplitudes on L consecutive levels. A calibrated diagonal, charge-preserving gate permits nonnegative r_j. Add N initially empty upper levels for N uses.

For a fresh blank and level n use the isometry

    |0,n⟩ → |0,n⟩ |+⟩,      |1,n⟩ → −i |0,n+1⟩ |−⟩.

The two output bit states are (|0⟩±|1⟩)/√2. Inputs of the same total charge map to orthogonal vectors. Complete the action independently on every charge space. At the upper edge keep the signal excited and use an overflow flag. Guard levels keep that case outside the occupied input subspace. A Z read gives y=±1 and an unnormalized reference update (c I + x y s S)/√2 with S the upward shift. Copying a classical outcome to a separate blank can preserve the record when the cursor has left. The blank supply is charged in the [cycle](apparatus.md).

## Exact block optimum, including arbitrary collective detectors

For a uniformly random N-bit input, the probability of decoding **every** sign correctly, optimized over all invariant joint measurements, is

    P_all = 2^(−N) Σ_k [Σ_{j=0}^N binom(N,j) c^(N−j) s^j |r_{k−j}|]².

The stream above attains it. This does not require N independent references. It does require the excitation capacity or an equivalent output carrier.

**Analytical proof.** Invariance permits dropping coherences between different total charges k when scoring the output. In a sector, use basis u given by the occupied signal subset and level k−|u|. Even a general invariant auxiliary mixed state induces an invariant POVM on these systems by partial expectation. The amplitudes have modulus a_u=c^(N−|u|)s^|u| |r_{k−|u|}|. Their remaining signs are products of x_j and known phases. For each guessed string x write M_x for its POVM effect. After phase correction, a real part of an off-diagonal element is at most half the sum of its two diagonals by positivity. Sum over all x and use completeness on each diagonal to bound the pair contribution by 1. The sector contributes at most 2^(−N)(Σ_u a_u)². Sum over k. For the stream, all correct updates have the same operator (cI+sS)/√2. Its Nth power has exactly the stated squared norm. This verifies attainability, with no assumptions about independent decoded errors. [Lean](Cycle.log) checks the positive-minor inequality, sum over outcomes and finite amplitude bound. The invariant quantum reduction is analytical.

For optimization over the initial state let p_*=(1+2cs)/2, q=s/(c+s), b=2q(1−q). Put W_j=binom(N,j)q^j(1−q)^(N−j). The ratio P_all/p_*^N is the quadratic form of the L×L symmetric Toeplitz matrix T_ij=Σ_j′ W_j′ W_(j′+i−j) on the nonnegative amplitude vector. Its maximum is the largest eigenvalue since taking absolute components cannot lower the form. At N=1 the maximizing amplitudes are √[2/(L+1)] sin[(j+1)π/(L+1)], with adjacent overlap V=cos[π/(L+1)]. Substitution gives the eigenvector, positivity and irreducibility select the maximum. For N>1 the optimal vector generally changes.

Let R(φ)=Σ_j r_j exp(ijφ) for the nonnegative vector. Parseval gives the same ratio as the phase average of |R|²[1−b(1−cosφ)]^N. The upper bound |R|²≤L and 1−cosφ≥2φ²/π² on [−π,π] give

    1−Nb(1−V) ≤ P_all/p_*^N ≤ min(1, L√π / (2√(2bN))).

The lower bound uses Bernoulli's inequality and the sine state. Thus, at fixed δ, **L of order √N is necessary and sufficient to keep any fixed fraction strictly between zero and one of the ideal whole-word probability**, with constants depending on the fraction. This is a scaling statement about initially occupied phase levels. It excludes empty energy headroom, memory, signal supply and launch resources. The ideal whole-word probability can itself be exponentially small.

## Independent marginals would give the wrong likelihood

The updates commute until overflow. For any word with j successes its probability is the phase average of p(φ)^j[1−p(φ)]^(N−j) under |R(φ)|²dφ/(2π), p(φ)=(1+2cs cosφ)/2. A classical random shared phase therefore reproduces this entire record law. For fresh labels the mean accuracy stays p=(1+2cs V)/2. For the number correct J,

    Var J=Np(1−p)+N(N−1)(cs)²[(1+C₂)/2−V²],  C_j=Σ_i r_i r_(i+j).

Only a zero phase-induced variance gives the independent answer. In fact the averaged token state becomes a mixture of shifts by B distributed as Binomial(N,s²), with fidelity E[C_B²] to its original state. Mean stored energy rises by N s²ω. Even withdrawing an exactly known mean shift leaves its variance. In a finite device the expected energy must go somewhere. There is no recharging for free.

| Sine levels L, 256 uses | Correct per sign | All correct / ideal | Best ratio at that L | Variance / independent | Final fidelity | After removing 64 quanta |
|---|---:|---:|---:|---:|---:|---:|
| 4 | .850315 | .13745 | .14482 | 26.957 | 2.84×10⁻²⁹ | .1561 |
| 16 | .925640 | .45163 | .50167 | 2.380 | 7.36×10⁻²⁰ | .4965 |
| 64 | .932507 | .89248 | .90531 | 1.0273 | .000126 | .9093 |

Unconditional here means averaged over input signs and emitted bits given an ideal traversal. The last column assumes at least 64 extra levels below the original support and a work store, so translation does not encounter an edge. The actual all-correct probability at L=64 is 1.745×10⁻⁸. Probability of ≥90% correct is .97436. L=64 passes 99% **relative visibility**, while all three miss the 99% reference fidelity and 1% variance gates at 256. With no guard the cumulative probability of first overflow by use 256 is .99362 even for L=64. At least 63 empty levels above these 64 keep that flag below .01. The exact non-overflow law uses 256 guards. Pruning overflows changes the conditional law.

[Code](sign.py) compares integer convolution coefficients with an independent phase quadrature across every success count, then compares all-correct probability with a matrix eigenvalue bound. The numerical tests cover L=4,16,64 and N=1,2,16,64,256. Trapezoid order exceeds the trigonometric polynomial degree. Output tolerances are given in the [audit](audit.md).

## A pure token cannot be returned perfectly

Assume a finite pure token with occupied endpoints of equal nonzero probability w, and let ε be one minus its unconditional return fidelity. For the accuracy p of any single selected input sign, even after a joint measurement,

    |2p−1| ≤ 2√[(1−w)ε/w] + ε.

The other independent signs average to a diagonal input. Purify invariant auxiliaries by adding an opposite charge to obtain a definite total. Include all work systems in the dilation. The signed output observable O is a contraction outside the returned token and commutes with the remaining total charge. For input excitation t=0,1 decompose the final state as |r⟩|u_t⟩+|e_t⟩ with the error orthogonal on the token and d_t=‖e_t‖². Then ε=c²d₀+s²d₁.

For remaining charge ℓ different from t, conservation makes at least one endpoint of the original token unavailable. On projection onto |r⟩ the squared norm of this part is at most (1−w) times its preprojection weight. Consequently the squared norm of the wrong-charge part of u_t is at most (1−w)d_t/w. Split ⟨u₀|O|u₁⟩ at ℓ≤0 and ℓ≥1. Each term requires a wrong charge on one side. The error pair adds at most √(d₀d₁). Multiply by 2cs and use Cauchy on c√d₀,s√d₁. The [finite algebra](Cycle.lean) checks projection-loss rearrangement, the weighted inequality and the zero-error case. Zero error then forces p=1/2. Conditioning on a successful restoration, allowing an unaccounted phase pilot or using the returned token itself to read the answer invalidates the conclusion.

**Leading constant.** For a strictly positive real token on consecutive levels with equal edge weights, choose small λ. On signal 0 with token n send amplitude iλs² r_(n−1)/r_n to level n−1 with remaining charge one. On signal 1 send −iλc² r_(n+1)/r_n to level n+1 with remaining charge zero. Missing neighbors give zero. Keep residual positive amplitudes in place, using distinct orthogonal labels for all four branches. At each remaining charge read the X quadrature between the shifted and stationary labels. The shifted packet is proportional to r missing one endpoint. Unshifted amplitude changes are O(λ²), contributing O(λ⁴) to leakage. Thus ε=λ²c²s²w(1−w)+O(λ⁴), while |2p−1|=2csλ(1−w)+O(λ³). The coefficient of √ε is attainable. The weak instrument in [the log](sign.log) checks four λ values. For L=4 even a single sign at the optimum marginal accuracy entails ε≥.01864. The endpoint bound weakens for long or heavily tapered references. The code also checks a looser program-overlap estimate in [the supplement](scale.md).

## Literature and scope

Compare [Bartlett et al. on reference degradation](https://arxiv.org/abs/quant-ph/0602069), [Åberg on catalytic coherence](https://arxiv.org/abs/1304.1060), [Marvian and Spekkens on approximate broadcasting](https://arxiv.org/abs/1812.08766) and [state discrimination](https://arxiv.org/abs/0810.1970). The block solution, return inequality and finite controls are our calculations for the specified task. No priority claim. The phase slot and gap are inputs. The proof uses no metric distance and yields no absolute duration.
