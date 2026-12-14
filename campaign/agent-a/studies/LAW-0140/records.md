# Prediction without an elapsed-time input

## What can be committed in advance

The data are stored photon amplitudes labeled by a dimensionless vacuum ratio. Each key denotes a distinct prepared sector, not a time at which a moving brane must be sampled. The decision function receives no frequency, pulse length, simulation step, order of arrival or later hyper measurement. Its target is the sign of the leading DD minus ND phase slope or a conditional tag preference. A positive common scale multiplies all entries and their error bars without changing the decision. Unknown *relative* calibrations between settings do change it.

A causal implementation would need each required record to be accepted once and the decision latched before either target interaction is enabled. A partial prefix is insufficient. A distinct later tag must carry the preparation identity. No elapsed-time rule can convert a missing tag into a local negative result. The formal record policy in [Records.lean](Records.lean) is a constraint on this ordering. It does not build a source, a detector or a physical memory. Input order invariance presupposes distinguishable keys and a stable calibrated theory. The dynamics used to derive the data retain Lorentzian propagation, scattering boundary conditions, externally specified moduli and the quantum action scale.

## Frozen finite test

For nonincreasing A divide the **vacuum** interval $[0,t]$ into 64 cells. Right and left endpoint averages bound the true mean. Decrease the lower mean by e and increase the upper mean by e for arbitrary absolute measurement errors $e=0.001$. No statistical independence is required. Compare the resulting interval with $(1+t)A(t)$ including its own error. Their difference divided by t bounds G. Certify only if zero is excluded. The tolerance is a specified stress level, without a measured instrument precision. An independent charge-block script supplies exact central inputs. The predictor uses only [photon records](photons.csv). The evaluator then opens [the targets](truth.csv).

| Frozen rank N | t=1/32 | t=1/2 | Just below zero | Separate origin test |
|---|---|---|---|---|
| 1 | − | + | abstain | − |
| 2 | − | + | abstain | − |
| 4 | − | + | abstain | − |
| 16 | abstain | + | abstain | − |
| 64 | abstain | abstain | abstain | abstain |

The five near-zero cases use the last multiple of 1/10000 below each crossing. The frozen rule issued 7 of 15 local decisions correctly and abstained on 8. Three abstentions missed a predicted decision. The separate bound issued 4 of 5 and missed its fifth. No wrong signs occurred. These deterministic checks are not frequencies of experimental success. See [unrounded intervals](predictions.csv) and [scored rows](score.csv). Missing keys, duplicate keys and a single origin value are rejected. Reordering and reversing key delivery leave the score unchanged. Changing the phase convention reverses the signed phase. At zero pump or in the co-moving branch the amplitude difference gives no nonzero phase.

**Post-freeze repair.** Adding convexity brackets the same integral between a 32-cell midpoint mean and a 64-cell trapezoidal mean using only the existing records. This resolves all three missed local decisions, with all five near-zero cases still unresolved. Convexity holds for the weak profile and is an extra prior elsewhere. The separate N=64 origin comparison becomes decisive using $h=1/1024$ from the same stored grid. The upper gap bound becomes −0.2044. This displacement was selected after scoring.

## The two-reading certificate

The [transfer equations](derivation.md) imply

$$A_0-A(h)=2h B_0-2h\int_0^h C(u)du-h^2C(h).$$

Consequently, for nonnegative C along the segment,

$$B_0\ \ge\ \frac{A_0-A(h)}{2h},\qquad B(h)\ \le\ \frac{A_0-A(h)}{2h}.$$

