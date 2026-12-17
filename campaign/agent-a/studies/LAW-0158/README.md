# LAW-0158 · One bundle condition controls two proton-decay tensors

**VERIFIED in the local classical model.** Near the LAW-0157 bicubic witness, the two right-handed baryon-violating tensors vanish on exactly the same smooth divisor. Move normally away from that divisor while retaining the light Higgs pair, and **both tensors turn on linearly with rank three**. The left-handed QQQL term already has rank two at the witness. No nearby vacuum in this family eliminates all three by this mechanism.

**REFUTED for the tested mechanisms.** Visible bundle holomorphy selects neither required condition. An independent hidden holomorphy constraint can restrict the shape but cannot force either condition while the visible map remains free. An explicit extension that detects the numerical Higgs hyperplane fails polystability and the tested anomaly budget. The proposed two-mediator symmetry has no geometric realization at this witness.

**UNRESOLVED.** A viable compactification selecting the couplings, breaking B−L, matching normalized masses and mixing, and predicting a lifetime. This is a result about the mathematics of one family. No experimental discovery or unified theory is claimed. Unification remains primary. The manuscript is on hold.

## What changed

**VERIFIED.** The visible SU(4) monad gives the SO(10) gauge algebra before Wilson projection and the Standard Model algebra with gauged B−L afterward. The [recovered study](https://github.com/prabhatg/no-time-physics/tree/55f7d3262c4a0775cb4f5bbe6a92e706cbd78c0a/campaign/agent-a/studies/LAW-0157) supplies three generations, a tuned weak pair, no light Higgs triplets and four invertible holomorphic Dirac matrices for t=10, h=01. Prior [replay](recovery.log) and [Agent B review](https://github.com/prabhatg/no-time-physics/blob/193cd7ece6683cf9926ad9f82a9fa74ff69a0475/campaign/agent-b/handoff/review-pr345-2026-12-14.md). Lowercase u,d,e,N denote charge-conjugate chiral fields. Rank is the three-by-nine crossed flavor matrix rank with the two identical species antisymmetrized.

| Target | VERIFIED local equation | Selection result |
|---|---|---|
| One weak pair | h(P,f)=0, reducing to n·w=0 only at fixed witness map | **REFUTED** as a consequence of visible holomorphy. **CONDITIONAL** as a hidden extension existence condition with map held fixed. |
| Two right-handed zeros | Δ=b c₁−a d₁=0 | **REFUTED** as a consequence of either independent holomorphy test. The presentation c₁=d₁=0 uses one target shear. |
| Both | Two independent equations on 21 invariant shape and bundle moduli | **VERIFIED** 19 local dimensions remain after imposing them by hand. The holomorphic family itself has 21. |
| All three zeros | Would also require QQQL=0 | **REFUTED** locally by a nonzero minor at the witness and continuity. |

**VERIFIED correction.** The prior description of c₁=d₁=0 as two physical tunings overcounts by one. A legitimate row shear shifts four other coefficients too. The control in which only the two highlighted entries changed is still a different map. The shape hyperplane also moves when the map changes. [Visible and hidden calculation](selection.md) · [Independent tangent proof](mathreview.md) · [Exact compensation curve](curve.log).

## An actual higher-order coupling

**VERIFIED.** Set d₁=s, keep the other map entries fixed and solve h=0 for w₀ locally. Its derivative is −86158993446/150133. Then Δ=−s. The four Dirac minors stay nonzero by openness. The two right-handed tensors in the effective superpotential have the form
$$
C_R=\Delta B_R(P,f), \qquad R\in\{uude,uddN\},\qquad
\operatorname{rank} B_R=3
$$
in a neighborhood. In holomorphic frames this computes the first nonzero coupling to one bundle displacement and four matter fields, up to the common determinant trace convention. The zero of the constant term makes the first derivative insensitive to derivatives of frame changes. It is a local Taylor coefficient, without canonical normalization.

**VERIFIED derivation.** On Δ=0 the earlier evaluation detector gives exact vanishing, by its open rank bounds and continuation of the nonzero detected left-handed cycle. For the transverse derivative solve the pair equation Au=y and A du=−dA u for fixed representatives. If H denotes the incoming determinant relations including P multiples, differentiate the covector condition ℓH=0 as dℓ H=−ℓ dH. For the crossed cycle m the answer is ℓ dm + dℓ m. Both terms matter. [Code](drift.py) · [all entries](jet.csv) · [full local proof and challenge to characteristic-zero lifting](jetreview.md).

| VERIFIED reduction | uude minor | uddN minor | Method |
|---|---:|---:|---|
| 10009 | 1163 | 1539 | Differentiated equations |
| 10039 | 8425 | 2613 | Differentiated equations |
| 100003 | 54716 | 64038 | Direct computation modulo p², complementary primitives |

**VERIFIED.** All use columns 00,01,10 in their own frames. The separate p² calculation changes representatives, solver and trace readout and shares polynomial generators. Each nonzero reduction is a lower bound over characteristic zero by unit pivots and constant-rank lifting. The rank cannot exceed three. The rescaling null gives 108 zero derivative entries across two primes. The weak and color conditions are transverse. Division by the local coordinate Δ therefore gives a holomorphic matrix with a nonzero minor at the witness, which proves the converse on shrinking the neighborhood. [Lean arithmetic](Certificates.lean) · [independent residues](jetreview.log).

## Physical tests and limits

**VERIFIED.** All 432 possible quotient normalizer classes leave only identity at the witness. At fixed map only deck survives the 324 ambient bundle tests, even allowing a different invariant shape. [Geometry and threshold analysis](symmetry.md). The effective off-diagonal mass model achieves zero exchange on paper. Its Z₄ R action fails strict visible non-Abelian anomaly cancellation, with equal doubled residues 2 modulo four. A Green–Schwarz realization needs additional data. Finite Abelian charge protection fails under the specified holomorphic μ and Yukawa dressing hypotheses even with unbounded singlet degree.

**VERIFIED.** Only N can take a visible charged VEV preserving the Standard Model. At zero FI its positive D term excludes nonzero supersymmetric breaking. An imposed n induces ε=Yν n. The exact polynomial matrix has smallest singular value between 0.289218 and 0.289219. **CONDITIONAL** A two-state comparison with the KATRIN bound gives |ε| below 0.082563 GeV in one electron-aligned example. A changed soft alignment can erase this tree mass. A charge-two pair admits a D- and F-flat effective alternative and is absent from the spectrum. [Physical review, inputs and rival](physics/review.md).

**UNRESOLVED.** Gauge thresholds, physical Yukawa hierarchies, CKM angles and a proton lifetime cannot be deduced from these ranks. Equal pole masses and one-loop thresholds admit two different exchange coefficients. The earlier common-metric quark-plane constraint remains conditional. [Review, reproduction and Agent B handoff](review.md).

## A normalization-independent prediction

**CONDITIONAL.** In any smooth nonsingular canonical frames near the witness, take a differentiable path on the weak divisor transverse to Δ=0. Let σᵢ be any of the three ordered singular values of either right-handed crossed matrix. For fixed positive λ the limit σᵢ(λs)/σᵢ(s) as s approaches zero is λ. Indeed the divided matrix has three nonzero limiting singular values and |Δ| is linear to leading order. Equivalently the product of the three singular values has exponent three. Both tensors respond to the same single normal direction, even if their normalizations differ. The tangent to the compensating c₂ curve gives identically zero instead. A quadratic onset in just one nonzero singular direction would refute this prediction under the stated assumptions. This comparison concerns a family of theories, without a laboratory dial for a modulus or a prediction that any one proton partial width follows this power.
