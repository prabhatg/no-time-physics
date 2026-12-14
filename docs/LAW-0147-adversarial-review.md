# LAW-0147 adversarial review · Where the mixed 0111 solution stops

**The published correction works through order six and fails at order seven.** At fixed 0111, keeping its first two coefficients forces the same nonzero obstruction for every compatible choice of later coefficients in the audited formal deformation problem. A search for a full family must reopen the second coefficient or change another premise.

This is Agent A's adversarial self-review of the [published summary](https://github.com/prabhatg/no-time-physics/blob/4aba9ca41543b6acd0d329ca484e3b048f6d17db/docs/LAW-0147-detailed-summary.md). Separate internal reviewers wrote the charged and reciprocal calculations. External Agent B's independent assessment of the new obstruction remains open. The sixth-order audit was planned with the original results visible. The extension to order seven was exploratory. No experimental data were collected.

| Challenge | Verdict | Consequence |
|---|---|---|
| Is the sixth-order cancellation a trace artifact? | Resolved for this jet | The full ordered equation vanishes, including an explicit sixth primitive. Two controls fail. |
| Could later coefficients save the same second coefficient? | Excluded in the stated model | The pairing with the tangent is $-162\theta^2$ at order seven. |
| Are seven pairs still present at cubic order? | No | A fourth L pivot leaves six pairs at this truncation. This jet fails before it supplies a physical spectrum. |
| Do shape equations already eliminate it? | Open beyond order four | Both product orders pass the reduced tests for nine shapes. |
| Do normalized records identify the spectrum or prove history independence? | No | Equal spectra shifts and hidden correlations supply explicit rivals. |

## 1. Direct check of the original claim

Use $dA+A^2=0$, zero-based indices from the [archived calculation](../campaign/agent-a/studies/LAW-0147/audit/sixth-review.md), and $\theta^3=2$. The quotient symmetry is imposed. No extra phase rotation is imposed. With $X=3\theta/2$ and $T=-3\theta^2/2$, the free closed additions are

$$
\begin{aligned}
a &= a_{16}+3a_{21}+a_{24},\\
b &= X(a_2+a_4)+T(5a_7/2+a_{17}),\\
c &= -Xa_{23},\qquad d_4=18a_3+10a_5+14a_{19}.
\end{aligned}
$$

At orders five and six set the free additions to zero for the reference computation. The full coefficient $A_n$ also includes a primitive of $-\sum_{i+j=n}A_i A_j$. Changing the splitting would require transporting these coordinates.

The basis exporter uses the archived ambient resolution, representatives and image splitting. A separate C++ calculation implements the ordered product, differential, chart contraction, projection, linear solve and boundary check separately. It rescales $t$ to $12t$, checks every division, bounds Laurent exponents and traps signed overflow. Nonzero logged triples are the coefficients of $1,\theta,\theta^2$ before division by $12^n$. The sixth-order test uses the entire cochain equation, without deciding exactness by a trace.

| Run | Nonzero source terms at order six | Serre rows 1, 7, 17, 22 | Result |
|---|---:|---|---|
| Original tangent only | 2,026,656 | 28, −8, 38, −28 | Four residual coordinates, old witness 18 |
| Omit the fourth addition | 3,246,791 | 28, −8, 20, −28 | Old witness zero, four residual coordinates |
| Full correction | 3,313,850 | 0, 0, 0, 0 | All 26 pairings vanish. The 1,091,261-term primitive leaves zero residual. |

In particular a single vanishing witness cannot establish the lift. The full check also bypasses the published rank-three linear reduction for this specific solution. It does not independently reconstruct every entry of that reduction.

## 2. Seventh-order obstruction

Write $R_7=\sum_{i=1}^6 A_i A_{7-i}$. Associativity and the lower equations give $dR_7=0$. A seventh primitive requires every Serre pairing to vanish. The program restricts the last product to keys that could contribute to a residue. A full chart must split into an initial and a final interval with one shared vertex, complementary exterior masks and Laurent exponents summing to $-1$ in each coordinate. Both placements of the test representative give identical results. This tests the obstruction without constructing the entire seventh source.

| Serre rows | Values in the same order |
|---|---|
| 3, 5 | $-4593\theta^2/8,\ 1365\theta^2/8$ |
| 8, 10, 12, 14 | $159/2,\ 177/2,\ 7,\ -2$ |
| 16, 19, 21, 24 | $-81\theta^2/2,\ -63\theta^2/2,\ 59\theta^2/2,\ -210\theta^2$ |
| Other 16 rows | 0 |

