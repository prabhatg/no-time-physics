# Independent physical attack on LAW-0158

**VERIFIED scope.** This internal reviewer received the question and LAW-0157 physical.md and routes.md before the LAW-0158 scores. The [forecast](forecast.md) preceded execution. [Python and Z3](audit.py) use [the nine LN entries](LN.csv) extracted from LAW-0157 dirac.csv, with the same polynomial bases. [Log](audit.log). No independent computation of the geometric couplings. Anomalies beyond the stated forecast and the neutralino example are exploratory.

## The residual symmetry must pass two different tests

**VERIFIED.** Work modulo n, write r for the θ charge, Q for the sum of the three complete family charges, H,K for Higgs charges. Use doubled fundamental indices for the instanton tests. A massive vectorlike pair with an invariant direct supersymmetric mass contributes zero modulo n, including each cross-pair of the proposed mechanism. With only the stated visible spectrum, the strict mixed SU(3) and SU(2) residues are

$$
A_3=4Q-6r,\quad A_2=4Q+H+K-10r.
$$

**VERIFIED.** Rank three for both undressed Yukawas requires a determinant monomial in each. Summing the permissions along those permutations gives $U=2Q+3H-6r=0$ and $D=2Q+3K-6r=0$. The integer identity

$$
6r=2A_3-3A_2+U+D
$$

implies that the order of the action on θ divides six under strict cancellation, even with family splitting. This applies to the unbroken subgroup with invariant Yukawas. It does not apply to the broken parent with charged Yukawa insertions, or to Green–Schwarz cancellation. For an ordinary symmetry strict cancellation gives $H+K=0$ and the quartic test below rules out complete protection.

**VERIFIED charge arithmetic.** Here the first pair has the common Higgs charge h and the second has charge $2-h$, with $r=1$. Both allow the two source vertices, off-diagonal masses only and all Yukawas while forbidding the three undressed quartics. Use $Y'=6Y$, $X=3(B-L)$, fermion charges $q-r$, and the gravitational sum including 13 visible gauginos and the gravitino. The U(1) columns are integer trace sums, before any level or global quotient analysis.

| n, matter, h | doubled A3,A2 | Y′², Y′X, X² mixed with R | partial gravitational |
|---|---|---|---|
| 4,1,0 | 6,2 | −36,0,0 | −12 |
| 3,0,2 | −6,−6 | −324,−144,−144 | −52 |

