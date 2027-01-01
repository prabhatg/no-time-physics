# An exact central-potential check on the hydrogen argument

[Arithmetic](nonpert.py) · [Rational checks](nonpert.log)

This independent audit received the proposed energy bound, shell comparison and empirical tolerances. It tests whether higher orders of **static nonrelativistic** binding or a very extended halo can invalidate the first-order exclusion. It does not control new radiative, spin, relativistic or dynamical interactions.

Use reduced atomic units. Assume a spherical one-sign effective convolution of total charge 1 with classical self-energy no larger than the electron mass, no other potential, and regular radial solutions. Assume the residual Schrödinger energies of 1S, 2S and 2P each lie within .0005 Hartree of their Coulomb values and $12a_H^2|E_P-E_S|\le1$ fm² with $a_H>52900$ fm and energies in reduced Hartrees. These are **simultaneous conditions** after subtracting known nonstatic effects. In particular the absolute scale needs independent calibration. The result is conditional even when the mathematical exclusion is exact.

Let $F(r)$ be enclosed charge, $V' = F/r^2$, $V(\infty)=0$, $W=V+1/r\ge0$. Each shell t contributes $(1/r-1/t)_+$ to W. Denote by $H_l$ the radial operators on reduced wavefunctions, with centrifugal potential $l(l+1)/(2r^2)$. Denote normalized 2S and 2P solutions by u and v, both positive near zero. Put $A=u'(0)$, $B=v''(0)/2$. The 2S node is n.

## Step 1. Sign and size of the response

The 1S comparison with .02 of the charge at .4 and .98 at zero forces $F(.4)\ge.98$. For that comparison potential the Coulomb trial shift is $.02 K$ with $K=1-1/t+(1+1/t)e^{-2t}>.0726$ at $t=.4$. The variance is bounded by $.02^2(4t/3)$ and the gap to the next level above the trial mean is at least $.375-.02$. Temple's lower shift exceeds .0005. Any additional outward redistribution raises the potential pointwise. In particular $V\le-.98/\max(r,.4)$.

With $q=F(n)$, $L=\partial_r-1/r+q$, direct differentiation gives

$$H_1 L-LH_0=(q-F)/r^2,\qquad
(E_P-E_S)\langle v,Lu\rangle=\int_0^\infty uv(q-F)\,dr/r^2.$$

This radial identity follows by integration by parts, with vanishing endpoint terms. It applies also to shells by continuity of V. The integrand is nonnegative on both sides of n. Thus an outer halo cannot cancel the inner signal.

On $r\le2$, $V-E<0$ for both states. For a solution $y=C r^{l+1} f$, $f(0)=1$, integration gives
$$f(r)=1+\frac{2}{2l+1}\int_0^r t[1-(t/r)^{2l+1}](V(t)-E) f(t)\,dt.$$
While positive, $f\le1$ and $f\ge1-r/(l+1)$ by $V\ge-1/r$. Hence $n\ge1$, $q\ge.98$. The kinetic energy T of u satisfies $T<\langle1/r\rangle\le\sqrt{2T}$ by the scaled Coulomb ground bound. Consequently
$$\|Lu\|^2=q^2+2E_S+2\langle-V-q/r\rangle\le1+2E_S+4(1-q)<1.$$
The entire nonnegative integral is therefore below $3\,10^{-11}$. Shells through $x\le.4$ alone contribute at least
$$A B\,J(x)M(x),\quad J(x)=1/2-x/2+x^2/8,\quad M(x)=\int_{[0,x]} t^2 dF(t),$$
by integrating $r(1-r)(1-r/2)$ from zero to each shell.

## Step 2. A crude bound that localizes the charge

The Coulomb comparison functions are $U=r(1-r/2)e^{-r/2}/\sqrt2$ and $P=r^2 e^{-r/2}/\sqrt{24}$. The ordinary spectral gap bound gives $\|v-P\|<.085$, using gap $5/72$ and $W\ge0$. The true ground state has squared component outside the Coulomb ground below $.0005/(3/8)$. Hence u by orthogonality has squared Coulomb ground amplitude below the same number. Its weight above U is then at most $.001/(5/72)$. These estimates give $\|u-U\|<.126$ after choosing sign. The orientation positive near zero is forced, since $n\ge1$ and $\|U\|_{[0,1]}>.1852$. Also $n<3$ since $\|U\|_{[2,3]}>.14$ where U is negative.

