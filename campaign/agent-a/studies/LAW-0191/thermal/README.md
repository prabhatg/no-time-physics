# A mobile continuum passes the speed test before the atom appears

At $Mt=64$ the apparent speed passes 1% **even if every bound level is removed**. In the full model the rest ground fraction is 1.82–35.91%, and the local effective energy is still **above** the unbound edge for every charge. These results concern a specified positive spectral model. The compact interacting theory could change the spectrum, the source and the thermal state.

[Protocol](protocol.md) · [Thermal grid](thermal.csv) · [Box study](box.log) · [Spectral grid](slopes.csv) · [Projection times](slopes.log) · [Costs and controls](cost.log)

## Distinguish a shallow pole from the prior deep pole

Use the two distinguishable scalar flavors of the parent, charges opposite in the neutral bilinear, $M=2\operatorname{asinh}m$, $a=2/(M\alpha)$ and $B=M\alpha^2/4$. The last two are the leading continuum Bohr radius and binding. The free face ratio $M/M_{\rm kin}=M(\cosh M+2)/(3\sinh M)$ deviates from unity by at most 0.000009 here. The [recoil study](../exchange/) treats the moving interaction. Here the center dispersion is imposed. We take the physical charge and mass as inputs and assume no competing strong short-range attraction.

LAW-0190's large-N continuum pole has mass $1.495584875M$ after a contact subtraction. Its gap is 129–2066 times this shallow gap. One cannot demand the same residue. As an extra tree-level matching estimate, the small-m face kernel is $(p^2+M^2)/4$ so the bare bilinear is four times the canonical one. With a normalized replica sum and diagonal, degenerate pairs, the free source coefficient for pair creation is $4/(2M)$. Multiplying its square by $2(2M-B)|\psi(0)|^2$, with $|\psi(0)|^2=1/(\pi a^3)$, gives

$$Z_{1s}/(30 M^2/g^2)\simeq (2-B/M)\alpha^3 g^2/(30\pi).$$

Using the rounded prior g values gives $2.60\times10^{-7}$ to $3.19\times10^{-5}$. This normalization check omits vertex renormalization and channel mixing. A bound on a large residue need not settle the weak atom.

## What one local time trace measures

Take $z=ka$ for relative momentum k. In units of the 1s contact weight the s-wave masses and weights are

$$
\mu_n=2M-B/n^2,\quad w_n=n^{-3},\qquad
\mu(z)=2M+Bz^2,\quad dw=\frac{z\,dz}{1-e^{-2\pi/z}}.
$$

