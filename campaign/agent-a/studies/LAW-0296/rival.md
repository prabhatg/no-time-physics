# Single-spinor spectrum and the cost of a positive repair

The nearest field has 72 naive zeros, including the intended one. A Wilson mass removes the unwanted real zeros but leaves a negative spectral weight. A change in the second shell restores free site positivity at the cost of quartic protection. These are analytical results with [exact symbolic checks](rival.py) and [outputs](rival.log).

## Nearest action and on-shell energy

Let $c_j=\cos p_j$, $S=\sum_{j=0}^3 c_j$, with dimensionless momenta in the integer coordinate unit. The nearest inverse propagator is $D=m+rW+i\gamma\cdot d$, with Hermitian Euclidean Clifford generators and positive Wilson weight r. Summing over the 24 roots v gives

$$
d_i=\frac1{12}\sum_v v_i\sin(p\cdot v)=\frac{\sin p_i}{3}(S-c_i),\qquad
W=\frac1{12}\sum_v(1-\cos(p\cdot v))=2-\frac13\sum_{i<j}c_i c_j.
$$

Write $q=\sum p_i^2$, $f=\sum p_i^4$, $h=\sum p_i^6$. Expanding at m=0 gives

$$
T=d^2+r^2 W^2
=q+(r^2/4-1/3)q^2+(1/36-r^2/24)q^3+q f/12-h/15+O(|p|^8).
$$

This also follows from $d=\nabla W$ and $W=q/2-q^2/24+(60qf-48h)/8640+O(|p|^8)$. Continue $p_0=iE$ in T. With spatial magnitude P and direction n, the near-origin pole obeys

$$E^2=P^2+(1-\sum_{i=1}^3 n_i^6)P^6/15+O(P^8).$$

The face and body coefficients are $1/20$ and $8/135$. Both are sixteen times the [photon values](gauge.md). On an axis at $p_0=iP$, one finds $d^2=-P^8/378+O(P^{10})$ and $W=-P^8/6048+O(P^{10})$. Hence the first axial correction to $E^2$ is $-P^8/378$. These are formal tree-level poles of a theory that fails the free positivity check below.

## Zeros and chirality

Every zero of d has k unpinned coordinates where $\sin p_i\ne0$ and $c_i=S$. The other cosines are signs. Thus $(1-k)S$ is the sum of the pinned signs. For k=1 three signs cannot sum to zero. For k=2 the two signs must balance, for k=3 the unpinned cosines are minus half the pinned sign, and for k=4 they vanish. With k=0 any signs work. For each unpinned coordinate count both sine signs. Divide the total by two because simultaneous addition of π to all four angles is reciprocal on the even-sum lattice. It acts without fixed points on the ordinary four-torus.

| k | W | Orientation | Count |
|---:|---:|---:|---:|
| 0 | 0 | + | 1 |
| 0 | 2 | − | 4 |
| 0 | 8/3 | + | 3 |
| 2 | 7/3 | − | 24 |
| 3 | 9/4 | + | 32 |
| 4 | 2 | − | 8 |

The derivative matrix has pinned diagonal entries $c_i(S-c_i)/3$ and an unpinned block conjugate by sine signs to $(1-S^2)(I-J)/3$, where J has all entries one. All zeros are simple with 36 of each orientation. The naive operator therefore has 71 additional zeros. At zero bare mass the Wilson scalar leaves only the origin. No conserved stable heavy population or abundance follows from these counts.

**Free overlap construction.** Put $A=i\gamma\cdot d+rW-\rho$ with $0<\rho<2r$. Then $A^\dagger A=d^2+(rW-\rho)^2$ is strictly positive on the compact real momentum torus by the table. The gap ensures a zero-free complex strip around the torus with an analytic square root and exponentially decaying free couplings. For $V=A(A^\dagger A)^{-1/2}$ one has $V^\dagger V=1$ and $\gamma_5 V\gamma_5=V^\dagger$. Thus $D_o=\rho(1+V)$ satisfies $\{\gamma_5,D_o\}=D_o\gamma_5D_o/\rho$ and has a single zero. This construction evades a finite-range assumption. The algebra survives gauge covariantization when the kernel is invertible. Locality uniformly over gauge fields, reflection positivity, anomaly cancellation and the chiral measure are separate requirements. The free relation alone gives no chiral gauge theory.

## Negative residue in the nearest Wilson action

Choose coordinate time 0. Write $X=\cos p_0$, $Y_i=\cos k_i$ for spatial momentum k, $A_s=\sum Y_i$, $B=\sum_{i<j}Y_iY_j$, $V_s=\sum(1-Y_i^2)$, with spatial sums only. Write $d_0=\sin p_0 N(X)$ and $M=m+rW$. For the nearest action $N=A_s/3$. The reflected positive-time covariance is the Fourier transform of $D^{-1}\gamma_0$ with phase $\exp(i p_0 n)$ at integer separation n. Its normalized trace has numerator $-i\sin p_0 N$ over T.

At $r=1,m=0,\ k=(\pi/2,0,0)$ the exact polynomial is $9T=X^2-16X+33$. Both poles $X=8\pm\sqrt{31}$ correspond to real positive energies $\operatorname{acosh}X$. The trace weights are $-N/T'(X)$, by the residue with $z=e^{ip_0}$. The larger X has negative weight. A two-time linear combination annihilates the positive exponential and retains the negative one, even on even layers. The ghost persists for sufficiently small positive mass by continuity. This is a direct pole of the full stencil.

