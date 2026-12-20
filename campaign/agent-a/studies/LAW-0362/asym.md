# Controlling the principal sheet of the layer symbol

Take the [four-dimensional averaged BD symbol](../LAW-0361/gravity.md), with
$c=\pi/24$, $a=4/\sqrt6$, $F=a(1-J)$. We can exclude nonzero roots of $F$ outside the slit annulus $10^{-3}<|z|<128$ analytically. Both estimates include separate limiting values on the two banks of the cut. They leave the winding count inside the annulus to [the interval calculation](zeros.py).

## An entire part and a logarithm times another entire part

Write $k(s)=s K_2(\sqrt{s})/2$, $V\sim\mathrm{Exp}(1)$, $Y=\sqrt{V/c}$ and $u=z/(4\sqrt c)$. For $z>0$ the previous transform gives $J(z)=E[k(zY)]$. On the principal branch [NIST DLMF 10.31.1](https://dlmf.nist.gov/10.31#E1) gives
$$
 k(4h)=1-h+\sum_{n\ge0}\frac{h^{n+2}}{n!(n+2)!}
  [\psi(n+1)+\psi(n+3)-\log h].
$$
Set $h=u\sqrt V$. The gamma integral and its first derivative give
$$
 J(z)=1-\frac{\sqrt\pi}{2}u
       +\sum_{n\ge0}C_n u^{n+2}(B_n-\log u),
$$
$$
 C_n=\frac{\Gamma(n/2+2)}{n!(n+2)!},\qquad
 B_n=\psi(n+1)+\psi(n+3)-\frac12\psi(n/2+2).
$$
Termwise integration holds absolutely on compact subsets away from zero on the slit sheet. Indeed $|\log V|\le V+1/V$, so the extra absolute log moment costs at most a linear factor in $n$ relative to $\Gamma(n/2+2)$. The digamma terms grow at most linearly by recurrence. The two-step coefficient ratio below beats any fixed exponential times such a factor. This proves the continuation and uniform convergence up to either bank, taking $\arg u=\pm\pi$ separately. The positive-axis Laplace expectation need not converge in the left half-plane.

With Euler's constant $\gamma$, the coefficients satisfy
$$
 C_0=\tfrac12,\quad C_1=\tfrac{\sqrt\pi}{8},\qquad
 B_0=1-\tfrac32\gamma,\quad B_1=\tfrac32+\log 2-\tfrac32\gamma,
$$
$$
 C_{n+2}=\frac{C_n}{2(n+1)(n+2)(n+3)},\qquad
 B_{n+2}=B_n+\frac1{n+1}+\frac1{n+2}+\frac1{n+3}.
$$
Thus $0<C_n\le1/2$ and $0<B_n\le n+1$ by induction. Throughout the closed annulus $|u|\le90$ and $|\log u|\le14$. For the omitted terms starting at $N$ put $q=90^2/[2(N+1)(N+2)(N+3)]<1$, choosing $N$ sufficiently large. Summing the geometric majorant for each parity bounds the absolute error in $J$ by
$$
 \sum_{n=N}^{N+1} C_n 90^{n+2}
 \left(\frac{n+15}{1-q}+\frac{2q}{(1-q)^2}\right).
$$
For instance $N=160$ gives less than $10^{-130}$, also using $\sqrt\pi<1.78$ in the odd seed. This bound concerns truncation only. Cancellation can be severe near the negative real axis.

## Small circle and punctured interior

For $0<t=|u|\le1/5$, sum the preceding coefficient bounds directly to get
$$
 \frac{|J-1+\sqrt\pi u/2|}{t}
 \le\frac{t}{2}\left[\frac1{(1-t)^2}+\frac{\pi-\log t}{1-t}\right]
 <0.751<\frac{\sqrt\pi}{2}.
$$
The bound increases up to $1/5$ since $t(\pi-\log t)$ increases there. This covers $0<|z|\le10^{-3}$ and proves strict domination by the linear term. At the endpoint $F(z)/z\to1$ with a logarithmic correction of order $z\log z$. The endpoint is excluded from an ordinary argument-principle contour.

## Large circle and exterior

For $0\le\arg z<\pi$ rotate the $y$ integral in
$$
 J(z)=2c\int_0^\infty y e^{-cy^2}k(zy)\,dy
$$
onto $\arg y=-\pi/4$. Throughout this wedge $|e^{-cy^2}|\le1$ and the integrand is $O(|y|)$ near zero. For fixed interior $z$, $\Re\sqrt{zy}\ge\delta_z\sqrt{|y|}$ with $\delta_z>0$. The representation [NIST DLMF 10.32.9](https://dlmf.nist.gov/10.32#E9)
$$
 K_2(w)=\int_0^\infty e^{-w\cosh b}\cosh(2b)\,db
$$
implies $|K_2(w)|\le K_2(\Re w)$ for $\Re w>0$ and exponential decay as $\Re w\to\infty$ (factor out $e^{1-\Re w}$ for $\Re w\ge1$). The outer arc vanishes. On the rotated ray $\arg(zy)\in[-\pi/4,3\pi/4]$, so we can use the uniform $m=\sin(\pi/8)$ in $\Re\sqrt{zy}\ge m\sqrt{|z||y|}$. Conjugation handles the lower half-plane, and the rotated bound permits dominated convergence to either bank.

Writing $r=|y|$ and using monotonicity of $K_2$ on the positive axis,
$$
 |J(z)|\le\frac{2c}{m^2}\int_0^\infty r\,k(m^2|z|r)\,dr
 =\frac{2c}{m^6|z|^2}\int_0^\infty s\,k(s)\,ds
 =\frac{8\pi}{m^6 |z|^2}.
$$
Indeed $k(s)=\int_0^\infty b\,e^{-b-s/(4b)}\,db$ for real $s>0$, so the positive integral in $s$ gives $16\Gamma(4)=96$. Since $m^2=(2-\sqrt2)/4>0.146$ and $\pi<22/7$, this bound is below $1/2$ for $|z|\ge128$. Hence $1-J$ stays in the open right half-plane there.
