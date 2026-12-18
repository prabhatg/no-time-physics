# How much of a quantum record reaches a laboratory?

[Forecast](forecast.md) · [Finite protocol](probes.md) · [Orders](run.py) · [32 trials](run.log) · [8 larger trials](big.log) · [Fits](fits.log) · [Rivals](transfer.log)

## One fixed rule and an operational parameter

Use LAW-0302's 3+1 scalar rule at $r=\ell_k/\ell=4$, units c_light=ℏ=1. On a finite order, X is strictly retarded with weights 3,−4,0 for zero, one and more interior points respectively, divided by $2\pi\sqrt6\,r^2$. Set $D=\sqrt6/4,\ c=\sqrt6/(2\pi)$, $U=.3440434108371$ in numerical runs. Let

$$G=DI+X+c\log(I+UX),\quad K=G^{-1},\quad J=r^2(G-G^T),\quad W=(iJ)_+,\quad V=\Re W=|J|/2.$$

The logarithm terminates by nilpotence. W is the finite Sorkin–Johnston (SJ) prescription for a real Gaussian field. See [Johnston](https://arxiv.org/abs/1010.5514) and [the campaign conventions](../LAW-0304/state.md). It uses the entire host order. $W-W^T=iJ$ and V is symmetric. Null directions are quotiented, never counted as messages.

Apply one Weyl displacement of sign ± to the initial state with real source f and equal priors. Its sign convention gives mean ±Jf, covariance V. The resource is $a=f^TVf$, a dimensionless coherent amplitude squared. A restricted laboratory reads all Weyl operators with real coefficient in a subspace B. Denote its displacement by d and its covariance by $V_B$. Define the **accessible fraction**

$$\eta=\frac{d^TV_B^+d}{4a},\qquad d=(Jf)_B.$$

Here + in the superscript is the Moore–Penrose inverse. We assume a>0. The Gaussian likelihood of one linear reading is maximally separated for coefficients $V_B^+d$ by Cauchy–Schwarz. The exact best linear error is $\Phi(-2\sqrt{\eta a})$. The following bound applies even if the apparatus performs a general quantum measurement:

$$\frac{1-\sqrt{1-e^{-4\eta a}}}{2}\le P_{\rm opt}(B)\le \Phi(-2\sqrt{\eta a}).$$

**Derivation.** On the active support let $O=J|J|^+$, a commuting orthogonal complex structure. Write $x=OV^{1/2}f$. The displacement of a local observable g is $2\langle V^{1/2}g,x\rangle$. Let z be the projection of x onto $V^{1/2}B$. Then $\|z\|^2=d^TV_B^+d/4$ by the Gram pseudoinverse identity. Thus $0\le\eta\le1$. Replace x by z and invert on the active support. This gives another global source, used only as a mathematical purification, of cost ηa. Both signs have identical local Gaussian characteristic functions to the original signs. The modified global pure states have overlap modulus $e^{-2\eta a}$ from the Weyl expectation at twice the source. Diagonalizing the difference of two pure projectors gives the lower bound by restriction of measurements. This proves necessity and sufficiency of **ηa tending to infinity** for this one-use binary Gaussian protocol, including singular local algebras. [Lean](Readout.lean) checks projection minimality, Cauchy–Schwarz, saturation and scalar consequences. The Gaussian representation argument is analytical.

For error at most $S^{-p}$ at size S, necessarily $\eta a\ge(p\log S-\log 4)/4$. Taking $\eta a\ge(p/2)\log S$ suffices by the Gaussian tail bound. Fixed a never gives vanishing error. A fixed gap ω₀ in an additional oscillator Hamiltonian would imply a work cost ≥ℏω₀a. In a gapless band with ω of order 1/L, a logarithmic occupation cost need not imply increasing energy. No Hamiltonian, backreaction, clock phase or free source is derived here.

## The positive result needs information from the future

Partition all sites into a past prefix P and its complement F. The subspace of past-supported vectors killed by J is also killed by O. On its orthogonal complement in P the compression $O_{PP}$ is real skew. If the remaining dimension is odd, it has a nonzero null vector f there. Hence g=Of is wholly in F, is active, has variance a and response $g^TJf=2a$. **η=1** for this source. The condition is odd active past rank, not odd raw population. With the centered polar construction one obtains complete linear efficiency, not zero error. Computing O requires future links.

A causal challenge uses the same past x→y with isolated z and one future event d above z. In one host d also lies above x. The two lower-to-upper incidence matrices are I and $((1,0),(1,1))$ with columns x,z and rows y,d. All comparable pairs are covers. With the same past source components X,Y,Z the efficiencies for d alone are

$$\eta_0=\frac{Z^2}{X^2+Y^2+Z^2},\qquad
\eta_1=\frac{5(X+Z)^2}{3(3X^2+2XZ+2Z^2+2Y^2)}.$$

No common nonzero source saturates both. [Z3](gates.log) brackets the best worst-case fraction in **[.9568,.9569)**. X=.2123, Y=0, Z=1 works at the lower end. Each host separately reaches one. This minimax bracket was refined after .21 and .212 failed a tentative .957 target. It concerns source direction and allows a separately assessed action in each host. No inference of retrocausal signalling is warranted.

## Unchanged response, arbitrarily poor readout

In a height-two host the signed rule reduces exactly to a constant $h=3(1+cU)/(2\pi\sqrt6)$ multiplying the incidence matrix A. On lower and upper sites the real covariance blocks are $h\sqrt{A^TA}/2$ and $h\sqrt{AA^T}/2$. Keep one source and one reader connected by a cover. Add k hidden lower events feeding the reader and one inaccessible upper event fed only by the source. On the symmetric subspace $A=((1,\sqrt k),(1,0))$. Put z=√k and $d_0=\sqrt{k+2+2z}$. The reader and source diagonal factors after removing h/2 are $(k+1+z)/d_0$ and $(z+2)/d_0$ respectively. Squaring verifies the two-by-two root. The local commutator and local retarded response do not depend on k. Even joint readout of the two visible sites gives

$$\eta=\frac{k+2+2\sqrt k}{(k+1+\sqrt k)(\sqrt k+2)}\asymp k^{-1/2}.$$

Replace each site by m distinct spacelike twins with complete cross edges. Only uniform modes are active and the common response factor becomes mh. Efficiency is unchanged. A flat embedding at two times 0 and L uses centers 0,1.5L on the first slice and .75L,−.5L on the second, with small separated clusters. These are adversarial orders, not typical sprinklings. At k=m=S⁴ and fixed a, even the optimal advantage $1/2-P_{\rm opt}$ is of order 1/S by the two bounds. At S=16, a=1, [Arb](shell.log) gives the error interval [.43786,.45036]. Giving access to the second upper site restores unit linear efficiency. For a local energy claim the source cost must be calibrated in each preparation.

## What the data measure

Forty independent 3+1 Poisson diamonds of expected counts 128–2048 use time-sorted uniform physical volume, the inherited [link builder](links.cpp) and full signed polynomial. In the supplied chart, smooth source $(-t)_+^2\exp[-8(|t|-.30)^2-8|\mathbf x|^2]$ is Euclidean-normalized. Future access is t>0, half access also requires positive first spatial coordinate. Mirror means the time-reflected shape. An independent variance .01 on a unit-norm optimized reader is a stress test. Each efficiency uses the full uncut state. Compare a second SJ preparation on only the past stem with the first restricted there.

| Mean N | Median η full | Half | Mirror | Full with noise | Error at a=1 | Error at a=log(L/ℓ) |
|---:|---:|---:|---:|---:|---:|---:|
|128|.970|.714|.00287|.946|.0245|.00489|
|256|.948|.701|.00119|.925|.0258|.00368|
|512|.919|.693|.00152|.902|.0276|.00291|
|1024|.896|.635|.00224|.880|.0292|.00230|
|1536|.883|.658|.00159|.872|.0301|.00201|
|2048|.858|.616|.00273|.847|.0320|.00200|

The final two columns are median best linear errors computed from the Gaussian law. Full response efficiency decreased over this range. For unit vector cost multiplied by L²/N to mimic a field average the median error went from .201 to .230. Rebuilding the past changes the source variance by relative RMS .594 to .294 over these sizes. A power fit in this window cannot certify eventual consistency.

The adaptive check takes the largest even initial sample, with a midpoint prefix rounded down to odd. Of the 40 starting cuts, 21 required at least one step back. Twenty-five even-rank attempts were recorded. After adjustment all 40 attained unit linear efficiency within tolerance, worst polar residual $3.45\times10^{-13}$. The odd-rank condition was tested after removing past nulls. No failure was deleted. The cost of future information remains.

**Raw key.** After tag, expected count and replicate, read rows store realized n, L/ℓ, past population, a, rebuilt a, the four efficiencies above, and aL²/n. Polar rows store cut, numerical active rank, residual, squared normalized response and cost. Even rows preserve skipped cuts. Geometry rows give n, both subwindow counts, intersection. Fixed and Weyl rows give requested rank budget, retained pairs, first omitted amplitude, maximum spacelike entry, relative forbidden Frobenius norm, absolute probe leak and its pointwise bound. See [scaling](scaling.md) for calibration and fits.