**REFUTED.** Strict non-Abelian cancellation for the proposed Z4R. The doubled residues agree at 2 mod 4, which leaves a Green–Schwarz route open. Z3R passes both strict tests but its displayed gravitational sum fails modulo 3. **UNRESOLVED.** Neither table establishes a discrete gauge symmetry. Hidden and neutral fermions, axion couplings, levels, global flux quantization, additional anomalies and the geometric action are absent. See [Lee et al., sections 2–3 and appendix A](https://arxiv.org/abs/1102.3595) for anomaly conventions and distinctions between cancellation mechanisms.

**VERIFIED all-orders obstruction.** Suppose the up and down entries have family charge sums a,b. Let x,y,m denote charges of actual holomorphic singlet monomials dressing these entries and a μ term. Then $a+H+x=b+K+y=H+K+m=2r$. Hence $a+b+x+y-m=2r$. A holomorphic dressing for the quartic is the product of the first two monomials times the μ monomial to power $n-1$. For any finite Abelian product use its exponent in place of n. All three monomials are separately neutral under the continuous gauge group when the bare entries and μ are. No negative power is needed. For complete family charges choose two distinct row labels i,k in up and down determinant matchings, with partner columns j,l. The same sum of four family charges works for $Q_i Q_j Q_k L_l$, $u_i u_k d_j e_l$ and $d_i d_k u_j N_l$. The repeated antisymmetric flavors can be distinct. Thus **REFUTED** absolute exclusion by these finite charges once all these couplings have holomorphic dressings with nonzero VEVs. Permission need not give a nonzero coefficient. A nonholomorphic μ mechanism or other exact selection rule needs its own test.

**VERIFIED for Z4R.** The same R=2, B−L neutral monomial permitting μ also permits the second diagonal mass and all three quartics at its first power. A VEV for N alone permits LH but cannot dress a B−L neutral quartic by itself, because every positive power carries B−L. An opposite-charge conjugate of R=1 changes this result. Their product supplies charge 2. The [queries](audit.py) allow arbitrary nonnegative integer exponents. See [Lee et al.](https://doi.org/10.1016/j.physletb.2010.10.038) for the related nonperturbative μ and proton-decay problem.

## Same masses and thresholds, different exchange

**VERIFIED.** For canonical fields and fixed $JT_1+K'\bar T_1+T^t M\bar T$, elimination gives $-K'(M^{-1})_{11}J$. Compare

$$
M_0/M_* = \begin{pmatrix}0&2\\3&0\end{pmatrix},\qquad
M_1/M_* = \tfrac15\begin{pmatrix}-8&6\\9&12\end{pmatrix}.
$$

**VERIFIED.** Both dimensionless matrices have determinant −6 and squared Frobenius norm 13, hence singular values 2 and 3. The inverse entry times $M_*$ is 0 versus −2/5. Independent kinetic basis changes transform the sources too and leave the contraction invariant. The rival changes the mass matrix at fixed sources, which requires allowing symmetry breaking. A discriminator is the diagonal entry of $(M^\dagger M)_{11}/M_*^2$ in the direction singled out by the second source. It is 9 versus 29/5. Thus the residue of that source at the lighter pole changes from zero to 16/25 of the total squared coupling.

**CONDITIONAL.** In a supersymmetric one-loop step approximation the triplets shift the inverse couplings by $(2/5,0,1)\ln[\Lambda^2/(6M_*^2)]/(2\pi)$ running down from $\Lambda>3M_*$ to below both poles, with SU(5) hypercharge normalization. Each pair contributes $2(3/5)3(1/3)^2$ to the first coefficient and two fundamental indices to the last. The threshold is identical. Yukawa-sensitive running beyond this approximation, operator normalization and hadronic rates are separate inputs. Neither physical masses nor this threshold determine the exchange. At fixed off-diagonal masses b,c, replacing only $(M_0)_{22}$ by δ gives $(M^{-1})_{11}=-δ/(bc)$ without changing the determinant, so protection is linearly sensitive even along a direction invisible to this threshold.

**REFUTED at the unchanged LAW-0157 witness.** The measured-in-the-ring nonzero QQQL cannot be removed by replacing the heavy basis with a two-pair parametrization having a zero source contraction and no other term. Adding a separately cancelling sector is a change of action. A new compactification with the same light ranks could still have a different exchange.

## B−L and a quantitative mixing test

**VERIFIED.** In the supersymmetric SM-preserving visible truncation with canonical kinetic terms, no FI term and only N charged among SM singlets, $D/g=\sum_i|n_i|^2$, where $n=\langle N\rangle$. At vanishing other charged fields the cubic F terms vanish, but D allows only zero. This does not exclude soft breaking. For a nonzero n from additional dynamics, $\epsilon=Y_\nu n$ in the charged Yukawa basis. In polynomial coordinates $\det Y_{LN}=-919168613702/1732756357331$. Positivity of the leading principal minors of $Y_{LN}^tY_{LN}-t^2 I$ brackets $0.289218<\sigma_{\min}\le0.289219$. Hence $\|\epsilon\|>0.289218 |c|\|n\|$ for nonzero c,n if $Y_\nu=c Y_{LN}$ in canonical bases. Unknown kinetic metrics preclude transferring this constant unconditionally.

**CONDITIONAL counterexample to interpreting ε as a measured neutrino mass.** In a real one-lepton reduction with bilinear vector $(\mu,\epsilon)$ the transverse VEV is $v_\perp=|\mu v_L-\epsilon v_d|/\sqrt{\mu^2+\epsilon^2}$. Changing soft alignment from $v_L=0$ to $v_L=v_d\epsilon/\mu$ sets this tree contribution to zero at fixed ε. It does not remove every observable of lepton violation. See [bilinear conventions, appendix A](https://arxiv.org/pdf/0802.2584) and [spontaneous breaking with gauged B−L](https://arxiv.org/abs/1401.7989).

**CONDITIONAL illustrative constraint.** Assume a two-state block with diagonal entries 0 and M and off-diagonal $g v_\perp/2$, negligible other neutrino mass contributions, and electron overlap effectively one for its light state. Its light absolute mass m satisfies $m(M+m)=g^2v_\perp^2/4$. The [KATRIN five-campaign measurement](https://doi.org/10.1126/science.adq9592) reports $m_\beta<0.45$ eV at 90% confidence. Set $M=\mu=1000$ GeV, $g=0.65$, $v_d=25$ GeV, $v_L=0$, with the induced vector entirely electron aligned. The comparison gives $|\epsilon|<0.082563$ GeV and, under the scalar normalization above, $|c|\|n\|<0.28547$ GeV. These rounded conditional ceilings neglect the tiny heavy-state admixture. This is a sensitivity example only. It assumes a decoupled remaining spectrum and does not fit oscillations, heavy neutral fermions or additional Dirac masses. **UNRESOLVED** A bound on this compactification.

**CONDITIONAL alternative.** Add B−L charges $\pm2$ with R=0, and a neutral driver S of R=2 in Z4R. In the specified superpotential $W=\kappa S(\Phi_+\Phi_- - v^2)+\lambda_{ij}\Phi_-N_iN_j/2$, the point $\Phi_+=\Phi_-=v$, all others zero satisfies F and D for canonical metrics. Matter parity survives. No power of the two VEVs permits LH, while NN receives a mass. R-neutral VEVs do not permit μ or the quartics. This branch costs new fields, couplings and a scale, and changes the neutrino sector. The required pair is absent in the stated visible massless spectrum. No geometric realization or full anomaly cancellation follows.

**UNRESOLVED next discriminator.** Require one vacuum with computed kinetic matrices, singlet VEVs, a μ mechanism, heavy source residues and the full exchange including contact terms. Check the first allowed R-breaking insertion against the actual couplings. A pole spectrum alone cannot validate proton protection.
