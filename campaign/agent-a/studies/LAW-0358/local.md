# A local contact defeats the two-momentum prediction

[Design](localplan.md) · [Independent canonical model](local.py) · [Reproducible scores](local.log) · [Earlier decay convention](../LAW-0357/model.md)

**Physical audit.** The complete matrices at 0 and −4, the neutral parent propagator and all five neutral masses can be identical in two stable classical scalar theories. Their mixed charge fractions are **33.3604% and 35.2433%**. The second exceeds even a conservative upper bound of 33.4019% under the pure-exchange premise. The additional interaction uses only local cubic and quartic couplings. An extra spacelike reading restores a bound for the entire constant-contact class.

## What is measured

I received the transfer hypothesis, the pole window [4,8], the two matrix calibration points and the target $s=4$. The numerical example was designed independently, with the two charged masses from the earlier κ=.25 example and a new four-row coupling matrix. Its fractions apply to this example only. All calculations use supplied 3+1 flat spacetime, signature +−−−, invariant momentum transfer $s=q^2$, canonical fields and numerical mass units with $c=\hbar=1$. The calibrated quantity is the real tree-level amputated kernel acting on specified sources, with the common stabilizer accounted for. It is assumed accessible including diagonal, off-diagonal and relative-sign data. A full scattering experiment would also need to separate different contractions, parent exchange and external leg effects.

Use a neutral field X, four real mediators $\chi_i$, and light and heavy complex particles L and H with the same conserved charge. Let $M=\mathrm{diag}(m_i)$, $n=|L|^2+|H|^2$, and $J=(X,|L|^2,L^*H+H^*L,|H|^2)^t$. The potential with canonical kinetic terms is
$$
 U=\tfrac12 b X^2+\tfrac12\chi^tM^2\chi-\chi^t M VJ
 -\tfrac12 J^t FJ +m_L^2|L|^2+m_H^2|H|^2+.1n^2.
$$
V's X column has mass dimension one. Its other entries are dimensionless. The real symmetric contact F has entries of the corresponding product dimensions. The common charge symmetry may be gauged at weak coupling. Neglect radiation, loops and finite daughter widths, and condition on primary charged two-body products. There is no claim of an all-orders ultraviolet completion.

Eliminating the mediators gives
$$
 T(s)=F+C_V(s),\qquad C_V(s)=V^t\,\mathrm{diag}\left[\frac{m_i^2}{m_i^2-s}\right] V .
$$
Start with $F=0$ and choose $b=4+[C_V(4)]_{00}$. Label the X channel 0. The X inverse propagator is $s-b+T_{00}(s)$. In addition to the exchanged masses in the [design](localplan.md), diagonalize the full physical mass matrix to check both ends of the assumed window.

## The obstruction

Set $G=\mathrm{diag}[4/(m_i^2+4)]$ and $x=V_{:0}$. Take an orthogonal Q which fixes $G^{1/2}x$. On the first two components reflect across this vector's two-component projection and use the identity on the others. Replace the couplings and contact by
$$
 W=G^{-1/2} Q G^{1/2} V,\qquad F'=V^tV-W^tW .
$$
Then $W_{:0}=x$, $W^t G W=V^t G V$. The new matrix agrees at zero by definition and at −4 since the difference between the readings is precisely the weighted Gram matrix. The X self-energy agrees at **all** s because its entire column of mediator couplings stays fixed and $F'_{00}=0$. The transformation is not an orthogonal relabelling of equal-mass fields. The exchange residues remain positive semidefinite in both theories. The arbitrary local part of a kernel is not governed by that positivity.

Completing the mediator squares leaves the same effective static potential in both examples. With $A=T(0)$ and indices d the three daughter channels, complete the X square next. It suffices that $b>A_{00}$ and
$$
 .1>\tfrac34\lambda_{\max}\left[A_{dd}+A_{d0}A_{0d}/(b-A_{00})\right].
$$
Indeed $\|J_d\|^2\le 3n^2/2$. Here $b-A_{00}=4.008568$ and the required lower bound on the quartic is .002638. Positive kinetic terms, a bounded potential, local interactions and a common principal cone are retained. The construction does not rely on a higher-time-derivative ghost. These tests establish classical stability and positive tree pole norms. They do not check a quantum optical theorem beyond the order computed.

