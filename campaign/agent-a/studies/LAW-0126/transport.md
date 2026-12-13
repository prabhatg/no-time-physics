# A uniform lower bound for a reversible brake

[Graph](theory.md) · [Exact computation](exact.py) · [Coefficient checks](solver.py) · [Lean](Spectrum.lean)

Take the active scalar Hamiltonian H in units of J, with no offsets or flux, $g=1/2$, $n=p+1\ge11$, $M=4n$, $1\le m\le p$. Write P for the projection onto displaced sites $S_m,\ldots,S_M$ and $\psi(\tau)=\exp(-iH\tau)|0\rangle$. The active occupation is $F=\|P\psi\|^2$.

**Theorem.** Energy pinching gives $\bar F\ge5/98$. Furthermore the ordinary mean of F in **every** interval of length $T\ge2000n$ is greater than $1/64$. Both bounds are independent of apparatus size. The constants are conservative. Only the search for a uniform dephased floor was frozen. The finite interval extension is exploratory.

## Propagation with residual

Use any complex vector x and real $|E|\le7/5$, and write $\epsilon=\|(H-E)x\|$. Denote components by vertex names. For $1\le j\le M$, transform to $u_\pm(j)=(S_j\pm R_j)/\sqrt2$. Both transformed sequences have ghost sample $S_0/\sqrt2$ at 0 because the R leg has no entry bond. Both vanish at $M+1$. With $2c_\pm=2\cos k_\pm=-E\mp g$, the residual equation is

$$u_\pm(j-1)=2c_\pm u_\pm(j)-u_\pm(j+1)-f_\pm(j),\qquad \sum |f_\pm(j)|^2\le\epsilon^2.$$

Take $0<k_\pm<\pi$, $s_\pm=\sin k_\pm\ge3/10$. Match the last sample and terminal zero by $v_\pm(j)=A_\pm\sin((M+1-j)k_\pm)$ and set $D=|A_+|^2+|A_-|^2$. The exact difference is a sum over $l>j$ of $-f_\pm(l)\sin((l-j)k_\pm)/s_\pm$. Its two-component norm at any j is at most $B=(20/3)\sqrt n\,\epsilon$ by Cauchy–Schwarz. The fitted ghosts may differ.

For actual samples at 0 and 1 write $u_\pm(0)=a_\pm$, $u_\pm(1)=c_\pm a_\pm+s_\pm b_\pm$. The norm of the four coefficients is at most $\sqrt D+B$. Indeed each impulse contributes a sine and cosine coefficient pair with combined norm $|f_\pm(l)|/s_\pm$. This includes the impulse at 1 whose contribution vanishes at sample 1. This argument avoids dividing the pointwise error by a second small sine.

## Enough of the wave reaches the displaced leg

On N consecutive sites the sine-square sum differs from $N/2$ by at most $1/(2\sin k)$ by the finite geometric series. The same bounds apply to the squared norm of a sine and cosine combination per unit coefficient norm by diagonalizing its two by two Gram matrix.

Define $W_j=\bar v_+(j)v_-(j+1)-\bar v_+(j+1)v_-(j)$. Then

$$W_j-W_{j-1}=2(c_--c_+)\bar v_+(j)v_-(j),\qquad W_M=0.$$

Thus the magnitude of the cross sum from m through M is at most $2|A_+A_-|/(2g)\le D$. For $N=M-m+1\ge3n+2$, the homogeneous displaced tail has squared norm at least $(N/4-5/6-1)D\ge5nD/8$. Restoring residuals gives

$$\|Px\|\ge\sqrt{5nD/8}-(40/3)n\epsilon.$$

## The junction cannot hide a large prefix

The prefix ending at $x_p=R_0$ has ghost $x_{p+1}=gS_0$. Its wave number satisfies $\cos k_0=-E/2$ and $s_0=\sin k_0\ge2/3$. The $S_0$ equation gives $R_0=-(ES_0+S_1)/g$ up to $\epsilon/g$. Here $S_0$ and $S_1$ are the sums of the corresponding two actual samples divided by $\sqrt2$.

Map the four coefficients at 0 and 1 to the prefix pair $(R_0,(gS_0+ER_0/2)/s_0)$. Ignoring the junction residual, the squared Frobenius norm is

$$\frac{g^{-2}+g^2-E^2/2}{1-E^2/4}\le13/2.$$

To check this, the row for $R_0$ has squared norm $1/g^2$ since the average of $(E+c_\pm)^2+s_\pm^2$ is 1. Its inner product with the row for $S_0$ is $-E/(2g)$. The junction error contributes at most $\epsilon/(g s_0)\le3\epsilon$. Propagate the prefix backwards as before, adding at most $1.5n\epsilon$ in norm. This gives three disjoint bounds

