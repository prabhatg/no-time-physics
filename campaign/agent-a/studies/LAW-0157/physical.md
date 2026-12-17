# Independent physical audit

**VERIFIED scope.** I used LAW-0156's Wilson convention, action and field content. I received the proposed off-hypersurface rank defect and vanishing test before the new answer. I checked operator coverage, charge algebra, flavor logic and possible alternative actions. I did not recompute the geometric cups. The tests in [selection.py](selection.py) and [Coverage.lean](Coverage.lean) are independent of the monad code.

## A third channel

**VERIFIED.** Use chiral fields in order $Q,u^c,d^c,L,e^c,N^c,H_u,H_d$, suppressing the superscript below. Their charge rows are

| charge | Q | u | d | L | e | N | Hu | Hd |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $3B$ | 1 | −1 | −1 | 0 | 0 | 0 | 0 | 0 |
| $3(B-L)$ | 1 | −1 | −1 | −3 | 3 | 3 | 0 | 0 |
| $6Y$ | 1 | −4 | 2 | −3 | 6 | 0 | 3 | −3 |

**VERIFIED.** Through degree four in these fields, $|ΔB|=1$ and neutrality under the last two rows leave exactly QQQL, uude and **uddN**. See lowDegree and the independent Z3 enumeration. Extra neutral chiral fields cannot shorten these terms. With the vector five carrying $(t,t,t,h,h)$, the even exterior powers shifted by $-(3t+2h)/2$ give matter Wilson weights $(t,-t-h,h-t,0,h,-h)$ modulo three. The corresponding cohomology weights have opposite signs. The three operators pass all 48 ordered independent embeddings. Thus unbroken $B-L$ and matter parity permit each, including the channel with a light right-handed neutrino.

**VERIFIED.** For uddN use $dN$ and $du$ as the two sources, with common $d$ on rows. The antisymmetric color contraction selects the difference under swapping the two d flavors. For uude the same applies to u. For QQQL choose colors 1,2,3 and weak components ↑,↓,↑,↓. The third weak pairing is zero, leaving the difference of the first two after using the color permutation signs. A factorized exchange gives crossed minors. If ambient exactness fails, evaluate the two primitive terms on the hypersurface before drawing a conclusion. These gauge arguments do not fix the trace normalization.

## Identifiability and a constructive rival

**VERIFIED algebra.** A single triplet and antitriplet with charges $t,a$ and source charges $i,j$ admitting both vertices and a direct mass satisfy $i+t=j+a=t+a=w$ modulo the group order, where $w$ is the superpotential charge. Adding the first two permissions and subtracting the third gives $i+j=w$. This works for each cyclic factor including R charges. See singlePair and Z3 orders 2 through 100. Permission alone says nothing about the coefficient. This test considers direct invariant masses and couplings. Charged mass spurions require separate accounting.

**CONDITIONAL rival.** Keep the entire light quadratic and cubic action. Add two heavy vectorlike color pairs with superpotential
$$
W_H=J T_1+K\bar T_1 + b T_1\bar T_2+c T_2\bar T_1,\qquad bc\ne0.
$$
Here $J$ contains QQ, ue, dN and $K$ contains QL, ud with the appropriate contractions. Give all matter charge 1, both Higgs and the first pair charge 0, the second pair charge 2, and the superpotential charge 2 mod 4. This R selection permits both sources, the off-diagonal masses and all charged Yukawas. The second pair's equations force $T_1=\bar T_1=0$, so all three exchanges vanish. A direct mass for the second pair would generally restore exchange. **UNRESOLVED** Realization of the extra pair, symmetry, anomalies, high-scale thresholds and symmetry breaking in a specific compactification.

**CONDITIONAL opposite rival.** Without the extra R symmetry a local term
$$
(\lambda/\Lambda)\epsilon_{abc}(Q_1^a\cdot Q_1^b)(Q_2^c\cdot L_1)
$$
has zero derivatives through order three at the origin. It shifts the coefficient for $Q_1^{1↑} Q_1^{2↓} Q_2^{3↑} L_1^↓$ by $2\lambda/\Lambda$ with $\epsilon_{123}=1$ and $↑\cdot↓=1$. This is an independent ultraviolet coupling consistent with the stated low-energy charges. It changes the action and does not invalidate an exact coefficient within the classical calculation.

## Cost of the protection

**CONDITIONAL.** At rank three for the actual Dirac neutrino matrix, any nonzero right-handed sneutrino VEV $n$ induces a nonzero $L H_u$ bilinear vector $Y_ν n$ from this cubic. See forcedMix. With only the stated charged matter, only N can condense without breaking the Standard Model. In a supersymmetric visible vacuum with no FI term, no compensating charged sector and positive quadratic metric $K$, vanishing $D_{B-L}$ requires $n^{†} K n=0$, hence $n=0$ by definiteness. See dFlat. A viable mechanism for removing the extra gauge factor needs further input.

**UNRESOLVED physical rates.** A holomorphic tensor tests a local term at zero external momentum. The test has no causal propagation observable, detector clock, thermal state, pump, gravitational source or backreaction solution. An on-shell rate requires mass eigenstates, kinetic normalization, superpartner dressing, scale evolution, hadronic matching and available phase space, with recoil and conserved energy, momentum and charges in the full final state. Heavy gauge exchange can independently supply dimension-six terms. A zero in this test cannot establish proton stability.
