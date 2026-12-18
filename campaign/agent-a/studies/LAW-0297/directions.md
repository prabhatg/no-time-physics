# What survives a change of time direction?

## Coordinate reflection fails on the whole one-species interval

Use the [nearest overlap conventions](spectrum.md). At spatial momentum $(\pi/2,\pi/2,\pi/2)$ put $X=\cos p_0$, $M=2r-\rho>0$. Then $W=2,\ d_0=0,\ d_{\rm spatial}=X(1,1,1)/3$. After multiplication by $\gamma_0$ and dropping the contact, the reflected propagator is proportional to the Hermitian involution $J=-i(\gamma_1+\gamma_2+\gamma_3)\gamma_0/\sqrt3$. With angular average brackets, the coefficient at layer separation j is

$$g_j=\frac1{2\rho\sqrt3}\left\langle
\frac{\cos(j p_0)X}{\sqrt{M^2+X^2/3}+M}\right\rangle.$$

Every even coefficient vanishes. The j=3 numerator is $X^2(4X^2-3)$. The probability measure proportional to $X^2$ has mean $X^2=3/4$. The reciprocal denominator is strictly decreasing in $X^2$. Hence $g_3<0$ by taking two independent draws and averaging the product of oppositely signed differences. Equivalently the radical has branch points at $X=\pm i\sqrt3 M$. Times 1,2 in a +1 spin channel give diagonal entries zero and off-diagonal $g_3$. Their normalized sum and difference have opposite norms. Normal-ordering a particle and an antiparticle of the two respective signs gives a global-charge-neutral negative norm $-g_3^2$. Use the corresponding reversed spin on the antiparticle side. Narrow wave packets preserve the strict sign. Local gauge invariance needs a separate [dressed test](pulse.md).

[Arb evaluation](coordinate.log) at $r=\rho=1$ gives $g_3=-.00124594669814$. At $r=3/2,\rho=.1$ it gives −.00060158831134 while root reflection passes. [Code](coordinate.py) uses the first 100 binomial terms after rationalization, the exact moments $\langle X^{2k}\rangle={2k\choose k}/4^k$ and a geometric absolute tail where $1/(3M^2)<1$. The proof of sign is general.

The massless operator is exponentially local by the real Wilson-kernel gap and analytic continuation on the compact momentum torus. It need not be short ranged. At $r=2,\rho=.1$ the first positive zero-spatial branch point is $X=1.0031608357583$. It is the first crossing because the [boundary function](spectrum.md) is increasing up to its maximum. The inverse radical in the action has a genuine singularity. The zero-tangential-momentum action cannot have exponential localization length shorter than $1/\operatorname{acosh}X=12.5805$ integer layers in that direction.

## A family of static external gauge fields

Take root time $t=x_0+x_1$. Keep the normal link unity. Allow any translation-invariant U(1) phases invariant under the reflection exchanging the two halves. Combine them with tangential momentum. There are three spatial angles $\theta_i$ on roots forming the rows of F, and four independent tilt angles $\phi_j$ on forward edges paired with their spatial opposites. Denote the four forward tangential projections by rows of G. Concretely F has rows $e_0-e_1,e_2+e_3,e_2-e_3$, while G has rows $(e_0-e_1)/2+s$ with $s=\pm e_2,\pm e_3$. Reflection makes the two forward phases in each pair opposite. Independent directions can have nonzero triangular holonomies. This is not a uniform macroscopic magnetic field.

Let $v=\sum\cos\theta_i/3$ and $u=\sum\cos\phi_j/2$. For $X=\cos\omega$, the covariant nearest symbol becomes

$$3W=13/2-3v/2-X^2-2uX,\quad 3d_N=\sqrt2\sin\omega(X+u),\quad
3d_\perp=F^T\sin\theta/2+XG^T\sin\phi.$$

The scaling and branch argument of [the free proof](spectrum.md) still apply with $R=-u$ and $B=3(rW-\rho)$. In particular $B(R)>0$. On the real contour $T$ must be positive for the kernel to be defined. Work on regular fibers, excluding Wilson-kernel zeros and treating physical zero modes by appropriate limits only when integrable. A generic choice of phases or finite volume twist avoids exceptional fibers.

For the right-tail witness solve $3W=-2$. Then
$X=\sqrt{17/2-3v/2+u^2}-u\in[1.3,6]$, $X+u>0$. Both frame operators are twice the tangential projector. By the triangle inequality and the bound on a sum of squared cosines by the squared mean,

$$V=9d_\perp^2\le(\sqrt A+\sqrt D)^2,\quad
A=3(1-v^2)/2,\quad D=2X^2(4-u^2).$$