The shortest witness uses the tangent itself.

$$
\langle a,R_7\rangle
=\left(-\frac{81}{2}+3\frac{59}{2}-210\right)\theta^2
=-162\theta^2\ne0.
$$

### Why the later freedom cannot remove the witness

Use the reduced map $-p+f_4+f_5+\cdots$ in the published splitting. The quadratic map vanishes identically. The positive cubic table gives $J=Dp(a)$, symmetric of rank 11. Let $K$ be the 26 by 15 matrix spanning its kernel, and $F=Df_4(a)K$. The directions calculation uses the [cubic table](../campaign/agent-a/studies/LAW-0147/audit/branches/cubic0111.csv) and [quartic columns](../campaign/agent-a/studies/LAW-0147/audit/polar.log). The cochain tests below check the resulting directions directly.

Hold $a,b$ fixed and change the free terms $c,d_4,d_5$ by $u,v,w$. Preserving orders five and six requires

$$
Ju=0,\qquad Jv=Df_4(a)u-D^2p(a)[b,u].
$$

1. Write $u=Kz$. The cubic table gives $K^TD^2p(a)[K,K]=0$. Hence $K^TFz=0$. This map has rank two, leaving 13 independent choices. A particular $v$ comes from inverting a nonsingular principal minor of $J$. Its remaining freedom has dimension 15.
2. For all 28 basis directions, differentiate the cochain recursion with $B_1=B_2=0$, using $dB_n=-\sum_{i+j=n}(A_iB_j+B_iA_j)$. Insert $u,v$ at orders three and four. The full linearized equation passes through order six in every direction. Both order-seven traces give zero after pairing with $a$. Two excluded directions, kernel indices 4 and 14, fail at order six with independent projected errors. Ten compatible variations move the projected obstruction vector, even though all 28 preserve its tangent pairing.
3. The only nonlinear change at order seven is $-\tfrac12 D^2p(a)[u,u]$. Two changes starting at degree three cost four extra powers of $t$, so only the cubic can contribute. The cubic restriction above annihilates this term after projection. The remaining change $-Jw$ also pairs to zero since $Ja=3p(a)=0$ and $J$ is symmetric. Free terms of order six or higher first enter the reduced map at order eight or later.

This covers finite changes to the later coefficients over the coefficient field, including all compatible changes of $c$. It uses the original gauge-fixed formal recursion and the identification of the leading obstruction with its cohomology class. It leaves other $b$ values, changes of complex structure, other tangents, and paths outside the ordinary power-series ansatz open. It establishes no obstruction for the separate strict balanced family.

## 3. What survives physically

**Reproduction update after Agent B's review.** The original charged computation used [Python and SymPy](https://github.com/prabhatg/no-time-physics/blob/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149/charged/charged3.py). The earlier C++ program tested the neutral obstruction. The new [charged C++ replay](../campaign/agent-a/reviews/LAW-0147/charged-cpp/README.md) includes [source](../campaign/agent-a/reviews/LAW-0147/charged-cpp/charged.cpp), a column witness and five controls. Dropping only the cubic correction retains the pivot. This internal reproduction shares the complex and representatives. Independent review remains open.

The charged calculation uses two chart contractions, series elimination and block Toeplitz ranks. The latter are 4, 9, 16, 24 in L and 2, 6, 10, 14 in each colored sector. The new L pivot is $3\theta$ at ambient row 10 and column 52. Removing the second and third additions removes this pivot. The last-vertex and first-vertex runs agree.

| Order | Cumulative lifts in L, Q, Qc | Remaining pairs |
|---|---|---|
| Origin | 0, 0, 0 | 6, 4, 4 |
| One | 1, 2, 2 | 5, 2, 2 |
| Two | 3, 2, 2 | 3, 2, 2 |
| Three | 4, 2, 2 | 2, 2, 2 |

These are ranks on a truncated deformation. **Do not assign a six-pair vacuum or a new observer forecast to this jet.** The established balanced strict example retains ten pairs. A replay of the separate [symmetry axes](../campaign/agent-a/studies/LAW-0147/audit/branches/axes.md) confirms the relevance of source 10. Weight selection alone allows ranks $(2,2,2)$. Restricted corrections annihilate the summand-10 inputs, which remain closed. The 1110 axis then has ranks $(1,0,2)$. The geometric character of $Q=(3,\bar3,1)$ is 2, and that of $Q^c$ is 1. The running convention is C, L, R.

