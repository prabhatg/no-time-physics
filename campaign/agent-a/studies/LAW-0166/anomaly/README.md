# Can fermion phases rescue a visible axion?

**VERIFIED scope.** Independent physical audit of the [LAW-0164 bicubic](../../LAW-0164/thresholds.md). Keep the Wilson choice (10,01), rank-three Dirac blocks, three families including neutral singlets, one light weak pair, no light triplet and gauged B−L. The hidden E₇ with two 56s carries no visible gauge charge. Both pairings of the linear Kähler correction vanish by 18−36/2=0. The universal angle is θ=−8π² Im S. The leading (color, weak, electromagnetic) weights are (1,1,8/3), with 8/3=1+5/3. The diagonal Kähler and hidden matter phases carry (0,0,0) at this order. See [LAW-0165](../../LAW-0165/axion/README.md), [Agrawal, Nee and Reig §§5–6](https://arxiv.org/pdf/2410.03820) and [Reig and Weigand §2](https://arxiv.org/pdf/2509.08042). The latter's mixed embedding loophole requires changing the embedding. A flat Wilson line alone does not give the hypercharge flux of that construction.

## Removing a phase twice gives a spurious signal

**CONDITIONAL matching.** Work locally away from zero masses, with left Weyl mass coefficients. Under a basis change giving a phase +b to a field in a monomial, its coefficient acquires the sum of those b's and the bare angles change by minus the corresponding anomalous trace. Use differentials per unit dimensionless displacement. Write U,D,L for d arg det of up, down and charged lepton masses including VEVs. Let G,J be d arg of gluino and wino Majorana masses. Write P for d arg of the higgsino mass, X for d arg det of the charged wino–higgsino matrix and τ,δ for extra massive triplet and doublet Dirac phases with |Y|=1/3,1/2. Use bare (n,w,e) above the explicitly integrated masses, including any independent local counterterms. The soft-photon and QCD weights and a possible weak instanton phase are

$$
N=n+U+D+3G+τ,\qquad
E=e+8U/3+2D/3+2L+2X+2τ/3+2δ,
$$
$$
W=w+2J+P+δ+d\arg\mathcal B.
$$

**VERIFIED algebra.** A fundamental Dirac pair contributes 2T=1 to its non-Abelian angle and twice the sum of squared charges on one side to E. Adjoint Majorana weights are 3 and 2. X tends to J+P in the unmixed limit. Do not add them again. For W the formula assumes mass saturation of four wino modes and a higgsino pair in the unbroken weak description. The remaining coefficient product ℬ must soak up nine Q and three L, with any soft or dressing factors included consistently. Its rephasing is 3Σb_Q+Σb_L. Other saturations have their own products. **UNRESOLVED** A physical W from an absent or vanishing product. An exact anomalous B or L rotation removes the vacuum angle in the absence of appropriate explicit breaking [Fileviez Pérez and Patel](https://arxiv.org/abs/1402.6340). QQQL violates both while preserving B−L. A derivative interaction after a local rotation cannot simply be dropped at arbitrary external momenta.

**VERIFIED subtraction.** For universal bare weights,

$$
E-8N/3=2(δ-τ)+2(L-D)+2X-8G,\quad
W-N=δ-τ+2J+P-3G+d\arg\mathcal B-U-D.
$$

**CONDITIONAL transfer.** Below QCD use E−1.92 N in the [previous soft-photon convention](../../LAW-0165/axion/README.md). An independent unit τ gives residuals (−2,−1) in the two subtractions, even with N canceled by n=−1. A common complete 5 plus conjugate threshold has δ=τ and gives neither residual. These are dimensionless weights. Multiply the physical photon weight by α/(2πf) for the coupling magnitude up to sign. The triplet logarithm has SU(5)-normalized hypercharge weight 2/5 and therefore photon weight 2/3. Its movable simple zero in LAW-0164 occurs off protection. On the protected patch its divisor w₀=0 is singular. A regular unit multiplying that mass changes the local phase slope. **UNRESOLVED** Regular tower terms, soft phases, physical masses, charged lepton–chargino mixing after B−L breaking and any global shift orbit generating the requisite differences. A pure phase of a fixed singular value leaves its one-loop mass potential constant. Generic changing Yukawa phases need not leave singular values or interactions fixed. A field redefinition alone changes none of the three invariant sums.

## A further obstruction from the actual QQQL tensor

**VERIFIED conditional theorem.** Consider an ordinary non-R continuous matter symmetry with constant full-rank Yukawa matrices and invariant nonzero μ. Denote the Higgs charges by hᵤ,h_d. Taking determinants of the three charged Yukawa invariances gives the matter plus higgsino traces N=−3(hᵤ+h_d), E=−6(hᵤ+h_d), both zero. This requires no universal family charges. If the two Hermitian quark Yukawa products on Q have scalar common commutant, every Q has one charge q. The protected tensor spans the entire dual L space by the nonzero lepton minor below. Its invariance forces every L charge to equal −3q. Thus W=9q−9q+hᵤ+h_d=0 as well. **UNRESOLVED** The commutant for the physically normalized witness, shifting spurions and R symmetries. Full rank alone does not prove the commutant hypothesis.

**VERIFIED new selection rule.** Use [LAW-0157's exact crossed tensor](../../LAW-0157/flavor.md) in adapted bases with α=β=(0,0,1). For i,k in the first plane the tensor vanishes. For i in that plane,
$$
D_{i3;jl}=M_{ij}\delta_{l3}-N_{il}\delta_{j3}.
$$
Here M,N are primitive matrices, unrelated to the anomaly weights. Every nonzero entry has at least two distinguished slots Q₃ or L₃ and at most three. An instanton of positive number k needs net 3k Q₃ and k L₃. This count follows either from the doublet index per color and family or the determinant transformation of the flavor measure. Suppose the only B,L violating sources are this tensor and its conjugate, with 3k+m direct copies and m conjugates. Allow r flavor-changing endomorphism insertions, each able to reduce the distinguished count by at most one. The net count must satisfy

$$
4k\ge 2(3k+m)-3m-r,\qquad m+r\ge 2k .
$$

**REFUTED** A nonzero flavor-blind cubic product of the protected QQQL terms by themselves. This result is basis independent as a vanishing tensor contraction. With a physical Hermitian metric one may choose orthonormal frames adapted to the two kernels, absorbing evaluation norms into the matrices. The count concerns the stated flavor spurions only. General soft tensors, additional violations or UV interactions need a new count.

**VERIFIED sharpness for flavor algebra.** Form the traceless matrices A_l with rows (D₂₃,−D₁₃,D₁₂) and columns j. They transform by conjugation up to det Q and the L action. The polynomial
$$
I(H,K)=\epsilon^{abc}\operatorname{tr}(A_a H A_b K A_c)
$$
has the required determinant weight. With the [exact input](../../LAW-0157/residue.log) in its displayed bases, I(1,1)=I(H,1)=0 but I(H,H)≠0 for H with diagonal 2, corner entries H₁₃=H₃₁=1 and other entries zero. Its value is the negative of the computed lepton minor, whose coefficient of the primitive cube root is 667770880/653093488683. This is a positive Hermitian control in a declared identity metric. The rank-two control A=(diag(1,−1,0),e₁₂,e₂₁) gives I(1,1)=6, so rank two alone would not suffice. **UNRESOLVED** A nonzero physical diagram with the required insertions. A common wavefunction basis change on all legs still gives zero.

## The electroweak alternative

**CONDITIONAL numeric check.** Use the schematic [Ibe, Yamazaki and Yanagida Eqs. 3, 11–13 and Fig. 1](https://arxiv.org/pdf/1811.04664), unit unknown prefactor, reduced Planck mass 2.435×10¹⁸ GeV, ρ=2.5×10⁻¹¹ eV⁴, I=1/α₂, S=2πI and the specified conjectural bound fS≤√(3/2) M̄. Their supersymmetric height assumes explicit B+L violation, flavor suppression 17⁻¹⁰, R selection and soft scale 1 TeV. The formula is exp(−S) 17⁻¹⁰ m_soft³ M̄. The non-SUSY comparison uses exp(−S) M̄⁴.

| Assumption | S | Height / ρ | f upper limit / M̄ |
|---|---:|---:|---:|
| SUSY paper Planck I=23 | 144.513 | 0.08371 | 0.008475 |
| SUSY substitute I=25 | 157.080 | 2.919×10⁻⁷ | 0.007797 |
| Non-SUSY I=48 | 301.593 | 1.472×10⁻¹¹ | 0.004061 |

**VERIFIED conditional stress test.** Replacing S alone by one in the SUSY expression gives 1.777×10⁶¹ times ρ. However an added massive vectorlike pair with total Dynkin index b enhances the one-loop exponential by (M̄/M)ᵇ and zero-mode insertions give the inverse. The paper's triplet at 10¹² GeV and four 5 pairs at 10 TeV give b=2 and 4 respectively. The octet carries no weak index. Their exponential gain is 2.084×10⁷⁰. Combining these nominal masses literally with I=23 yields exp(−S_new)>3.61×10⁷, outside physical perturbative running. Achieving S near one needs adjusted running and strong-coupling control. **REFUTED** Direct transplantation of those inputs into the chosen spectrum. The bicubic I=25 refers to unification, with no demonstrated MSSM continuation to the Planck scale. Extra states, FN and R selection, a distinct weak anomaly, small-instanton UV matching and dressed zero-mode saturation have not been derived. **UNRESOLVED** The rival in a different completion.

**VERIFIED replay.** Run `bash replay.sh` with Python 3, SymPy 1.14 and z3-solver 4.15.4. [Frozen forecast](protocol.md) · [exact script](audit.py) · [output](audit.log). Bounds use Machin's formula and alternating Taylor bounds at S/512 followed by outward rational rounding and powering. The solver checks rephasings, non-R traces and arbitrary positive instanton number. Group indices, zero-mode assignments and physical approximations are explicit inputs.
