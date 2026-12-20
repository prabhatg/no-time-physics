# Radiation audit · Which static exchanges admit a positive subluminal pole sum?

I received the projected static inverse, its proposed high-density coefficients and [0368's radiation assumptions](../LAW-0368/pole.md). I derived the test before seeing finite-window scores. This is an exploratory analytical extension. It assumes the supplied coefficients, without independently deriving their metric variation.

## A necessary and sufficient test

Use the five real constants A through E of 0368 summed over a finite collection of retarded simple poles with squared speeds $0<w_i\le1$. Each quadratic numerator has the form $A_i a^2+2B_i a s+C_i s^2+D_i|j|^2+E_i U:U$, where $a,j,U$ are energy, current and spatial stress, $s=\operatorname{tr} U$. No angular dependence in the coefficients, no independent instantaneous pole, and arbitrary conserved stress probes. The requirement is a nonnegative residue on each radiation shell. It says nothing alone about the ultraviolet behavior, gauge constraints or existence of a nonlinear action.

Define the static readings

$$
 m=C+E/2,\qquad V=D+2E,\qquad
 h=B-E/2+m,\qquad g=A+2B+C+D+E .
$$

For $E>0$ a completion exists **exactly when** some real k obeys

$$
 0\le k<E/2,\qquad 4k\le V,\qquad
 \begin{pmatrix}g-2k^2/E & h+k\\ h+k&m\end{pmatrix}\succeq0 .
$$

To prove this, take momentum along z. Conservation fixes $j_z=\sqrt w a$, $U_{zz}=wa$, $U_{z\perp}=\sqrt w j_\perp$. The independent TT and vector coefficients at pole i must be $E_i\ge0$ and $V_i=D_i+2w_i E_i\ge0$. The independent scalar variables $(a,s)$ have entries $Y_i=A_i-w_i^2 E_i/2+w_i V_i$, $r_i=B_i-w_i E_i/2$, $m_i=C_i+E_i/2$. In variables $(a,s-a)$ the off-diagonal is $r_i+m_i$ and the top left is

$$
 g_i-\tfrac12(1-w_i)^2 E_i-(1-w_i)V_i .
$$

Summing gives off-diagonal $h+k$ for $k=\sum(1-w_i)E_i/2$ and total vector weight $V-4k$. Weighted Cauchy bounds the first subtraction from below by $2k^2/E$. Restoring all slack to the top left preserves positivity.

Conversely allocate all TT weight E at $w=1-2k/E$ with coefficients $(w^2E/2,wE/2,-E/2,-2wE,E)$. Its scalar and vector radiation vanish. Place the remainder at unit speed. That remainder has zero TT weight, vector radiation $V-4k$ and precisely the displayed scalar matrix. Coincident speeds may be combined. If E vanishes only the unit-speed remainder is needed, with k and the quotient set to zero. Negative E is impossible.

**Two speeds can be necessary.** The rows $(w,A,B,C,D,E)=(1/2,1,2,-4,-8,8)$ and $(1,-1/2,0,0,1/2,0)$ have acceptable residues. The sum has m=0 so a single speed would have to satisfy $B-wE/2=0$, giving w=1/2. Then $Y=-1/4$. This example concerns the general class of static coefficients.

## Application to the constrained inverse

Normalize dust to $A=1/2$. Let $d=b^2-fc$ and use
$$
 \gamma=2B=b/f-1,\quad E=d/f^2,\quad D=-2d/(fH),\quad m=(f-2b+c)/(2f).
$$
The identities
$$
 E=\gamma^2-2m,\qquad h^2-gm=E(\gamma-1)^2/4 - Vm
$$
give a sharp test. For $h\ge0$ the easiest k is zero. Thus for $E>0,m>0,h\ge0$ the exact criterion reduces to $(\gamma-1)^2\le 8m(1-f/H)$. With $m=0$ keep the top-left and vector tests explicitly.

Now let the leading correction in f be $a$ (here a denotes the expansion amplitude), with fixed real $p\ge2$, $Q=2p^2+2p+15$ and $z=-(2p-3)a/Q$. The assumed direction is
$$
 (f,b,c,H)=(1,2,3,1)+a\left(1,8-4p,-6(8p^3-15p^2+37p-60)/Q,-5(2p^2-16p+15)/Q\right)+o(a).
$$

To first order the coefficients of z in $(m,g,h,V)$ are respectively

$$
 (16p^2-14p+45)/2,\quad 6(4p^2-4p-5),\quad 2(7p^2-8p+15),\quad 12(p-5).
$$

For positive a the trace residue m is negative. For negative a we have $h>0$ and

$$
 h^2-gm=z^2\left[4p^2(p-11)^2+(12p-105/4)^2+14175/16\right]+o(z^2)>0.
$$

Consequently no first surviving correction in this family works at sufficiently small nonzero amplitude. The determinant still fails for $p>5$ even when the trace and vector signs both pass. This conclusion is pointwise in p. Mixtures with a different leading direction, logarithmically varying directions, cancellations to all algebraic orders and more general dynamical responses require a fresh check.

## Competitor that changes only the speed premise

For negative a and fixed p take one pole at $w=1+2h/E$. It leaves **every static reading unchanged** and is superluminal. The on-shell shifted off-diagonal is now zero. The top left is $g+(w-1)V+3E(w-1)^2/2$, positive since g is strictly positive to first order. The vector coefficient $V+4h$ has positive first-order coefficient $56p^2-52p+60$ in z. Both remaining diagonal coefficients are positive. Thus in this case relaxing the speed premise alone can remove the radiation-sign obstruction. At p=2 the squared-speed excess is $-4a+o(a)$. This example exceeds the matter speed and is no claim of a viable model.

[Exact arithmetic](pole.py) and [output](pole.log) check the derivatives by first-order pair operations, the sign witness at 125 half-integer powers up to 64 and the two-speed example. The speed samples set all higher input coefficients to zero. They check the algebra on that illustrative family and do not estimate an actual propagation speed.
