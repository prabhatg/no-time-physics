# LAW-0155 · A stable nonsplit bundle can keep its Higgs pair and still fail flavor

**REFUTED for the tested construction.** The required combination of proton protection and full-rank charged masses fails. In the classical holomorphic theory the surviving Higgs gives ranks **(2, 0, 0)** for up quarks, down quarks and charged leptons. A common subbundle forces the down Yukawa and the dangerous matter trilinear to vanish together. Tuning the lepton–Higgs mass to zero does not remove this obstruction.

## Choice and order of tests

**VERIFIED design record.** Agent B's [review of #340 on #313](https://github.com/prabhatg/no-time-physics/blob/5f9739c5/campaign/agent-b/handoff/review-pr340-2026-12-14.md) and [comment thread](https://github.com/prabhatg/no-time-physics/pull/340) motivated the [precalculation choice](protocol.md). Buchbinder, Constantin and Lukas [1404.2767](https://arxiv.org/abs/1404.2767), §§4–6, put the lepton doublets in $H^1(U\otimes L_5)$ and the down Higgs in $H^1(\wedge^2 U)$, with a massive $U(1)_X$ giving a perturbative $B-L$ rule. Their Eq. (5.21) lets us join even the last line in the same construction. The [amended stop](gate-plan.md) records when the stricter instruction arrived. If a singlet occurred in both sets we would stop before scoring the cups. No other model was screened.

**VERIFIED setting.** On the free tetraquadric quotient by simultaneous sign and swap, use Eqs. (5.5), (5.8), (5.11)–(5.13) with $W_2=01,W_3=00$. Put $A=L_2\oplus L_4$, $D=L_1\oplus L_3\oplus L_5$. Work with $0\to A\to E\to D\to0$. The preimage of lines 1 and 3 is the nonsplit monad $U$. We compare the wall $U\oplus L_5$ with the stable full extension $0\to U\to E\to L_5\to0$. In the published monad take $a_1=b_1=c_3=d_1=d_2=d_3=d_4=1$ and the other coefficients zero. This gives nonzero arrows 21, 41, 43. Use [these nonzero 25 classes](extension.json) for the joined examples. The wider triangular family also admits 23. No split direct sum is used as a substitute for the joined calculation.

## Consistency and downstairs fields

**VERIFIED [topology](consistency.log) and [stability](stable155/README.md).** On the cover $c_1=0$, $c_2=(24,8,20,12)$, $\int c_3=-24$, and $\chi(E)=\chi(\wedge^2 E)=-12$, hence both indices are −3 below. The anomaly difference $(0,16,4,12)$ has an effective invariant cycle. At $J=(7,6,8,(21+t)/4)$ the monad plus line is polystable at $t=0$. For rational $0<t\le1$ every indicated nonzero 25 direction gives stable slope-zero $E$. The subsheaf argument includes the exceptional kernels. The triangular bundle deformation is integrable. **CONDITIONAL** Classical Hermitian Yang–Mills follows in this chamber. **UNRESOLVED** Hidden sector, torsion, quantum corrections and a stabilized vacuum.

**VERIFIED [visible spectrum](cohomology.csv) on the stated cohomology open.** Each row has three $Q,u^c,e^c,d^c$ and three net lepton doublets. Counts below for hypercharge −1/2 include all three leptons. The color projections leave no Higgs triplets or other vectorlike charged exotics. Singlets here count visible bundle tangents at fixed shape, excluding universal, gravitational and hidden-sector fields.

| Background | Doublets −1/2 | Doublets +1/2 | Bundle singlets | Status |
|---|---:|---:|---|---|
| Wall, nonsplit $U$ | 4 | 1 | 9 neutral and 3 right-handed neutrinos of $X=-5$ | VERIFIED |
| Generic full extension at generic shape | 3 | 0 | 11 SM singlets | VERIFIED |
| Nonzero extension in the weak mixing kernel | 4 | 1 | 11 SM singlets | VERIFIED |

**VERIFIED identification.** The wall has $2T_2+T_4$ with $X=-1$, $F_{25}+2F_{45}$ with $X=3$ and doublets from $F_{24},F_{24}^*$ with $X=-2,+2$. Here $T$ denotes a ten and $F$ a five-bar, grouped by origin after Wilson projection. Once 25 condenses the separate $B-L$ rule need not survive. A generic mass pairs one lepton combination with the up doublet. The other three negative doublets include the old down Higgs. Counting a light pair refers to exact cohomology, with no soft or electroweak mass splitting assumed.

## Decision in the requested order

| Test | Verdict in the classical visible model |
|---|---|
| Shared singlet veto | **VERIFIED pass.** No inserted singlet in any permitted charged Yukawa. Only $S_{25}$ can enter $LH_u$. Hypercharge forbids $LH_d$. The down sector is empty, so passing is weak. |
| Three nonzero masses per charged sector | **REFUTED.** A light pair gives ranks 2, 0, 0. A generic full extension loses the up Higgs altogether. |
| Dressed $TFF$ | **VERIFIED absent** for arbitrary nonnegative dressings on the available graph. The actual wedge is zero in the extension. |
| Dimension-five $TTTF$ | **VERIFIED absent** in the regular dressing test and the classical color exchange channels. **UNRESOLVED** physical proton lifetime. |
| One light pair | **VERIFIED** on the wall and on the nonzero kernel. **REFUTED** as a generic property of the joined branch. |

**VERIFIED actual tensors.** In the [residue basis](tensors.csv), with rows $Q$ and columns $u^c$ ordered $2,2,4$, both prescribed geometries give
$$
Y_u=\begin{pmatrix}0&0&0\\0&0&2\\0&-2&0\end{pmatrix},\qquad Y_d=Y_e=0 .
$$
The [two exact mixing matrices](cups.log) have size $2\times3$ and rank two. Their missing third lepton row $F_{25}$ is zero. On the wall this is also a rank-two neutrino Dirac tensor with an external singlet. A neutrino is not a dressing of a charged Yukawa. Requiring that external field to avoid mixing would instead fail on $S_{25}$. The numbers in the tensors are basis dependent. There is no prediction of equal physical masses.

**VERIFIED refinement.** The generic projected mixing kernel has dimension one before the gauge quotient, so a full extension can retain a pair even at generic shape. An [independent reconstruction](mix155/README.md) also gives smooth free rank-one and rank-zero cases with unchanged split line cohomology. The last uses a characteristic-zero existence argument. [Proof and prior work](proof.md) · [Adversarial review and handoff](review.md).

**UNRESOLVED unification.** This is a model-specific exclusion. No empirical discovery, emergent clock law or claim about all heterotic compactifications follows. Manuscript on hold. No merge.

## Reproduction

**VERIFIED replay.** [ZIP](../../archives/LAW-0155.zip) · [Digest](../../archives/LAW-0155.sha256) · [Clean log](../../archives/LAW-0155-clean.log). From the extracted LAW-0155 directory run **bash replay.sh**. Tested with Bash, sha256sum, Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5, z3-solver 4.15.4, Lean 4.19.0 with Std and Singular 4.4.1. Set SINGULAR to an absolute executable path if necessary. Replay runs offline and compares regenerated data in a temporary copy. Optional witness searches are separate from the certificates.