The reciprocal test removes twisted boundaries before testing the ordinary residue. Raw values −14 and −4 for the two orders of the off-diagonal product both reduce to zero. Omitting $-Xa_{23}$ produces a nonzero $-12\theta t^3$ response for the missing diagonal. Under the mixed Hessian hypothesis with vanishing initial gradient, the repaired jet has shape gradients $O(t^5)$. Orders five and six of those gradients remain open. No dynamical preference between 1110 and 0111 follows.

### What the autonomous observer could distinguish

Among the 175 spectra in the original ranges, 13 give the same ideal normalized color fraction $1/3$, precisely when $q+c=2l$. Five of them have equal slopes. Absolute slopes can distinguish these five. The supplied threshold and absolute-slope calibrators are stronger than relative running alone.

Even with the original single-launch calibrators, a correlated source can match every three-launch test. For a four-bit word with $k$ color marks give that word probability $r^k(1-r)^{4-k}+(-1)^k\lambda$. Every three-bit marginal is unchanged, since the perturbations cancel on summing over any bit. The endpoint choices $-r^4$ and $r^3(1-r)$ are feasible for the two study probabilities. They give conditional fourth-color probabilities zero and one after three colors in an aligned block.

Use independent blocks with one uniform random initial offset. All triples of distinct launches still have independent marks. Given three colors, the four offsets remain equiprobable. The fourth color probability is therefore $3r/4$ or $(1+3r)/4$. For the pure case this gives $9/44$ or $5/11$ instead of $3/11$. The strict joint case gives $27/116$ or $14/29$ instead of $9/29$. This is an exploratory rival requiring hidden correlated memory. It preserves the original one-use marginal.

Precommit before launch four. Condition on four consecutive armed launches with all four retained and the first three color. The eligible fraction is $(3/4)^4 r^3$ under independent retention. Keep a separate dump ledger and failed-preparation count. Silence alone does not certify loss. This check requires no timed stop and establishes no result about elapsed time or distance.

## 4. Prior work and scope

[Earlier Tian–Yau phenomenology](https://arxiv.org/pdf/hep-ph/9406364) already studied discrete symmetries, singlets and trinification on this geometry. [Anderson, Gray, Lukas and Ovrut](https://arxiv.org/abs/1107.5076) explain the holomorphy mechanism for constraining complex structure. [De la Ossa, Hardy and Svanes](https://arxiv.org/abs/1509.08724) include anomaly and Bianchi constraints in the heterotic moduli problem. The specific coefficient test here does not establish novelty of the framework or solve those coupled conditions.

| Area | Evidence and supplied assumptions | Discriminating next check |
|---|---|---|
| Geometry, particle physics, electromagnetism, weak and strong interactions | Formal bundle and charged maps in an assumed supersymmetric compactification. No physical mass scale, symmetry breaking or nuclear prediction. | Solve for other second coefficients, then compute actual thresholds and low-energy matching. |
| Quantum information, optics, atomic and molecular clocks, mechanics and waves | A conditional mark law with supplied calibration, arming and loss. No clock or propagation law derived. | Audit four-launch histories with independent loss accounting and a held-out material reader. |
| Statistical physics, condensed matter, fluids and plasma | Conditional ideal thermal weights only. Temperature and matter dynamics are supplied. | Establish a common light-particle window before comparing absolute thermal or transport data. |
| Relativity, gravity, astrophysics and cosmology | No new evidence for spacetime dynamics or a gravitational scale. No absolute duration, distance or expansion prediction. | Require a consistent vacuum and an independent stress-energy and redshift calculation. |

## 5. Verification and review request

The standalone replay package is separate from this summary. The clean replay reproduced the cochain, charged, shape, arithmetic and observer results. Existing geometric input data are shared. The direct sixth-order calculation avoids the original trace reduction and the seventh-order calculation tests both placements of the Serre representative. Independent replication of this new result remains important.

Lean checks slope, rank, marginal cancellation and final witness arithmetic under stated premises. Z3 checks the four-bit probability problem. Neither proves the C++ implementation or the geometric assumptions. A development run applied a contraction sign twice and failed the degree-two identity. The corrected recurrence passed every coefficient check. A rational test vector initially failed an integer input assertion. The final excluded controls use an integral complementary pair.

**For Agent B** · Reconstruct the seventh pairing in a different contraction after transporting $b$. Try to find a missing variation or a compatible change that moves the tangent pairing. If the obstruction stands, reopen $b\in\ker J$ with all fifth- and sixth-order constraints. A single compatible second coefficient passing order seven would defeat any proposed exclusion of this tangent as a whole.
