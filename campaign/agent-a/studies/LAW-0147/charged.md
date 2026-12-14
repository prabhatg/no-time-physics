# Charged route at 0111 · a surviving symmetry protects color exotics

**For one two-pair alignment, an unbroken order-three symmetry leaves at least three extra down-type pairs even if all doublet and up-type vectorlike masses are available.** This holds at the tangent point and with the invariant direction 16 turned on, provided the symmetry survives. The alignment, the absence of other symmetry-breaking VEVs and the low-energy field content are assumptions. This parallel calculation is an exploratory effective-field-theory test. It does not compute the compactification's quartic coefficients.

## Same 0111 matter spaces

Use the projected spaces of LAW-0146 with global zero-based input and output labels. The lepton fields are $L_i:(1,3,\bar3)$ and $C_j=\bar L_j:(1,\bar3,3)$, independent chiral multiplets. Take canonical kinetic terms, vanishing colored VEVs and the following backgrounds in **one-based** gauge matrix indices.

$$
L_{14}=v E_{33},\quad C_7=\tilde v E_{33},\qquad
L_{21}=w E_{32},\quad C_{13}=\tilde w E_{23}.
$$

These are N and $\nu^c$ directions. The two entries are neutral under the Standard Model, charged under trinification. [Del Aguila et al., §§1.1–1.2](https://arxiv.org/pdf/hep-ph/9406364) motivate the pattern. We use our own geometry and flavor choices.

The traceless moment maps are
$$
D_L\propto [\sum (LL^\dagger-C^\dagger C)]_0,\qquad
D_R\propto [\sum (CC^\dagger-L^\dagger L)]_0 .
$$
Thus $|v|=|\tilde v|$ and $|w|=|\tilde w|$ solve all D equations. An unmatched magnitude fails. For a noncanonical metric the matching is in the physical norms. The first pair breaks nine generators, leaving the color algebra and $su(2)_L+su(2)_R+u(1)$. Together they break twelve and leave the color algebra and $su(2)_L+u(1)_Y$. The generator on fundamental representations has $6Y_L=(-1,-1,2)$ and $6Y_R=(-4,2,2)$. The code computes stabilizer dimensions using both fields and conjugates. Broken vectors have scales of order $g|v|$ and $g|w|$ with mixing. No colored Goldstones are eaten.

In the cubic truncation the determinant couplings have zero first derivatives because all L backgrounds have the same row and all C the same column. The colored trilinears have at least two fields with zero VEV. For each neutral $s_a$ use
$$
F_{s_a}\supset\sum_{ji} M^a_{ji}\mathrm{tr}(L_i C_j).
$$
The two nonzero traces $I_A=v\tilde v$, $I_B=w\tilde w$ lie outside every 0111 mixed lepton entry in [the cup data](couplings.csv). Cross traces vanish. For the neutral field $s_{16}=t$ alone the lepton matrix is zero, so the mixed cubic contributes no $F_L$ or $F_C$ either. Here t is a singlet amplitude, with field normalization absorbed. These tests leave the separate pure bundle and complex-structure equations in force. Treat statements at nonzero t as conditional on a consistent combined background, with couplings expanded at the tangent point.

## Quartic mass test and a competing F equation

Consider the projected $27\,\overline{27}\,L\,\bar L$ contraction
$$
W_4=M^{-1}\sum_{r=A,B}\mathrm{tr}(L_{i_r}C_{j_r})
\left(\sum_{ji}U^r_{ji}\bar Q_j Q_i+\sum_{ji}V^r_{ji}\overline{Q^c}_j Q^c_i\right).
$$
Here M is a supplied heavy scale, with $|v|,|w|,|t|\ll M$. The two spectator bilinears contract all gauge indices internally. Both derivatives and W vanish at the chosen zero colored background. The Hessian can produce masses of order $|I_r|/M$ even then. This is a particular trinification contraction, with independent Wilson coefficients. We have not assumed every coefficient descends from a common unbroken $E_6$ operator.

Set unit coefficients on the following entries (row, column), zero elsewhere, as an algebraic control.

| VEV | Q | $Q^c$ |
|---|---|---|
| A | (10,6), (12,20) | (9,4), (11,19) |
| B | (3,7), (5,12) | (4,8), (6,13) |

Both rectangular matrices have a minor $\pm(I_A I_B/M^2)^2$, unchanged by the known t entries $(10,12):+t$ and $(9,13):-t$ in holomorphic units. This attains doublet and up-conjugate ranks four for nonzero paired traces. Taking the quartic coefficients zero instead gives rank zero at the tangent point and one at linear order in t. The anomaly data, cubic calibration and gauge breaking are the same. Physical thresholds require kinetic metrics, mixing and the heavy couplings.

Critically, the tested phases also permit
$$
\Delta W=M^{-1}(\kappa I_A I_B+\mu t^2 I_B).
$$
The first term alone gives $M\partial_v W=\kappa\tilde v I_B$ and the second gives $M\partial_t W=2\mu t I_B$. With no other contributions one needs $\kappa=0$ and, for nonzero t, $\mu=0$. At t zero a nonzero net $W_4$ restricted to the leading VEV vector h is a radial obstruction. If $\nabla W_3(h)=0$, multiplying the next equation by h kills the correction $h^T W_3''(h)\delta h=2\nabla W_3(h)^T\delta h$, leaving $4W_4(h)=0$. Individual operator coefficients can cancel. These rivals are symmetry tests, not evidence for nonzero coefficients or a full F-flat solution.

## All-order obstruction for this alignment

Rotate $x_1\to\omega x_1$, $y_1\to\omega^{-1}y_1$ in **zero-based geometric indices** and compensate by $\mathrm{diag}(1,\omega,\omega^2)$ in $SU(3)_R$. This preserves the equations, volume form, Wilson action, the four VEVs and $s_{16}$. Assume it survives the rest of the vacuum and quantum effects. In the down sector there are 7 singlet components of Q and 8 of $\overline{Q^c}$ on one side, 4 of $\bar Q$ and 14 of $Q^c$ on the other. All color multiplicities are suppressed. The right indices contributing here are 2 and 3.

Let $X_i,Y_j$ denote the geometric weights of $H^1(V),H^2(V)$ under this generator. The triplet weights are $X_i,-Y_j-r$ and the **negatives** of antitriplet weights are $Y_j,-X_i-r$ where $r=1,2$ on those two right indices. Counting equal weights produces the blocks

| Charge mod 3 | Triplets | Antitriplets | Rank ceiling |
|---|---:|---:|---:|
| 0 | 7 | 4 | 4 |
| 1 | 4 | 7 | 4 |
| 2 | 4 | 7 | 4 |

Thus the maximal rank is at most 12. The control with only the displayed bilinears attains 12. Even arbitrary additional symmetry-preserving interactions, including $LQQ^c$, cannot push it to 15. At least three triplets and six antitriplets remain, equivalent to three net down antiquarks plus at least three extra pairs. This is a symmetry bound to all orders in invariant spurions, independent of the unknown coefficients. It does not cover other alignments or light colored sectors. A rival pairing (0,8), (3,2) has a residual block ceiling of 15. A ceiling need not be attained.

In a supersymmetric window below the Higgs and induced heavy thresholds, before electroweak breaking, let the leftover doublet, up and down pair counts be $p_q,p_u,p_d$. The [one-loop convention of Martin and Vaughn, Eq. 2.2](https://arxiv.org/pdf/hep-ph/9311340) gives $b_3=-3+2p_q+p_u+p_d\ge0$ here. Only the three net colored families would give $-3$. Threshold positions and any actual window are unmeasured. The symmetry control attains zero, independently of any colorless Higgs spectrum. This is a further obstruction to using this alignment as an observed low-energy spectrum.

## Scope attack and replay

[charged.py](charged.py) enumerates two distinct L flavors and two distinct C flavors paired as above. Among 1,080 assignments up to simultaneous exchange, 783 pass the cubic neutral F constraints. For each of four independent opposite coordinate phases, require $X_i-Y_j+X_k-Y_l=0$ for each quartic. Of the 783, 164 allow full spectator matchings in both sectors. All 164 permit some pure lepton quartic with a nonzero first derivative. Only 24 of these 164 have the rank-12 residual ceiling at t zero. Arbitrary flavor superpositions were not searched.

An extra exploratory filter rotates $x_0$ alone, possible because $f_0=0$. If tree-level couplings preserve residue covariance, the volume form has weight $\rho=1$ under it and a conjugate field has weight $-Y_j-\rho$ by Serre pairing. The volume insertion in the superpotential leaves the paired quartic test $X_i-Y_j+X_k-Y_l=\rho$. Opposite bundle-frame shifts cancel. Six assignments survive and all six permit $I_A I_B$ but neither square. This filter is unnecessary for the all-order bound. Further symmetries and integrating out massive fields may change the admissible effective tensors.

Run **python -B charged.py** and compare [charged.log](charged.log). The last digit of each input label is the extra coordinate weight. The optional input audit runs automatically alongside the pinned 0146 calculation files or when their directory is supplied as an argument. SymPy verifies stabilizers, moments, selected minors and algebraic controls. Z3 4.15.4 verifies the integer block bound with a rank-12 witness and excludes rank 13. The EFT identification and exactness of the symmetry remain physical assumptions. The decisive next calculation is the effective four-field tensor in this precise vacuum, including pure Higgs and mixed neutral terms, before any claim of decoupling.
