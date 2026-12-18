# Level ordering beyond the first matrix element

[Forecast](forecast.md) · [Follow-up](split-plan.md) · [Leakage](leakage.py) · [Neutral bounds](neutral.py) · [Ring](ring.py) · [Transfer proof](positive.md)

The one-layer Hamiltonian is the one in the transfer proof. Energies below use t=2 and $u=g/t$. Remove only the exactly free A(0). The periods for V=2,4,8 are two along d=1,2,3 axes and one elsewhere. The first derivative of the projected determinant is $a=V(1/\sqrt V)^{32}=V^{-15}$. Every creation must hit the B zero orbital to survive projection. This is an amplitude at zero coupling. The [rational bounds](neutral.log) include virtual excitations at nonzero coupling.

| V | u | First gap/t, outward | Character |
|---|---|---|---|
| 2 | .25 | [8.3902,8.5991] × 10⁻⁶ | charged |
| 2 | 1 | [3.7586,5.2439] × 10⁻⁵ | charged |
| 4 | .25 | [4.6550,4.7959] × 10⁻¹⁰ | neutral |
| 4 | 1 | [1.8547,6.2882] × 10⁻⁹ | neutral |
| 8 | .25 | [1.4174,103.734] × 10⁻¹⁴ | neutral |
| 8 | 1 | [5.3251,55354] × 10⁻¹⁴ | neutral |

## Exact free resolvents

Use $T=QK^{-1}Q$, $L_r=\langle WTW\rangle_r$, $M_r=\langle WT^2W\rangle_r$ for a reference with r occupied zero components. Creation and annihilation reach disjoint sets in Q. Different initial zero strings are distinguished by the final zero occupations and excitation labels. Both second-order matrices are diagonal, including the two endpoints. For a pair of sites differing along j axes the nonzero free contraction has numerator $w-1$, $w=(1+y)^{d-j}(1-y)^j$, by summing all nonzero Fourier characters with free weight $y^K$. Adding the zero orbital contributes 2, all in units $1/(2V)$. Thus sum
$$\frac{V}{(2V)^{32}}\sum_j {d\choose j}\left[(w-1)^r(w+1)^{32-r}+(w-1)^{32-r}(w+1)^r\right].$$
Discard the constant and divide coefficients of degree k by k or $k^2$ respectively before summing. The [enumeration](leakage.log) verifies strict decrease through 16. The second-order shifts are $-u^2 L_r$. At V=8, $L_0-L_1$ is about $4.41\times10^{-10}$, over ten thousand times a.

For each local empty/full sum of projectors $P_x$, bound $\|P_x T P_x\|$ as in the [two-site compression](../LAW-0299/two.md). Each of 32 components has defect probability at least $(V-1)/(2V)$ in this compression because the zero orbital contributes $1/V$ and the filled sea $(V-1)/(2V)$. The diagonal bound b is the binomial mean of $1/\max(1,j)$ at this defect probability. The off-diagonal block of $y^{K_i}$ between orthogonal sectors has norm at most 1/2 by subtracting a scalar, and derivative at most $dV$ from the maximal one-component energy. Integrating the product after subtraction at zero gives $D=V(b+32dV/2^{31})$. Therefore $B=T^{1/2}WT^{1/2}$ satisfies $\|B\|\le D$ and $\|T^{1/2}W\|^2\le VD$ by Cauchy on the site sum, using $W_x^2=P_x$. Set $m=1-uD>0$.

## Controlling the rest

In each reference sector complete the square in Q at energy zero. With $z=T^{1/2}Wp$, the subtraction from the P energy is $u^2\langle z,(1-uB)^{-1}z\rangle$. Here $\|z\|^2=L_r$ and $\|Bz\|^2\le VD M_r$. In a mixed sector all odd B moments vanish by the net change of occupation. The subtraction is at most $u^2(L_r+u^2VD M_r/(1-u^2D^2))$. The trial $p+uTWp$ gives energy $-u^2L_r/(1+u^2 M_r)$. On two sites use this trial against the original lower bound with $r\ge2$ and the odd endpoint. The improved upper gap is in [ring.log](ring.log).