The second follows from the radial identity at the endpoint. If $C\le C_{\max}$ the first inequality also bounds $B_0$ from above by the secant plus $3h C_{\max}/2$. Positivity here is a separate premise on the **subtracted** channel. For the one-loop sum it is explicit. General dispersion arguments require control over light cuts, analyticity and the forward limit, especially if gravity is present. Compare [Adams et al.](https://arxiv.org/pdf/hep-th/0602178).

For $N=1$, $A_0=14$, $A(1/32)=3782/289$ and $A(1/2)=8$. The first pair bounds $B_0\ge4224/289>14$. The origin decision survives the quoted errors, giving $B_0\ge14.5839169$. The large displacement pair gives $B(1/2)\le6.002<7.999$. These two conclusions require no assumed photon monotonicity. They do require matching and nonnegative C throughout the stated range. The labels themselves have been treated as exact. For uncertain h use the largest admissible h for a positive numerator lower bound and the smallest for an upper bound, including any drift in the amplitude calibration.

## From amplitudes to an event probability

Take one opposite-helicity photon pair with noncollinear kinematics and compare two massless final channels. Label the pair of one specified real DD species D and the pair of one specified relative-hyper species R. Use common angular cuts. Crossing the analytic stress contact gives the same two-body kinematic factor proportional to $[1|p_3|2\rangle^2$ for the two amplitudes. Terms proportional to $S(\partial q)^2$ do not enter the opposite-helicity projection. The identical-particle factor is common. Thus in the leading-contact approximation with equal tag acceptance,

$$P(R\mid D\ \text{or}\ R,t)=\frac{B(t)^2}{A(t)^2+B(t)^2}.$$

One must separate contaminating exchanges and cuts at the amplitude level. An S-matrix subtraction is not a physical event filter. This prediction needs those terms to be negligible or explicitly included in the physical tag probabilities. It presumes the same incident distribution for the two alternatives within a sector, and a sufficiently low energy range. It has no intrinsic clock input. It loses the sign of B, so the preference inferred from the upper bound needs $B\ge0$ as well.

At the weak origin the probability is $64/113$. The smooth rival with $B_0=12$ gives $36/85$ and predicts the other tag more often. A relative R detection efficiency of $9/16$ mimics that rival exactly at the weak origin. At $t=1/2$ the weak R probability is $1/5$.

To reduce this ambiguity, associate an origin preparation with an offset preparation by an immutable label. Commit to **R at the origin, D at the offset** on discordant accepted pairs. This conditional decision is made before the outcome, and can be scored only after both tags arrive. Let $x=P(R_0,D_1)$ and $y=P(D_0,R_1)$. If the two sectors factor and acceptance separates into sector and species factors, the ratio $x/y$ cancels the common species bias and sector intensities. For the weak amplitudes,

$$x/y=256/49,\qquad P(R_0,D_1\mid\text{discordant accepted})=256/305.$$

This is approximately 83.93% of the **retained discordant pairs**. At complete tag coverage the unconditional probabilities of success, error and concordance are respectively $256/565,49/565,260/565$. There is no decision revision. With independent equal coverage $\eta$, all three rates per preparation scale by $\eta^2$ and missing mass is $1-\eta^2$. Absolute production and detection rates are unsupplied.

**Exploratory three-reading result.** With the errors above, the two B bounds and positivity give ideal origin R probability at least 0.5203839 and offset probability at most 0.3602113. They imply independent double odds above 1.927 and conditional success above 65.83% without inputting either mixed amplitude. [events.py](events.py) checks all six key orders as well as incomplete and duplicate inputs. This is an inference rule under explicit information restrictions. There has been no autonomous hardware demonstration.

## Sharp attack on the denominator

Write a,b for unconditional R,D probabilities at the origin and c,d at the offset. Each sector can also have an unresolved outcome. For arbitrary dependence with those marginals,

$$\min(x-y)=\max[-\min(b,c),\ a+d-1].$$

Indeed $y\le\min(b,c)$ and $x-y\ge a+d-1$ by splitting the three-by-three table. For equality first fill $y=\min(b,c)$ and put $x=\max(0,a+d+y-1)$. Fill RR and DD diagonals as far as possible, then use the missing row and column. [Selection.sharp](Selection.lean) verifies every nonnegative entry and marginal in integer subunits. [Z3](queries.smt2) checks the real version. With both sectors fully tagged $x-y=p-q$ for the two R marginals. Correlation can change the conditional probability down to $320/433$ at the weak point while preserving the preferred orientation.

For equal marginal coverage $\eta$ and the stated **observed** weak tag ratios, $a=\eta\,64/113$ and $d=\eta\,4/5$. Guaranteed strict preference is equivalent to $\eta>565/772$, about 73.19%. Equality admits a tie. With half coverage the following table in units of 1/1130 has the same one-sector marginals as independent losses.

| Origin / offset | R | D | Missing |
|---|---:|---:|---:|
| R | 0 | 0 | 320 |
| D | 113 | 132 | 0 |
| Missing | 0 | 320 | 245 |

All 113 discordant records then disagree with the committed orientation. Coverage is an ensemble assumption, never an instruction to classify silence at a deadline. At zero retention the conditional probability is undefined. For the weaker three-reading bounds, equal species acceptance and marginal coverage above 86.20% suffice under arbitrary coupling. No such numerical threshold is universal across efficiencies or changes in the physical amplitudes. [Exact budget](events.csv) includes both independent and adversarial rows, concordance, missing mass and conditional scores.