The continuum combines $k^2 dk/(2\pi^2)$ with the attractive [Coulomb wave enhancement](https://arxiv.org/pdf/1406.6908) $(2\pi/z)/(1-e^{-2\pi/z})$. Dropping all discrete weights gives a positive rival with the same continuum. We make no claim that this deletion solves the same Coulomb Hamiltonian. The uncut ultraviolet tail extrapolates the nonrelativistic model. Truncating at $k/M=.5$ changes the reported speeds by up to .0080 at $Mt=16$ but below $6.1\times10^{-7}$ at 64.

Use the one-sided vacuum weights $W\propto dw\exp(-Et)/(2E)$ and $E^2=\mu^2+c^2P^2$. Here $dw$ includes the discrete sum. The instantaneous log slope of the correlator is $y=\langle E\rangle_W$. Differentiating the normalized weights with respect to $P^2$ gives

$$
\frac{1}{c^2}\frac{d y^2}{dP^2}
=y^2\langle E^{-2}\rangle+t y(y\langle E^{-1}\rangle-1)\ge1.
$$

For each energy x, subtract the zero-mean tangent $(2+ty)(y-x)/y$ from the pointwise excess over 1. Multiplication by $x^2 y$ leaves $(x-y)^2(2x+y+txy)$, positive for any off-mean weight. The same inequality transfers by integration to finite squared-speed differences. Equality at positive finite time forces a single visible energy under these assumptions. Near equality gives no such certificate. A continuum-only threshold can approach it. A slower underlying speed can also hide behind the upward bias.

| At Mt=64, both cuts and P/M=0,.5,1 | Apparent speed | Rest 1s fraction |
|---|---:|---:|
| Full, c=1 | 1.00389–1.00532 | .01816–.35901 |
| Continuum only, c=1 | 1.00409–1.00530 | 0 |
| Full, c=1.02 | 1.02396–1.02543 | .01816–.35901 |
| Continuum only, c=1.02 | 1.02416–1.02540 | 0 |

In the uncut c=1 model the rest slope first crosses $2M$ around $Bt=.542$–.544, with about 60% ground weight. Recovering 99% of B from the rest slope costs $Bt=3.910$–3.912. Obtaining 99% ground weight costs $Bt=4.034$–4.037 at rest and $4.511$–4.513 at $P=M$. These last two extra gap diagnostics use the same spectra.

| α | Mt for 99% at rest | Mt for 99% at P=M | Rest exponential suppression in decades |
|---|---:|---:|---:|
| 1/32 | 16532 | 18483 | 14357 |
| 1/16 | 4133 | 4621 | 3588 |
| 1/8 | 1033 | 1155 | 895 |

The suppression is $(2M-B)t/\ln 10$, separate from any variance calculation. Ground projection alone needs a thermal period at least twice the desired separation for a forward measurement. Even the free zero-momentum contraction contains two cross windings. Squaring $u+v=e^{-Et}+e^{-E(\beta-t)}$ gives a cross/direct ratio $2uv/(u^2+v^2)=\operatorname{sech}(2E(\beta/2-t))$. It reaches one at midpoint. A margin $M(\beta/2-t)>2.64915$ suffices for 1% in that free test only. Interactions need their own thermal analysis.

## Finite N, thermal screening and loss of binding

As an independent static stress test take the infinite-volume ideal Bose gas at zero chemical potential. For two complex flavors per replica the two charge signs and N replicas give

$$
m_D^2=4N(4\pi\alpha)\beta\int_{BZ}\frac{d^3k}{(2\pi)^3}n_B(E_k)(1+n_B(E_k)),\quad
E_k=2\operatorname{asinh}\sqrt{\frac{m^2+1.5(1-h)}{h}},\quad
h=\prod_j(1-\tfrac23\sin^2(k_j/2)).
$$

This differentiates the net charge density in the long-wavelength limit. Global charge on a closed neutral box is constrained. The formula gives a proxy for response at nonzero wave number as it tends to zero. At fixed $M\beta$, $s^2=(m_Da)^2$ scales as $N/\alpha$. The decrease in s with period follows from $\beta/\sinh^2(\beta E/2)$ for each mode.

For the static potential $-\alpha e^{-m_D r}/r$ the scaled exponential trial has energy $\lambda^2-8\lambda^3/(2\lambda+s)^2$ in units of B. At $\lambda=s/2$ this binds for $0<s<1$. The zero-energy radial Birman–Schwinger kernel in $x=m_D r$ is $2 e^{-(x+y)/2}\min(x,y)/(s\sqrt{xy})$. Its squared Hilbert–Schmidt norm, integrating the two triangles, is $8(\ln2-1/2)/s^2$. Above $s=1.243052$ this excludes the s-wave ground level and centrifugal terms only raise energies. The numerical crossing from $u''+2e^{-x}u/(s x)=0$, $u(0)=0$, $u'(0)=1$, $u'(\infty)=0$ is **1.1906124211**, consistent with [Edwards et al.](https://arxiv.org/abs/1706.09979) within the frozen tolerance and [Song and Zhou](https://arxiv.org/abs/2510.10420) to nine decimals. For stronger protection, the pointwise potential loss is bounded by $\alpha m_D=2sB$, hence $s<.005$ suffices for 1% binding loss.

* Period 16 fails in 48/48 cases under this substitution, $s=1.995$–209.83. At large s the long-wave static substitution can itself fail. This is a risk estimate.
* In the continuum approximation $N/\alpha=8$ to 256 gives critical $M\beta=4.009$–7.019 and sufficient 1% protection $14.031$–17.367. [Thermal columns](thermal.csv) T are first integer **periods** outside the exclusion bound, beyond the radial crossing, below s=1 and below .005, respectively.
* At m=.0125 those last two periods run from 172 to 294 and 562 to 695. The [old saddle](../../LAW-0190/axis/) first passed its distinct thermal curvature check at 81. At $M\beta=18$, even with static protection, $B\beta$ is only .00439–.07031. Thermal photons can excite or ionize the atom. No width, Landau damping, thermal mass, dynamical plasma simulation or surviving finite-N pole follows.

## Space and electrostatic subtraction

Let $R=L/a$ in a periodic cube with the spatial photon zero mode removed, a [finite-volume prescription](https://doi.org/10.1103/PhysRevD.90.054503) supplied for this control. The isolated density outside the inscribed sphere has probability $e^{-R}(1+R+R^2/2)$. Periodize the density and average the electrostatic interaction. Using $F(k)=(1+k^2a^2/4)^{-2}$, the increase of the potential energy relative to infinite space, divided by B, is

$$
D=2\left[\frac{\zeta}{R}-\frac{2\pi}{R^3}
+\sum_{n\in\mathbb Z^3\setminus\{0\}}e^{-2R|n|}(1+1/(R|n|))\right],\quad \zeta=2.837297479481.
$$

In a units, split $F/k^2=1/k^2-1/(k^2+4)-4/(k^2+4)^2$. Ewald summation gives the Coulomb constant. Omitting the regular zero term contributes $+2\pi/R^3$ to the averaged inverse distance. D measures the **loss in the gap relative to same-box isolated charges** at this order. The absolute neutral energy shift additionally includes both electrostatic self energies $-\alpha\zeta/(2L)$ each, giving $D-2\zeta/R$. This is a first-order diagnostic on a fixed density. Recoil, transverse modes, altered wavefunctions, moving images and a different choice of zero mode can change the answer.

| 1% test | Required R in this control |
|---|---:|
| Probability outside sphere | 8.406 |
| Absolute neutral shift in B units | 10.792 |
| Gap shift without analytic correction | 567.456 |

At the leakage threshold D is still .654. The uncorrected gap requires L=45,472 to 1,452,725. The even label (2,0,0) then gives $P/M=.000346$–.001385, where a 1% speed increase changes $E/M$ by just $6.0\times10^{-10}$ to $9.7\times10^{-9}$. Retain finite physical momentum by increasing the label. Even using R=10.792 with the projection and free winding margins gives roughly $7.5\times10^{12}$ to $3.1\times10^{19}$ spacetime cells per dense configuration. This motivates explicit image subtraction, several volumes and gauge-connected spatial sources with sizes spanning a, plus scattering operators. No universal cost lower bound is implied.

Both t and L are supplied axis counts with calibrated units. A local spectral record alone fixes neither an autonomous clock nor an absolute ruler. Rescaling energies and momenta together and inversely rescaling durations and lengths preserves all dimensionless comparisons. A fundamental metric remains compatible. In color, replacing α by a singlet color factor times a weak short-distance coupling could only model that part of the potential. Running, gluon screening at finite temperature, confinement, string breaking and accessible color singlets need independent tests. An isolated color-charge subtraction has no direct confining interpretation.

## Verification

Run `bash replay.sh` with Lean 4.19 Std and [Python dependencies](../requirements.txt). [Lean](Thermal.lean) proves the integer finite-list inequality by induction with weights proportional to $w x^2$, as well as cleared trial, Fourier, subtraction and sensitivity identities. [Z3](guards.py) checks eleven real-algebra contradictions and an explicit two-energy near-equality witness. Calculus, physical inputs and floating-point results remain outside those proofs.

A first [thermal refinement](original.log) missed the $10^{-5}$ target at m=.05. The final sinh-mapped product rule with 24 and 38 nodes per axis passes. The radial endpoint and tolerance were varied. [Box checks](box.py) vary Ewald splitting and image cutoff and compare a direct cubic Fourier sum through 512 in each sign, absolute error below $5\times10^{-7}$ for R=6,10,16. [Spectra](slopes.py) use 2048 versus 8192 discrete states and 100 versus 180 quadrature nodes, with $z\sqrt{Bt}$ truncated at 10 for the uncut tail. The largest relative change on the scored grid is below $4\times10^{-8}$. The repeated $Mt=64$ row for α=1/8 belongs to both time grids.
