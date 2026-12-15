# Can the same particles induce all four couplings?

**REFUTED for observed matter.** The [#388 proposal](https://github.com/prabhatg/no-time-physics/pull/388) sets all bare inverse gauge couplings to zero. At its cutoff the one-loop Standard Model gives inverse couplings **41.1353, −19.0627, −42.1386** for hypercharge, weak and color. Neutral matter can adjust the Newton coefficient while leaving all three failures intact. **CONDITIONAL rival.** Charged matter can reverse both negative signs. Four fitted masses match all four targets below. The circuit supplies neither a field determinant nor any of these masses.

## One ledger

**INPUT.** Take Λ=M=2.435×10¹⁸ GeV, Z=91.1876 GeV and the [frozen](protocol.md) rounded comparison values 98.4, 29.6 and 8.5. This follows B's scale and Y convention, electric charge $T_3+Y$. These are tests of imported continuum coefficients, without a new fit to experimental data. Three SM generations without singlet neutrinos and one minimal Higgs are active from Z. Write $L=\log(Λ/Z)/(2π)=6.01980646$. In the [one-loop screening convention](https://doi.org/10.1093/ptep/ptab003)
$$
b_i=-11 C_A/3+2\sum_{\rm Weyl}T_i/3+\sum_{\rm complex}T_i/3,\qquad
\alpha_i^{-1}(Z)=b_i^{SM}L+\sum_j \Delta b_{ij}\log(Λ/m_j)/(2π).
$$
Use [indices](https://arxiv.org/abs/hep-th/0608088) $T=1/2,N$ for SU(N) fundamental and adjoint, and $Y^2$ for U(1), including spectator multiplicities. Thus $b^{SM}=(41/6,-19/6,-7)$. With all masses at Z, hypercharge requires $b_Y=16.34604046$. Negative inverse couplings indicate inconsistent boundary data. Screening requires at least 17 Dirac quark flavors or six sequential generations for weak with one Higgs.

For S real minimal scalars, F Weyl components, V=12 vectors, use [LAW-0173](../../LAW-0173/induction.md) and [LAW-0176](../../LAW-0176/gravity.md) including the supplied vector weight −4,
$$W=S+F-4V,\qquad 120c=S+3F+12V,\qquad720a=2S+11F+124V.$$
The gravity target is $M^2/Λ^2=W/(24π)=1$. These [curvature](https://arxiv.org/abs/hep-th/9308075) [coefficients](https://arxiv.org/abs/2309.08670) refer to the full free inventory in $(c C^2-a E_4)/(16π^2)$. Minimal scalars also contribute separately to $R^2$. W depends on the cutoff prescription. A local flat-space measurement cannot isolate a constant Euler coefficient.

**VERIFIED anomaly checks in this class.** SM left-handed charges $6Y=(1,-4,2,-3,6)$ cancel both mixed gauge anomalies, gravity–Y and cubic Y by [direct sums](test.py). Color has two fundamentals and two conjugates per generation. The four weak doublets per generation have no Witten anomaly. Additional Dirac pairs have opposite left-handed charges, scalars are nonchiral, and Y=0 adjoints are real with no perturbative cubic. The weak triplet has even $2T=4$. No chiral regulator on an order is inferred.

## Fully counted spectra

**VERIFIED exclusions.** Integer W misses $24π$. At 1% it must be 75 or 76. The 25 neutral chiral multiplets of LAW-0176 give 76 and retain the failed Y value. Write D(y) and P(y) for Dirac and complex scalar singlets of positive integer Y=y. Then $6b_Y=41+2\sum_y y^2(4D_y+P_y)$. Only 99 survives the 1% Y test, excluding the Dirac-only case. None meets 0.1%. For 99, Y inverse is **99.32680661**, high by .942%.

| Additions to SM | S | F | W | c | a |
|---|---:|---:|---:|---:|---:|
| D(1), D(2), P(3), 46 neutral scalars and 23 neutral Weyl |52|72|76|103/30|149/45|
| D(2), P(2), P(3), 44 neutral scalars and 25 neutral Weyl |52|72|76|103/30|149/45|

Both miss W by +.798%. Even c and a leave their charged content ambiguous. A spin-resolved charge-one production test separates them given accessible masses. At fixed W each neutral scalar exchanged for a Weyl adds 1/60 to c and 1/80 to a.

**VERIFIED stronger color obstruction.** With fundamental or conjugate triplets, one additional Weyl triplet costs 3 W and gives 1/3 screening. A complex scalar triplet costs 6 for 1/6. Weak multiplicity cancels in these ratios. Thus $\Delta b_3≤(W-1)/9$ even before anomaly constraints. At W≤76, color inverse is at most $4L/3=8.02641$, missing 8.5 even at 1%. Higher representations evade this bound.

## Fitted threshold attack

**CONDITIONAL.** Use one common mass for each row, with separate blocks for each force. For each charged block solve the logarithmic equation above. The last two columns vary that mass alone. All values are inverse couplings at Z.

| Added fields | Δb | Fitted mass, TeV | Fit | Half mass | Double mass |
|---|---:|---:|---:|---:|---:|
| Two D(2) |32/3|5.458|98.4|99.577|97.223|
| Seven weak adjoint Weyl |28/3|14.426|29.6|30.630|28.570|
| Five color adjoint Weyl |10|37.022|8.5|9.603|7.397|

All adjoints carry Y=0 and are singlets of the other simple factor. Deleting any row restores that force's failed SM value. Add ten neutral scalars, or ten neutral Weyl. For each additional component replace its Newton weight by $e^{-x}-xE_1(x)$ with $x=m^2/(4πΛ^2)$ from the proper-time filter. This decreases strictly since the derivative is $-E_1(x)$. The common neutral mass **0.3964968903 Λ** closes W to $24π$ for either choice. The full free inventories predict $(c,a)=(61/15,1363/360)$ or $(127/30,176/45)$ respectively. Below neutral thresholds that discriminator decouples. Testing it requires curvature response through the thresholds, with little ultraviolet range here.

**UNRESOLVED physically.** This fits four numbers with four independent masses. The gauge calculation keeps logarithms only, while W uses the stated heat regulator. Finite matching, thresholds of observed matter and higher loops are omitted. In particular zero inverse coupling is strong coupling at Λ. The witness rebuts a general sign exclusion, without establishing controlled induction, acceptable relic abundances, confinement or nuclear scales. There is no mass or duration measurement in the primary order that sets these continuum scales.

**VERIFIED replay.** Internal independent review with B's proposal, code and LAW-0176 conventions available. Run `bash replay.sh` with parent dependencies. [Recorded outputs](test.log) include six Z3 integer exclusions using Arb enclosures, two controlled witnesses, and threshold checks with 60 and 45 digit arithmetic. No unknowns. [Lean](Ledger.lean) checks six algebraic steps including color budget, screening signs and anomaly cancellation of a Dirac pair. The initial simplifier left opposite terms in the pair proof, discharged by omega. These checks do not formalize field induction.