## The physical parent

For the light neutral pole at 4 the X overlap is $\sqrt Z$, where
$$
 Z^{-1}=1+\sum_i\frac{m_i^2x_i^2}{(m_i^2-4)^2}.
$$
Its mediator components are $\sqrt Z\,m_i x_i/(m_i^2-4)$. Projecting the bare vertices onto the normalized state gives $g_j=\sqrt Z\,T_{0j}(4)$. This is checked against direct diagonalization. The contact term contributes to the decay even after projection. No common wavefunction factor can remove a change in channel ratio. For light and mixed outgoing momenta $p_l,p_m$,
$$
 B=\frac{2p_m g_{LH}^2}{p_l g_{LL}^2+2p_m g_{LH}^2}.
$$

|Quantity|Pure|Reflected with contact|
|---|---:|---:|
|Largest matrix mismatch at −4|0|3.47 × 10⁻¹⁸|
|Largest mismatch at 0 if the contact is dropped|0|.00531337|
|Largest matched-model difference at −2|0|.0000178183|
|Z|.997197432|.997197432|
|Physical LL, LH couplings|.00991028, .00636130|.00985474, .00659556|
|Sum of open two-body widths|1.46286 × 10⁻⁶|1.48857 × 10⁻⁶|
|B|.33360447|.35243336|

Both neutral mass lists are 2, 4.01248, 4.01647, 7.99375 and 7.99435. The worked reflection is a discrete alternative with contact fixed by matching. Allowing unconstrained contact data introduces additional parameters. Agreement is at the specified transfers only. It does not preserve the high-energy behavior or every physical scattering experiment.

## Verifying the exclusion and repairing it

With $A=T(0)$ and $B_-=T(-4)$, first suppose there is no unknown contact. For $u=m^2/(m^2+4)$ the multiplier at 4 is $f(u)=u/(2u-1)$. It is convex on $[.8,16/17]$. An upper bound U is the linear secant, applying its constant coefficient to A and its slope to $B_-$. A lower bound is
$$
 L_*=\tfrac12[A+A(2B_--A)^{-1}A].
$$
To see this, take the Gram matrix of two sets of columns with respective row factors $\sqrt{2u-1}$ and $1/\sqrt{2u-1}$. Its blocks are $2B_--A,A,2T(4)-A$. The Schur complement gives the result. The matrices inverted here are positive definite. For $0\preceq E=T(4)-L_*\preceq U-L_*=D$, each error obeys $|E_{0j}|\le\sqrt{D_{00}D_{jj}}$. The resulting positive amplitude intervals imply **[.33319099,.33401828]** for the fraction. This is a conservative numerical evaluation of an analytic inequality. Entries and printed endpoints are floating-point estimates.

**Exploratory after the planned attack.** Add the −2 measurement. The divided difference
$$
 S(s)=[T(s)-T(0)]/s=V^t\mathrm{diag}[(m_i^2-s)^{-1}] V
$$
eliminates every constant F. Use $P=S(-2)$ and $R=S(-4)$. Relative to P, the multiplier at −4 is $u=(m^2+2)/(m^2+4)$ in $[.9,33/34]$, while at 4 it is $u/(4u-3)$. The same Gram proof with factors $\sqrt{4u-3}$ and its reciprocal gives the new lower bound for $T(4)$,
$$
 L'=T(0)+P+3P(4R-3P)^{-1}P .
$$
The upper bound is $T(0)$ plus four times the new secant evaluated on P and R. The resulting intervals **[.33348016,.33372881]** and **[.35228161,.35258514]** are disjoint. The third reading must resolve a small difference at −2. The intervals assume exact calibration and contain no prediction of detector power.

More generally a divided difference of order k of $m^2/(m^2-s)$ at distinct nodes $s_0,\dots,s_k$ is $m^2/\prod_j(m^2-s_j)$, positive below threshold. It removes a polynomial of degree less than k. Each higher assumed subtraction order requires more data and makes precision important. A polynomial vanishing at every finite calibration point can always change the target if its degree is unrestricted. Such a polynomial alone does not certify a stable microscopic realization. The explicit failure above already occurs at degree zero.
