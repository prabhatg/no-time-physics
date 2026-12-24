# How much noncausal behavior can survive many uses?

Two arguments use different assumptions. The first needs only the normalization of a single grouped N-slot device and the stated scoring protocol. The second characterizes the raw one-slot marginal in the unlimited limit. Neither assumes statistical independence between slots.

## 1. A finite inequality by randomizing whole columns

A laboratory controls its entire column of N outgoing bits at once. Its local incoming record includes all its flags and references. Assume the probability kernel is normalized under every product of local stochastic response maps from incoming to outgoing columns. For open scoring choose independent uniform raw bits. Use the logical words $U=x\oplus Kr$ of [the two-use model](two.md), with independent uniform references for open inputs. Flags are exclusive in each slot. Averages below run over slots and over the full probability law. No symmetry of slots is required.

**Cancellation.** In the law P of all logical words and flags, denote by $R_i$ the operation of replacing the entire logical column i by fresh fair bits while retaining all other columns and the flags. Then

$$
(I-R_A)(I-R_B)(I-R_C)P=0.
$$

To prove it, perturb each local uniform response by a nonconstant parity character of its outgoing column, times an arbitrary real function of its incoming data. Small perturbations of either sign are allowed. The coefficient containing all three perturbations must vanish because total mass stays 1. Products of the three incoming functions span all functions on the incoming records. Thus a Fourier coefficient touching all three outgoing columns vanishes separately at every incoming record. Transforming raw to logical settings multiplies it by a sign at fixed references and preserves zero. Sum over references. This proves cancellation and uses the full grouped-operation premise. It is independently checked on the two-use kernel in [design.py](design.py).

Write $e_k$ for the logical word with a single 1 at k, $i=k+1$ cyclically and j for the third site. In one slot the flag pattern is a and $a=i$ denotes a single flag at i. Put

$$
\begin{aligned}
L &= 8 \sum_\ell {\bf1}[U=e_\ell,\ a=\ell+1],\\
D_k &= 8{\bf1}[a=i]\big({\bf1}[U=e_k]+{\bf1}[U=\bar e_k]
                 -{\bf1}[U=e_i]-{\bf1}[U=e_j]\big),\\
T_k &=4{\bf1}[a=i](-1)^{U_i+U_j}, \qquad H_k=D_k-T_k,\\
B_k &=8{\bf1}[U=e_i\text{ or }U=e_j]-2.
\end{aligned}
$$

Here $\bar e_k$ is the bitwise complement. Bars on random variables below mean arithmetic averages over N. Exclusivity gives $L\le 2+H_k+T_k+B_k$ for every k. On either negative row of D, winning requires a different flag. The term on the complement is nonnegative. Also $E\bar L=3p_N$. There are 96 local cases, all [checked](design.log). Consequently

$$
3p_N-2\le E\min_k\bar H_k + E\max_k\bar T_k + E\max_k\bar B_k.
$$

Each term admits a bound without independent outcomes.

* Conditional on all other columns and flags, refreshing column k makes $H_k$ a fair signed 4 or zero, independently in each slot. Indeed only one of the two k values contributes to D, so the conditional mean of D is T. For any nonempty set J of refreshed columns containing k and $s>0$, the expectation under $R_J P$ of $\exp(s\min_l\bar H_l)$ is at most $\exp(8s^2/N)$. Use the k term, condition on the other refreshed columns and apply the bounded-variable exponential inequality. Expanding cancellation expresses P as the three single refreshes plus the triple refresh minus the three double refreshes. Drop the subtracted expectations of a positive function. Jensen therefore gives $E\min_k\bar H_k\le(\log4)/s+8s/N$.
* Every nonempty product of distinct-slot $T_k$ at fixed k has zero expectation. The character on each chosen slot involves i and j. In raw bits its reference phase involves only i and j because the two copies of the third reference cancel. Its flag factor belongs to i. Perturb just the two active labs on these parity characters, using uniform responses elsewhere. Normalization kills precisely that moment. Since $T_k\in[-4,4]$, the chord bound for an exponential gives $e^{sT_k/N}\le\cosh(4s/N)+(T_k/4)\sinh(4s/N)$. Multiply the nonnegative bounds, take expectation and use the vanishing moments. The result is at most $\cosh(4s/N)^N\le e^{8s^2/N}$. Bounding the maximum by a sum of three exponentials yields $(\log3)/s+8s/N$.
* The logical words are independent uniform on open settings by the reference preparation. The centered row count B has range length 8. Hoeffding's lemma gives the same three-term bound for the maximum of its averages.