Since $\|P\|_{[0,2]}>.2294$, the upper envelopes $Ar$ through 1 and $Br^2$ through 2 give $A>.100$, $B>.055$. Step 1 now yields $M(.4)<2\,10^{-8}$. On $[3,7]$ the absolute Coulomb overlap exceeds .62. Thus $F(3)-q\le49(3\,10^{-11})/(.62-.126-.085)<4\,10^{-9}$. Shells between .4 and n contribute at least $.4^2 A B J(.4)$ each per unit charge. Their mass is below $2\,10^{-8}/.4^2$. The mass between .4 and 3 is consequently below $1.3\,10^{-7}$. For the far halo $\eta=1-F(3)$ use $V\ge-(1-\eta)/r-\eta/3$. The 1S shift is at least $\eta(2/3-\eta/2)$, giving $\eta<.00077$.

## Step 3. Sharpen the amplitudes without a perturbative expansion

Split W into $W_c$ from shells through .4 and $W_h$ from all remaining shells. The total mass outside .4 is below .00077 since $.0005/(2/3-.01)+1.3\,10^{-7}<.00077$. Thus $W_h\le.00077/r$.

For a normalized Coulomb trial Y in order 1S, 2S, 2P, let b be its projection orthogonal to the corresponding true eigenfunction, $s=\|b\|$, $X=\langle b,(H-E)b\rangle$. The three bounds $d\ge\langle Y,W_cY\rangle$ are $1.4\,10^{-8},2\,10^{-9},2\,10^{-9}$. Indeed integrate $(1/r-1/t)r^2$ to get $t^2/6$ and bound $(Y/r)^2$ respectively by $4,1/2,1/2$. The three upper bounds D on $\|Y/r\|$ are $1.415,.5,.29$. The scaled Coulomb inequality gives $\langle b,W_c b\rangle\le X+2s^2$ by $\langle1/r\rangle_b\le T_b/2+s^2$. Projecting the trial equation, using $E\ge E_{\rm Coul}$ and Cauchy–Schwarz,
$$X\le .00077 D s+\sqrt{d(X+2s^2)}
\le .00077 D s+.005(X+2s^2)+50d.$$
By min-max $X\ge g s^2-c^2/2$, with $g=.374,.068,.068$ and $c=0,.004,0$. For the middle case the true ground overlap of U is bounded by the first projection error, so evaluate in order. Solving these inequalities gives $s<.0037,.016,.005$. Thus $\|u-U\|<.017$, $\|v-P\|<.006$.

Apply the radial integral equation again, subtracting its Coulomb version with the same unit origin amplitude. For $R=1,2$ respectively, $2\int_0^R tW(t)dt\le\sqrt{M(.4)}+2R(.00077)$ by the shell formula. Using $0\le f\le1$, and $t|V_C-E_C|\le1$, Gronwall gives the uniform error
$$\|f-f_C\|_\infty\le e^{2R/(2l+1)}\frac{.00015+2R(.00077)+.0005R^2}{2l+1}.$$
These errors are below .018 and .007. The corresponding unit-amplitude Coulomb window norms are below .262 and 1.125. Therefore $A>(.1852-.017)/(.262+.018\sqrt{1/3})>.61$ and $B>(.2294-.006)/(1.125+.007\sqrt{32/5})>.19$.

## Step 4. Contradiction

The charge through .04 exceeds .999 by the moment and tail bounds. Apply the uniform-ball energy inequality to this core. With $r_{\rm cl}>2.817$ fm it gives $a_H^2 M(.04)\ge(27/125)F(.04)^5 r_{\rm cl}^2>1.70$ fm². Step 1 then forces
$$12a_H^2|E_P-E_S|>12(.61)(.19)J(.04)(1.70)>1.13\ {\rm fm}^2.$$
This contradicts the assumed upper limit of 1. The number 1.13 is a conditional contradiction margin. The proof uses the small-splitting assumption and gives no unrestricted best constant.

The script checks numerical margins with rational arithmetic, enclosing exponential integrals by consecutive Taylor orders. The operator arguments remain analytic. Gauge dynamics, nonstatic structure, subtractions, and QED corrections that fail to transfer are outside this exclusion.
