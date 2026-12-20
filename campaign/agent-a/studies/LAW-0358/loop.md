# The scalar two-body cut in the original model

[Design before scoring](loopplan.md) · [Arb calculation](loop.py) · [All amplitudes and rates](loop.log) · [Original potential](../LAW-0357/model.md)

**Independent extension after review #757.** I received the scalar truncation, the three derivative settings, the two κ values and the previous tree results. I used the original field potential with no exchanged heavy mediators. Its physical charged thresholds lie below the parent. Continuing a positive gapped exchange formula through this region would miss a complex amplitude.

|κ|Mixed derivative multiplier a|Tree mixed fraction|First order in quartic|Squared truncated amplitude|Largest open relative amplitude correction|
|---:|---:|---:|---:|---:|---:|
|.25|0|.447358|.437703|.437774|2.34%|
|.25|.5|.645560|.636554|.636548|2.35%|
|.25|1|.764038|.756928|.756888|2.35%|
|1.736601|0|.867300|.869414|.869173|7.73%|
|1.736601|.5|.936328|.939239|.938829|10.67%|
|1.736601|1|.963158|.965820|.965338|13.62%|

Each fraction conditions on primary charged two-body decays with perfect detection and both mixed charge orderings included. The heavy daughter is a narrow quasiparticle at this order, not an exactly stable final state. The [secondary test](../LAW-0357/secondary.log) gives a partial width-to-mass ratio near $2.74\times10^{-5}$ at the mirror. A total width including all interactions is unavailable.

## The local interaction and the observable

Use the 0357 kinetic matrix K and potential, supplied flat spacetime and $\hbar=c=1$. In the canonical mass basis $U^tKU=1$ choose signs so $u_i=U_{Ai}>0$, and set $T=U^tU$. For charged fields $\psi=(L,H)^t$ the retained quartic in the potential is
$$
 V_4=.1(\psi^\dagger T\psi)^2+c_4|u^t\psi|^4,\qquad
 c_4=q p_0(-1/135-2/2025).
$$
Let $F_{ij}$ be the potential vertex for $X\to i^+ j^-$, so the invariant decay amplitude has sign $-F_{ij}$. Set $G_{ij}=g u_i u_j$ with $g=-2q(29/21)/45$. Use the local insertion
$$
 P_{ij}(s)=G_{ij}+s D_{ij},\qquad
 D_{LH}=D_{HL}=aG_{LH}/4,\qquad D_{LL}=D_{HH}=0.
$$
For $s=q_{\rm ext}^2$, a term $-D_{LH}(\Box X)(L^*H+H^*L)$ in the potential gives this sign. A source with off-shell momentum must be specified physically. Here use the amputated parent insertion with a fixed coupling to the external probe. Changing field variables requires transforming that probe as well.

The cubic coefficients at zero are matched to G including the sign convention. Static shifts of two *nondegenerate* eigenvalues alone measure diagonal derivatives. They do not calibrate the off-diagonal coupling. Its value comes from a rank-one model assumption or another transition measurement. Fix physical charged masses, field basis and pole residues by renormalization. This takes independent data. Real-axis masses and unit external residues are used in a narrow-width expansion.

## Rescattering

The four ordered channels are LL, LH, HL and HH. Differentiate the potential once for each charged leg to obtain the matrix
$$
 V_{ij,mn}=.2(T_{ij}T_{nm}+T_{im}T_{nj})+4c_4 u_i u_j u_m u_n .
$$
There is no identical-particle factor for opposite charges. At linear order in P and first order in $V_4$, the scalar two-particle cut and its dispersive part give
$$
 \delta F_{ij}(s)=-\frac1{16\pi^2}\sum_{mn} V_{ij,mn}P_{mn}(s)B_{mn}(s),\qquad
 B_{mn}(s)=-\int_0^1 dx\log\frac{d(x)-s x(1-x)-i0}{d(x)},
$$
where $d(x)=(1-x)m_m^2+x m_n^2$. The two-body unitarity relation for amplitude $-F$ gives
$$
 \operatorname{Im}\delta F_{ij}=-\sum_{mn\ \mathrm{open}}
 \frac{V_{ij,mn}P_{mn}(s)}{16\pi}\,\beta_{mn}(s),\qquad
 \beta_{mn}(s)=\frac{\sqrt{[s-(m_m+m_n)^2][s-(m_m-m_n)^2]}}{s}.