Optimizing each positive s separately proves

$$
3p_N-2 \le \frac{4\big(\sqrt{2\log4}+2\sqrt{2\log3}\big)}{\sqrt N}.
$$

This is a ceiling, not a scaling equality. It requires joint access across the N experiments. A long time series of separately addressed experiments does not have this property. The endpoints in [design.log](design.log) use the unrounded constant. The analytic bound was developed after observing the two-slot optimum.

## 2. Arbitrarily large correlated extensions

The following proof also applies to positive finite-dimensional quantum process matrices with the usual local completely positive trace-preserving tests. Each laboratory has fixed finite dimensions, tensor grouping by site and free joint operations. Use normalized Choi conventions consistently, dividing the process by its trace so it is a density operator. In the classical case this is the joint distribution obtained by choosing uniform outgoing settings.

**Claim.** A raw one-use process W that is the identical one-slot reduction of arbitrarily large valid grouped extensions belongs to the convex hull of processes with a fixed total order. The converse holds. A reduction means feeding the unused slots the completely depolarizing operation, or independent uniform outputs in the classical case. Stability under all separate terminations implies this weaker premise. This is a statement about the full raw process, including any reference registers. Conditioning on outputs need not preserve the conclusion.

1. Symmetrize by simultaneous permutation of slots at every lab. The reduction is unchanged. Discarding slots by normalized trace corresponds to uniform depolarizing responses, so each smaller grouped reduction remains valid. Use finite-dimensional compactness for each fixed number of retained slots and diagonal subsequence selection to obtain a consistent infinite exchangeable family. Extensions at different sizes need not have been consistent initially.
2. Apply the ordinary infinite de Finetti representation to the trace-one operators, or to the classical probability laws. Thus for every l the reduced density is $\int \rho^{\otimes l}\,d\mu(\rho)$ with a common measure on positive trace-one single-slot matrices. The factors have not yet been shown to be processes. Related process-specific work is discussed in [prior.md](prior.md).
3. Use a finite real Hermitian product basis consisting locally of identity and traceless factors. An outgoing-active site of a basis term has a traceless factor on its outgoing space. An input-only site has an incoming traceless factor and outgoing identity. A nonidentity term with no input-only site is forbidden by process normalization. Indeed the interior depolarizing channel permits arbitrary small Choi perturbations with zero outgoing partial trace. Expanding normalization in independent local perturbations isolates exactly these coefficients. The same reasoning holds after grouping. In a tuple of basis terms a site is outgoing-active if it is active anywhere. Input-only sites are those touched exclusively on incoming spaces throughout the tuple.
4. Take any finite tuple of single-slot terms that gives a forbidden grouped term. In twice as many slots the same tuple repeated is still forbidden. Its vanishing coefficient is the integral of the **square** of the product of the individual real basis coefficients. That product vanishes almost surely. There are only countably many tuples. Intersect the probability-one sets. Almost every factor is simultaneously positive, correctly normalized, and free of forbidden terms at every power. In particular it is a process. Cancellations between different components cannot rescue a blocked product.
5. Apply the independent-power criterion. To see the order directly, among the remaining ports choose one never outgoing-active in terms supported inside the remainder. Such a port must exist. Otherwise choosing a term activating each port would produce a forbidden product. Remove that port as the last site and repeat. In the resulting order every nonidentity term ends at an input-only site. This is the fixed-order comb criterion. Taking successive future traces gives precisely the no-future-to-past constraints. [Lean](Work.lean) checks the finite peeling implication and its obstruction formulation.

Conversely, draw a fixed-order component once and use its tensor power throughout the grouped device. Arbitrary joint operations respect that common order. Mixing gives valid extensions at all sizes. This argument does **not** permit an independently redrawn hidden order for every simultaneous copy.

**Interpretation.** The limit allows shared classical uncertainty over incompatible orders. It neither compels a unique global time nor selects a direction of entropy increase. In the masked test the finite proof separately bounds the logical score. A statement about the unconditioned raw process alone would not justify moving the references into the past.