$$\begin{aligned}
\|x_{0:p}\| &\le \sqrt{n/2+3/4}\,[\sqrt{6.5}(\sqrt D+B)+3\epsilon]+1.5n\epsilon \\
&\le1.93\sqrt{nD}+16n\epsilon,\\
|S_0| &\le \sqrt D+B,\\
\|x_{\mathrm{legs},1:M}\| &\le \sqrt{2n+5/3}\sqrt D+(40/3)n\epsilon .
\end{aligned}$$

For zero residual the first, unrounded bounds give $\|x\|^2\le(21n/4+181/24)D\le6nD$. Hence $\|Px\|^2\ge(5/48)\|x\|^2$ for every eigenvector in the band. The endpoint has second spectral moment $\|H|0\rangle\|^2=1$, so the band contains at least $1-25/49=24/49$ of its weight. Apply the inequality to each full energy projection of the launch and sum, obtaining **5/98**. Degenerate eigenspaces require no splitting.

## From spectral weight to an arbitrary finite interval

Taking Euclidean norms of the three bounds and using the triangle inequality gives $\|x\|\le2.5\sqrt{nD}+21n\epsilon$. Eliminate D using the displaced tail bound and $\sqrt{5/8}>0.79$ to get

$$\|x\|\le3.2\|Px\|+64n\|(H-E)x\|.$$

On any interval starting at a, use $w(\tau)=\sqrt{2/T}\sin(\pi(\tau-a)/T)$ inside and zero outside. Fourier transform $w\psi$ with kernel $e^{iE\tau}/\sqrt{2\pi}$ to get $x(E)$. The window vanishes at its ends. Integration by parts and Parseval give

$$\int\|x\|^2=1,\quad \int\|(H-E)x\|^2=\pi^2/T^2,\quad \int E^2\|x\|^2=1+\pi^2/T^2.$$

The last identity uses the real window and Hermitian H, so the cross term vanishes. Therefore the band has $L^2$ norm at least $\sqrt{1-25(1+\pi^2/T^2)/49}>0.69$. Apply the residual inequality in that band and extend the right side to all energies. Then

$$\left(\int w^2 F\,d\tau\right)^{1/2}\ge (0.69-64\pi/2000)/3.2>0.18.$$

Since $w^2\le2/T$, the ordinary mean exceeds $0.18^2/2>1/64$. The interval is an evaluator's test. The controller uses no interval or sample. The guarantee scales with the size in units of $\hbar/J$ and gives neither pointwise survival nor a stopping rule. [Numerical interval diagnostics](window.csv) integrate the spectrum using sinc factors, with no time stepping.

## Where the proof breaks

A shift $\Delta P_S$ on every displaced site changes the generator to $H_\Delta$. At nominal g the unshifted matrix norm is at most 2.5 by absolute row sums. The endpoint still has $\|H_\Delta\psi\|=1$ throughout evolution. Thus $\|P_S\psi\|\le3.5/|\Delta|$. Even the best instant fails for sufficiently large offsets.

A shift on **one** site $S_0$ also suffices in the dephased limit for each fixed size. As the offset grows, one eigenvalue diverges with eigenvector approaching that site. The bounded modes have vanishing amplitude there by its row equation. Every limit vector is an eigenvector of the deleted graph. Its two pieces have spectra $-2\cos(l\pi/(p+2))$ and $-2\cos(k\pi/(M+1))\pm1/2$. They cannot overlap. The unshifted cosine terms are sums of roots of unity, so their difference is an algebraic integer and cannot equal the rational noninteger $1/2$. Hence each bounded limiting mode lives entirely on one side. Every term coupling launch and task tends to zero. This argument takes fixed size first.

At $g=8$ the two free return bands are disjoint from the entire free stem band. The exact result below tests that case directly. A single reversed bond on the R leg also changes the answer by introducing loop phase. The proof requires both the spectral overlap and the specified connections.

## Exact resolution of two 235-state cases

Use $A=-2H$, $f(z)=\det(zI-A)$, and traces G and L of the adjugate against the launch and task projections. [Independent integer implementation](exact.py) constructs a different basis order and computes all three polynomials by Faddeev–LeVerrier. An explicit modular inverse of $f'$ establishes simplicity. For each eigenvalue λ, the input and task weights are $G(\lambda)/f'(\lambda)$ and $L(\lambda)/f'(\lambda)$. Lagrange interpolation gives

$$\bar F=\sum_\lambda\frac{G(\lambda)L(\lambda)}{f'(\lambda)^2}
=[z^{234}]\left(GL(f')^{-1}\bmod f\right).$$

Here $f=zF_0(z^2)$ and the other polynomials are even. Reduction in $y=z^2$ modulo $yF_0(y)$ preserves the zero root. [Exact output](exact.log) stores both fractions in hexadecimal. The values round to 0.3224233801335591 and $2.904421900022361\times10^{-16}$ for $g=1/2$ and 8. The calculation resolves a signal far below the frozen floating point tolerance.