For $3/2\le r\le8/5$, $0<\rho\le.1$, $B^2\le49/4$. Substitute $u=(17-3v-2X^2)/(4X)$ and form $g=2(X^2-1)(X+u)^2-A-D-49/4$. [Exact Bernstein coefficients](flux.log) certify $8X^2 g>0$ and $64 X^4(g^2-4AD)>0$ on the rectangle. Therefore $g>2\sqrt{AD}$ on the allowed set, giving $T<0$. Replace X,u by −X,−u and use the same norm bound on the left. On the real segment outside the unit interval between it and R, B is strictly positive, excluding a pole of the wrong sign. This proves the same spectral positivity on regular fibers in this external family. Arbitrary time histories are a stronger test and [fail on one quotient](pulse.md).

**Small vectorlike mass.** For $D_m=(1-m/(2\rho))D+m$ put $a_\pm=\rho\pm m/2$, $L=a_+^2+a_-^2$, $c=2a_+a_-/L$, $w=(a_+^2-a_-^2)/L$. For $0<m<2\rho$,
$$D_m^{-1}=\frac{a_+}{L}+\frac{a_-}{L}\frac{-wB-3i\gamma\cdot d}{\sqrt T+cB}.$$
The proof uses $H=(\sqrt T+cB)/(X-R)$ with the same sign of the cuts, pole and linear term. The reflected Hermitian part now squares to $(V+w^2B^2)I$. This is bounded by $2(X^2-1)(X-R)^2$ on a cut, and equal at an atom since $T=c^2B^2$ and $w^2+c^2=1$. The polynomial degree and contact argument are unchanged. This is a Dirac deformation. It supplies no Majorana term or chiral measure.

## The frame reverses the leading sign

The [parent](../LAW-0296/gauge.md) used coordinate time. In the root frame write
$$p=(iE+x,iE-x,y+z,y-z)/\sqrt2,\qquad P^2=x^2+y^2+z^2.$$
At $E=P$ the old sixth-power sum is now $3(x^2+y^2)(x^2+z^2)(y^2+z^2)=HP^6$ where $H=1-\sum_i\hat n_i^6$ for the spatial direction $\hat n$. It had the opposite sign with coordinate time. The transverse quotient pole follows from the same covariant on-shell Schur form. The massless overlap has a pole at $d^2=0$ on the $B<0$ branch. [Arb brackets](frame.log) check access to that pole at P=.1 and .02. Restoring coordinate spacing a, the leading dispersion is

$$E_\gamma^2=P^2-B_6 a^4P^6,\quad E_f^2=P^2-16B_6 a^4P^6,\qquad B_6=H/240,$$

up to eighth-order terms. A small mass calibrated at rest adds $m^2$ to leading order in the hierarchy $m\sim a^2P^3$. Errors from mass-dependent wave normalization or the mass deformation then enter at higher order. The blocked control has a continuum light branch. None of the free poles alone imposes energy conservation at an interacting vertex.

For pair conversion with daughter product $u=s(1-s)$, the leading threshold condition is $m^2/(a^4P^6)\le B_6 u(15-80u+80u^2)$. The maximum on $[0,1/4]$ is at $u=(4-\sqrt7)/12$. The smaller share is .12966779. Charged emission is closed at this order because $16(1-y^5)>(1-y)^5$ for outgoing charged fraction $0<y<1$. With imposed inverse spacing $1.22\times10^{19}$ GeV and mass .000511 GeV, the face and body pair thresholds are $1.153\times10^{12}$ and $1.121\times10^{12}$ GeV. The axis has no sextic shift. These are **kinematic diagnostics**. The counterexample to positivity of one gauging makes a photon survival bound from this model unjustified.

The same rotation changes the hypothetical static scalar potential with inverse kernel $2W$ and point sources. At zero frequency let $q=P^2$, $f=\sum p_i^4$, $j=\sum p_i^6$ over the original four components. The noncontact correction to the inverse symbol is $a^4[-f/(72q)+j/(90q^2)]$. Apply the fourth derivatives of $1/R$ and sixth derivatives of $-R/2$ with the Fourier signs to obtain the relative coefficient multiplying $(a/R)^4$. The projected axis lengths squared are $(1/2,1/2,1,1)$. An initial equal-length substitution failed spatial permutation symmetry and was corrected. [Exact script](frame.py) checks all three interchanges via generators.

| Ray | Fractional delay coefficient $5B_6/2$ | Static coefficient |
|---|---:|---:|
| Axis | 0 | 1/12 |
| Face | 1/128 | −5/24 |
| Body | 1/108 | 5/18 |

These are the negatives of the earlier coordinate-time coefficients. They use the scalar constraint of LAW-0296, without deriving gravitational coupling. An experimental sign comparison needs calibrated point profiles and lags. Root-time layer separation is $a/\sqrt2$, and a strictly normal translation spans two layers. Selection of an orbit of eligible reflection planes does not choose one direction within that orbit, its future orientation or the refresh frequency.