At the endpoints the cubic term connects empty to full. Of three successive vertices only two creations and one annihilation contribute in that direction. For a single species one creation supplies the external zero leg $1/\sqrt V$. Contract the other two across one or both transfer intervals X,Y. For creation, annihilation, creation the external leg can come from either end, with the zero-orbital contraction included once. In units $1/(2V)$ the coefficientwise absolute majorant is $(1+X)^d+(1+Y)^d$. For two creations followed by annihilation, the internal line is a nonzero particle across Y or XY, giving $(1+Y)^d+(1+XY)^d-2$. The third order of the operators interchanges intervals and uses holes. Taking powers 32, summing $V^3$ site triples, dropping zero powers in either interval and dividing by both exponents bounds the absolute cubic coefficient J. The script uses Kronecker substitution with radix $32d+1$. There is no carry. For the neutral symmetric and antisymmetric trials this gives
$$E_{\pm}\le \frac{\pm ua-u^2L_0+u^3J}{1+u^2 M_0},\qquad
E_{\rm ground}\ge-ua-u^2(L_0+uJ+u^2VD M_0/m).$$
The last remainder sums a geometric bound. All lower bounds used here are negative so replacing the squared P weight by one is conservative. The [positive transfer](positive.md) separates the neutral levels. Each has at most one eigenvalue below m in its symmetry sector. At V=8,u=1 the individual gap intervals overlap. Using the same energy origin, the odd upper energy is below $-1.9234\times10^{-9}$ and every mixed energy exceeds $-1.7466\times10^{-9}$. This resolves their order. The solver found that dropping the shared ground energy loses this inference.

The extended occupation $2d_i^\dagger d_i-1$ swaps the two neutral reference rays, preserves P and is unitary. With Q probabilities bounded by ε from the transfer proof its matrix element has magnitude at least $1-3\epsilon$. Squared strength exceeds .99999 for the four neutral cases. This operator is spatially extended. Replacing each cap projector by a rotation changes the energy by at most $uV|\sin\theta|$ per level. The small-angle guarantee in the log concerns half the gap, without an ordering claim for the rotated lines.

## Dispersing ring

At period three choose the spin quantization axis along the ring. The nonzero energies in these units are $\sqrt3/2>.866=\delta$. Opposite spin hopping matrices are conjugate, giving 16 conjugate pairs in each powered endpoint transfer. Absolute values and weighted AM–GM still bound mixed transfers. Particle-hole exchanges endpoints by exchanging spins with opposite signs on A and B (or use inversion and the spin antisymmetric tensor). The diagonal one-species nonzero sea contraction is 1/3. Between distinct sites it has squared magnitude $1/36+1/48=7/144<1/16$, from the opposite projections $(1\pm1/2)/2$ at the two nonzero momenta. Use 1/4 there. Summing over excitation number n, at least r components must excite in creation. This gives the row sum in [ring.py](ring.py) with denominator $n\delta$ and the complementary count for holes. The same defect estimate uses $K/\sqrt{3/4}$ and maximal component excitation count four. In the transfer proof replace m as an energy by $\delta m$ and the reference leakage probability by $u^2L_r/[\delta(m-ua/\delta)^2]$. At unit coupling both lines lie above $6.9239\times10^{-8}$ and the first gap is at most $8.94021\times10^{-7}$ in t units. Ordering here is unresolved.

## Equal quartet mixing

Take the [parent rotated state](../LAW-0299/volume.md) at angle π/4. Its components are the vacuum, normalized quartet, dual quartet and filled state with amplitudes 1/2. Project each B leg onto the zero orbital plus a half-occupied Gaussian sea. Each distinct Majorana monomial of degree j contracts to $V^{-j/2}$ times its zero-mode copy by Wick contraction in the tracial environment. Equivalently each diagonal occupation bit is retained with probability $p=(1+1/V)/2$, flipped with probability $q=1-p$, and off-diagonal legs cost $1/\sqrt V$ with fermionic ordering retained. This specifies the entire projected operator. For the projector difference relative to the fixed odd endpoint, the empty-to-normalized-quartet element and vacuum diagonal after summing sites are
$$\frac{p^{28}+q^{28}}{4V},\qquad
\frac V4(p^4q^{28}+p^{28}q^4-p^{32}-q^{32}).$$
The two quartet terms add by the exterior dual sign. The Hamiltonian carries an overall minus sign. Multiplying by V gives limits $2^{-29}$ and $-112/2^{32}$ respectively. [Exact checks](quartet.log) show why dropping the number-conserving part is unsafe. Neither entry alone is the gap.
