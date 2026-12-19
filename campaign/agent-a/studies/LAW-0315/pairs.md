# What can no-pair selection explain?

## A finite scattering model

Use a Poisson host with $u=t+x,v=t-x$ and physical area $du\,dv/2$. Rows are earlier than columns in this section. Fundamental transport $T=C_U$ moves first along u then along v on every strict relation. Cross rays at $u_i\le u_k<u_j$ with $v_k<v_i$. Each activated ray carries a fair signed center phase $2\pi/3$. On reversal take the inverse. External rectangles have two timelike sides and spatial closures. Their center phases count total signed winding. Probes carry no marks.

Set $c=-m^2/(2\rho)$ and $G_U=(I-cT)^{-1}T$. With scalar flat sum $G_1$, choose
$$
\Delta_{ij}=(G_U)_{ij}-(G_1)_{ij}T_{ij},\qquad
Z=(m^2/\rho)(\Delta-\Delta^\dagger).
$$
The subtraction, route and prefactor are assumptions. B's $H=G_U-G_U^\dagger$ gives a link-dependent positive determinant, but even on one flat two-site relation $\det(I+H^\dagger H)=4$ per color. The subtraction gives no pairs on pure gauge. Both objects transform by block conjugation.

**Exact finite prescription.** Supply particle and hole modes at each event and color. Fill the lower modes. Evolve the occupied columns to the normalized graph
$$
\binom{Z}{I}(I+Z^\dagger Z)^{-1/2}.
$$
The complement has block column $(I,-Z^\dagger)$ stacked vertically, right multiplied by $(I+ZZ^\dagger)^{-1/2}$. Together they form a unitary with a fermionic exterior lift. The overlap of the evolved sea with the original sea is the determinant of the lower block. For squared singular values $x_i$ the independent rotations give
$$
P_0=\prod_i(1+x_i)^{-1},\qquad
\mathbb E N_\mathrm{pair}=\sum_i x_i/(1+x_i).
$$
This global in/out splitting is supplied. No local Dirac Hamiltonian or positive-frequency split was derived. Thin center fields give three identical copies. The homogeneous control uses scalar phase $-Fv_i(u_j-u_i)/2$ for $F=|qE|$. Conditioning on survival discards the very histories producing pairs. It does not implement inclusive gauge dynamics.

**Lean** proves equal-history normalization, left and right unitary invariance, the determinant lower bound for all finite rectangular complex H and strict triangular determinant one in [Vacuum.lean](Vacuum.lean). Z3 tests finite polynomials including triangular sizes 2–5. The Fock lift is analytical.

### A wrong mass limit

Take v ranks $(0,2,1,3)$ sorted by u. Activate only the third site's ray. The indirect path via site two sees it, so only $\Delta_{14}=c(\omega-1)$ survives with $\omega=e^{\pm2\pi i/3}$. Thus $P_0=(1+3(m^2/\rho)^2 c^2)^{-6}$. For one candidate mark of probability 0.1 the conditioned triplet is $(9-P_0/2)/(9+P_0)$. At $\rho=m=1$ the marked probability is 4096/117649 and the conditioned loop is 0.994220 versus 0.85 initially. Through three sites no single mark enters a relative staircase with these endpoint conventions. Enumeration and rational checks are in [occupation.log](occupation.log). At fixed density this example makes heavier particles more likely to appear. At zero mass Z vanishes for every field. Both limits conflict with the intended mechanism.

## Rates