## Split the second shell

Keep the nearest field above with unit Wilson weight. Use only the eight axial hops $\pm2e_i$ from the second shell in the following exploratory alternative.

$$
d'_i=d_i/2+\sin(2p_i)/4,\quad
M'=m+W/2+\tfrac14\sum_j(1-\cos(2p_j)),\quad
D'=M'+i\gamma\cdot d'.
$$

The coefficient of the leading derivative is one. Signed axis permutations survive. The half-Hadamard rotation exchanges axial hops with four-sign hops that were omitted, so the full symmetry is lost. For fixed spatial momentum, $d'_0=\sin p_0 N$ with $N=A_s/6+X/2$, and $d'_i=\sin k_i[(X+A_s-Y_i)/6+Y_i/2]$ for spatial i. Direct expansion gives a quadratic $T=(M')^2+(d')^2$ in X with

$$
[X^2]T=-m-17V_s/36-5/4+B/6\le -m-3/4.
$$

For $m>0$ the inverse has no real zero, hence T is positive on $[-1,1]$. There are two simple roots $X_-<-1<1<X_+$. Define $s_j=\operatorname{sign}X_j$, $E_j=\operatorname{acosh}|X_j|$, $z_j=s_j e^{-E_j}$. At each pole the reflected matrix numerator is

$$
R_j=(M'-i\boldsymbol{\gamma}\cdot\mathbf d')\gamma_0+
s_j\sinh(E_j)N(X_j)I.
$$

The first term is Hermitian with square $[(M')^2+|\mathbf d'|^2]I=\sinh^2(E_j)N(X_j)^2 I$. Since $s_j N(X_j)>0$, both $R_j$ are positive semidefinite. For $n\ge1$ the reflected coefficient is

$$\sum_{j=\pm} z_j^n\,\frac{-s_j R_j}{\sinh(E_j)T'(X_j)}.$$

The factor outside $R_j$ apart from the exponential is positive at both roots by concavity. There is no extra residue at $z=0$ since the numerator and denominator grow at most and exactly as $z^{-2}$ respectively. The site-reflected Gram matrix at times $n_i,n_l\ge1$ is positive semidefinite since each scalar factor $z_j^{n_i+n_l}$ is an outer product. The reverse-time antiparticle covariance with the fermionic minus sign has the same test with the Hermitian first term negated. For the free Gaussian field the corresponding normal-ordered multiparticle norms are Gram determinants by Wick contraction. This gives site positivity for the two halves of the free lattice with standard fermionic reflection. The two-layer eigenvalues $z_j^2$ are nonnegative. There is no assertion of a positive one-layer translation. At zero mass take a positive-mass limit away from the zero mode, or remove that mode first. Interacting positivity is open.

At m=0 the repaired inverse denominator has expansion $q+19q^2/48-2f/3+O(|p|^6)$, hence

$$E^2=P^2-\tfrac23(1+\sum n_i^4)P^4+O(P^6).$$

The repair pays a measurable mathematical cost. With the original triangle photon its quartic species difference returns. This competitor changes the symmetry and does not contradict the symmetric four-shell obstruction.

### How close to the symmetric point can this repair go?

After examining the equal-weight example, vary the relative weight $0<t\le1$ with $u=1-t$ and keep the massless low-momentum derivative normalized. Set

$$d'_i=u d_i+t\sin(2p_i)/2,\qquad M'=m+u W+(t/2)\sum_j(1-\cos(2p_j)).$$

Now $N=u A_s/3+tX$ and the cubic and quartic in X still cancel. The quadratic coefficient is

$$C_2=(u^2/9-2t^2)V_s-t^2-4ut+2ut B/3-2tm.$$

Since $B\le3-V_s$ with equality when all three cosines coincide, maximizing this linear upper bound on $0\le V_s\le3$ gives the exact maximum

$$\max C_2=\max(-t^2-2ut,\ u^2/3-7t^2-4ut)-2tm.$$

Both endpoints are realized. Consequently the sharp free site-positivity boundary in the massless limit for this family is

$$t\ \ge\ t_*=\frac1{7+\sqrt{57}}\simeq0.0687293.$$

For these weights and $m>0$ the polynomial is strictly concave. The real zero of N lies between its two roots since there $T=(M')^2+|\mathbf d'|^2\ge0$. Equality would force a multiple root by differentiating T, impossible for this concave polynomial with two distinct roots. The preceding residue proof applies and the massless boundary follows by taking the limit. If $t<t_*$, take all spatial cosines zero. Then $T=(m+2u+4t)^2+C_2X^2$ with $C_2>0$ for sufficiently small mass. The two imaginary X roots correspond to imaginary one-layer decays and survive the trace numerator $-i t\sin p_0 X$. For example the normalized reflected trace at separation four is negative. Its sign is the sign of the average of $\sin^2(2p_0)\cos(2p_0)/T$, strictly negative by pairing opposite cosines. This excludes site positivity directly.

The quartic in $E^2$ is $-(4t/3)(1+\sum n_i^4)P^4$. Thus the axial subluminal coefficient is at least 0.183278 within this particular family. The bound concerns the action at zero mass and the specified reflection, with no conclusion about arbitrary improvements.