$$
The product of scattering and decay amplitudes in this equation can have either sign. The cut of a three-point function need not have a positive spectral weight.

**Subtractions.** The scalar bubble has $B(0)=0$ and is once-subtracted. For $a=0$ the form factor at this order needs one subtraction if its high-frequency behavior is that of the retained loop. For $a\ne0$ the insertion grows linearly. We include P inside the loop, fix the independent polynomial slope D after subtracting each bubble at zero and assume no higher local polynomial. This is a two-subtraction prescription for a linearly growing vertex. The actual derivative at zero includes $-\sum V G B'(0)/(16\pi^2)$ in addition to D. Holding $F(0)$ alone cannot impose this derivative. At $a=1$ the mixed tree insertion doubles at $s=4$. The new operator is treated as a leading probe interaction, including its rescattering, rather than expanded in a small fractional shift.

Tadpoles and momentum-independent real contributions are absorbed into matching. For example a charged and X internal pair from an $X^2\psi^*\psi$ vertex and a cubic samples the fixed external charged invariant. No $s$-dependent term of this topology is added. The calculation omits the cubic triangle of order $g^3$, gauge and gravitational corrections, finite widths, higher loops, and any other derivative operator. A large derivative coefficient requires a separate bound on the next terms in the effective action before this can predict a real decay. The model with a retained dimension-five operator is a low-energy prescription.

## Cut evaluation and checks

At $s=4$ the dimensionless bubbles in LL, LH and HH order are
$$
 -4.816501+3.134817i,\qquad .760737+1.904415i,\qquad .607358 .
$$
HH affects the real part without opening an absorptive channel. The scalar loop has the same kinematics at the two κ values. Its couplings differ. At $a=0$ the imaginary parts $(\operatorname{Im} F_{LL},\operatorname{Im} F_{LH})$ are $(.0000960765,.0000168392)$ and $(.0004813102,.0007720898)$, respectively. The [log](loop.log) gives the real correction and the other settings.

For real roots $r_\pm$ in (0,1), factor the quadratic inside the logarithm. Its real log integral is $\log s+\sum_\pm[(1-r_\pm)\log(1-r_\pm)+r_\pm\log r_\pm-1]$ before subtracting the zero-momentum term. The cut contributes $+i\pi(r_+-r_-)$ to B. For conjugate roots integrate $\log(y^2+b^2)$ about the real part, with b the imaginary magnitude. Arb encloses the calculations twice at 160 and 240 bits. All compared entries overlap, with radii below $10^{-25}$ before display rounding. This bounds arithmetic only.

The independent floating-point check integrates
$$
 \operatorname{Re} B(s)=\mathrm{PV}\int_\tau^\infty \beta(t)\left[\frac1{t-s}-\frac1t\right]dt,\qquad \tau=(m_m+m_n)^2.
$$
Change variables to $y=\sqrt{1-\tau/t}$, remove the simple pole by subtracting its numerator value, and integrate that pole analytically. The imaginary part is independently computed from center-of-mass momentum. For all three masses of the pair system, test $s=4$ and both $\tau(1\pm10^{-8})$. All nine checks per κ agree within $10^{-8}$ absolute. No extrapolation exactly through the branch point is needed.

## Truncation and warning

For tree fraction $b=2p_{LH}P_{LH}^2/(p_{LL}P_{LL}^2+2p_{LH}P_{LH}^2)$, the quoted first-order result is
$$
 b+2b(1-b)\operatorname{Re}\left[\frac{\delta F_{LH}}{P_{LH}}-\frac{\delta F_{LL}}{P_{LL}}\right].
$$
The imaginary parts first enter the rate beyond linear order in the quartic. The square of the truncated amplitude includes some second-order terms and excludes the two-loop interference. It is only a sensitivity check. Its small difference from the first-order fraction is not an error bound.

The maximum absolute row sum of V divided by $16\pi$ bounds the magnitude of the real contact s-wave eigenvalues in these four charge-zero channels, since threshold weights are at most one. It is .01773 and .25865 for the two κ values, each below .5. This test omits other channels, pole exchange and running. Both derivative cases at the mirror **fail the .1 warning criterion** on the largest absolute relative open amplitude correction. Ratios can hide correlated corrections. Neither mirror failure is evidence of exact nonunitarity. A higher-order check and a bound on omitted operators are needed. No physical clock, rod, detector throughput or absolute scale follows from the cut calculation.