Area 8, 512 independent hosts per cell, densities 2,4,8, null boosts 1,4,16. Total counts span 5–32, 16–49, 41–85 at these densities. Set $m=1,f=0.1,\sigma=0.15\rho$. Taking F equal to the tension is a test assumption. The infinite uniform 1+1 Dirac benchmark uses crossing density $F/(2\pi)$ and mode probability $p=e^{-\pi m^2/F}$. Compare $w=-F\log(1-p)/(2\pi)$ and $\Gamma=Fp/(2\pi)$. See [Cohen and McGady](https://arxiv.org/abs/0807.1117) on vacuum decay versus pair production. A finite box of duration one with an invented splitting cannot test QED itself.

Rest means per color per supplied physical area ± one SE. The last two columns use random vortex fields with no uniform-field interpretation.

| ρ | Dirac w | Uniform w | Dirac Γ | Uniform Γ | Vortex w | Vortex Γ |
|---|---:|---:|---:|---:|---:|---:|
|2|1.3522e−6|(4.304 ± 0.443)e−6|1.3521e−6|(4.303 ± 0.443)e−6|(2.639 ± 1.069)e−4|(2.524 ± 1.017)e−4|
|4|5.0953e−4|(1.011 ± 0.058)e−5|5.0817e−4|(1.011 ± 0.058)e−5|(2.923 ± 0.492)e−4|(2.898 ± 0.486)e−4|
|8|0.014467|(3.093 ± 0.101)e−5|0.013932|(3.093 ± 0.101)e−5|(3.341 ± 0.257)e−4|(3.335 ± 0.256)e−4|

The inclusive means are exploratory. [rates.log](rates.log) gives both $-\log\mathbb E[P_{0,\mathrm{one\ color}}]/8$ and the tabulated $\mathbb E[-\log P_{0,\mathrm{one\ color}}]/8$. Divide area rates by ρ for rates per expected event.

## Conditioned string test

At N enclosed sites the unweighted triplet and sextet mean is $0.85^N$. The octet stays one. For each thin configuration the other two normalized real traces coincide, $W\in\{1,-1/2\}$. The raw estimate pools orders and marks as $\overline{P_0 W}/\overline{P_0}$. Also subtract $\bar W-\exp(-\sigma RT)$ as a control variate, preserving the reweighting correction. Both estimates and paired influence SE are logged. Effective sample size exceeds 510 of 512. The ratio has possible finite-sample bias. All 306 independent-lab contrasts passed $6\sqrt{SE_b^2+SE_1^2}+10^{-8}$, largest standardized difference 2.701. Probes share hosts. This gives no empirical bound on Lorentz violation.

The candidate crossing $2M/\sigma$ assumes $M=m=1$. It is 6.667, 3.333, 1.667, or 13.333 expected events at unit duration. These are fixed targets. **No breaking count was resolved** for triplet or sextet. The octet has no string to break. Of 135 control-variate means, 81 miss the proposed cap by the stated diagnostic and none miss the unbroken line. At R=8 the rest slopes $-\Delta\log\langle W\rangle/\Delta T$ from 0.25 to 0.5 are 2.390 ± 0.024, 4.821 ± 0.041 and 9.377 ± 0.184, versus 2.4, 4.8 and 9.6 for an unbroken signal and 2 for the cap. T=0.5 counts range over 0–16, 6–28 and 16–49. Paired errors use the same hosts for both heights. Slopes with either mean below six SE remain unresolved. Positive disorder means on finite timelike rectangles do not establish a static spectral energy or exclude a later crossover.

### Necessary rejection probability

**Exploratory after scoring, Lean inequality.** With survival probability p write the original mean $w=p a+(1-p)b$ for accepted and rejected means. Since both lie in $[-1/2,1]$,
$$
|a-w|\le\frac32(1-p).
$$
Changing the selection rule preserves this bound for the same observable. Applying it within each host and averaging gives the same bound for separately normalized marks on fixed orders. At R=8 and T=0.5 the cap needs rejection of at least 4.446%, 18.477% and 23.977%. Actual pooled estimates are 0.510%, 0.746% and 0.805%.

For independent bounded losses $1-P_0$, at each density 1,536 draws give means below 0.01. If the true mean is at least 0.03 the probability of this event is bounded by $\exp[-1536 D_{\rm Bern}(0.01\Vert0.03)]$ using the convex exponential chord. The three-cell union bound is $2.13\times10^{-6}$ by Arb. This post hoc calculation assumes independent simulated draws. [capacity.py](capacity.py) checks stored losses with rounding margin, without certifying floating kernels.

## Two side tests

**Route dependence.** For the [lower return](../LAW-0314/color.md) the mean is $\,{}_1F_1(a;1;-\sigma A)$ with $a=m^2/(2\sigma)$ and $A=\tau^2/2$. With upper return the area changes from S to $A-S$ and the selected chain vertices themselves now count. Each k-chain gains $h^k$, $h=1-3f/2$. In the convergent lower series replace $\sigma$ by $-\sigma$, $m^2$ by $h m^2$ and multiply by $e^{-\sigma A}$. The result is $e^{-\sigma A}{}_1F_1(-ha;1;\sigma A)$. Both closed traces are gauge invariant. For 4,096 paired orders at $\rho=8,\tau=2$, expected count 16, lower and upper give 0.49862 ± 0.00424 and −0.03789 ± 0.00679. Difference 0.53651 ± 0.00881 versus analytical 0.53358. The gamma mixture is route specific.

**Induced action.** Write the amplitude as $\exp(iS_{\rm eff})$. The chosen graph overlap is real positive. Its real action coefficient of $F^2$ is zero by convention. Multiplication by $\exp(i\kappa\sum (F_i/\rho)^2)$ gives any coefficient with identical persistence. Damping cannot identify charge renormalization. The coefficient of $F^2$ in $-\log P_0$ per color is $\|Z'(0)\|_F^2$. With $L=(I-cC)^{-1}$ use $G'=LT'L$ and subtract the differentiated direct term. At rest this coefficient per area is $(4.783\pm0.492,2.812\pm0.160,2.158\pm0.071)\times10^{-5}$ in density order. Multiply by ρ for the coefficient per expected event in $(F/\rho)^2$. On finite orders this analytic weak-field power law, already nonzero on a triangle of nonzero flux, differs from the nonperturbative uniform Dirac rate. Long-time and weak-field limits need not commute.
