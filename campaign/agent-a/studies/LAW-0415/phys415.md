# LAW-0415 independent radiative audit

## What runs

Take a two-doublet interval with both doublets active, common canonical kinetic basis, no leptonic Yukawas and a single matched quark sector. Write \(\mathcal D=16\pi^2 d/d\ln\mu\), \(\Delta=(A,B)\), \(\Gamma=(B,A)\), \(M=\sum_k v_k^*\Delta_k,\ N=\sum_k v_k\Gamma_k\). Start at \(v=(1,x)\) real. The overall real scale drops out. Track the determinant angle at fixed bare colour angle in a fixed quark frame. This is the mass contribution, subject to additional anomalous rotations or matching if the frame changes.

[Ferreira, Lavoura and Silva, arXiv:1001.2561](https://arxiv.org/pdf/1001.2561#page=2), Eqs. (3) and (4), give

\[
\mathcal D\Gamma_k=a_d\Gamma_k+\sum_l C_{kl}\Gamma_l
-2\sum_l\Delta_l\Delta_k^\dagger\Gamma_l
+\Gamma_k\sum_l\Gamma_l^\dagger\Gamma_l
+\frac12\sum_l(\Delta_l\Delta_l^\dagger+\Gamma_l\Gamma_l^\dagger)\Gamma_k ,
\qquad
C_{kl}=3\mathrm{tr}(\Gamma_k\Gamma_l^\dagger+\Delta_k^\dagger\Delta_l).
\]

For \(\Delta\) exchange \(\Gamma,\Delta\), use \(a_u,C^*\). Gauge terms \(a_{u,d}\) are real. At matching \(z=\mathrm{tr}(AB^\dagger)\), \(C_{12}=6z^*\), \(C_{21}=6z,\ C_{ii}=F=3\mathrm{tr}(AA^\dagger+BB^\dagger)\). The scalar wavefunction piece cancels identically in both mass derivatives by co-transporting \(\mathcal D v=-C^T v\) up to gauge-diagonal real terms. This follows directly by differentiating the two contractions. See also [Sperling, Stöckinger and Voigt, arXiv:1305.1548](https://arxiv.org/pdf/1305.1548#page=9), Eqs. (28)–(30), on the sign and additional one-loop gauge pieces of the VEV RGE. A fixed coordinate at \(x=0\) would instead add \(6\Im(za+z^* b)\) for \(a=\mathrm{tr}(A^{-1}B)\), \(b=\mathrm{tr}(B^{-1}A)\). This term can dominate the desired signal. Co-transport removes the scalar kinetic effect only. A scalar potential choosing a new physical vacuum, finite matching and genuine higher-loop terms require separate inputs.

All quark wavefunction terms have the form \(L M+M R\) or \(L'N+N R'\) with Hermitian factors and real inverse-traces. The crossed vertices remaining are

\[
\mathcal D M|_\times=-2(BN^\dagger A+AN^\dagger B),\qquad
\mathcal D N|_\times=-2(AM^\dagger B+BM^\dagger A).
\]

At \(x=0\) the inverse traces are real for **all** invertible paired matrices, even ones with a complex pencil. This axis alone cannot test the protection.

## A criterion for every real direction

With \(S_L=AA^\dagger+BB^\dagger,\ S_R=A^\dagger A+B^\dagger B\), the parentheses in the first vertex equal \(S_LM+MS_R-2(AA^\dagger A+xBB^\dagger B)\). Interchange A and B for the second. Thus

\[
W(x)=\mathcal D\arg\det(MN)=4\Im\mathrm{tr}
[M^{-1}(AA^\dagger A+xBB^\dagger B)+N^{-1}(BB^\dagger B+xAA^\dagger A)] .
\]

Set \(H=A^{-1}B,\ K=B^\dagger B-A^\dagger A,\ u=\Im\mathrm{tr}(HK),\ w=\Im\mathrm{tr}(H^{-1}K)\). Suppose \(r=\det H>0,\ a,b\in\mathbb R\), as for the real positive-determinant arms. The expression divided by four becomes \(x\Im\mathrm{tr}([(I+xH)^{-1}H-(I+xH^{-1})^{-1}H^{-1}]K)\). The adjugate identity and \(\mathrm{tr}(K)\) real give

\[
W(x)=4x\left(\frac{u-rxw}{1+ax+rbx^2+rx^3}-
\frac{w-xu/r}{1+bx+ax^2/r+x^3/r}\right).
\]

The numerator after removing \(4x\) is palindromic, with coefficients \(u-w,\ u(b+1/r)-w(a+r),\ 2(ua/r-wrb)\) and their reflection. Consequently **the first derivative vanishes in all real nonsingular directions** iff \(u=w=0\) or \(u=w\ne0\) and either \(r=1,\ a=b\) or \(a=-r,\ b=-1/r\). In fact the central coefficient first gives \(a=r^2b\), reducing the linear coefficient to \(u(1-r^2)(b+1/r)\). This criterion is local in RG time. Singular directions do not have a defined mass angle.

For an independent exact example take \(A=((1,1,0),(0,1,1),(0,0,1))\), \(H=((1,i,0),(0,2,0),(0,0,3))\), \(B=AH\). The weak commutator determinant is \(-124i\), \(u=1,\ w=-1/2\), \(W=12x/[(x+2)(2x+1)]\). A real determinant pencil and weak CP violation coexist with a radiative slope.

## Positive Hermitian ratio and its failure at higher leading logs

The polar arm \(H>0\) automatically gives \(u=w=0\) and \(z\) real. Its hermiticity condition is not invariant under the flow. On the gaugeless, leptonless paired slice with real \(z\), put \(L=AA^\dagger-BB^\dagger,\ R=A^\dagger A-B^\dagger B,\ c=6z\). The complete one-loop equations reduce to

\[
\mathcal D A=FA+cB+LA+AR,\quad
\mathcal D B=FB+cA-LB-BR,\quad
\mathcal D v=-\begin{pmatrix}F&c\\c&F\end{pmatrix}v.
\]

Reality of \(z\) persists since \(\mathcal D(AB^\dagger)=2F AB^\dagger+cS_L+[L,AB^\dagger]\). Initially
\(\mathcal D H=c(I-H^2)-2(I-H^2)A^\dagger A H-\{R,H\}\).
In the eigenbasis of H the anti-Hermitian difference has entries
\(-2(h_j-h_i)(1+h_i h_j)(A^\dagger A)_{ij}\).
For positive H, vanishing requires \([A^\dagger A,H]=0\) and hence commuting left mass Grams and no weak CP.

Loss of the Hermitian condition alone is insufficient to prove an angle. The attached exact Taylor calculation takes \(A=((1,1,i),(0,2,1),(0,0,3)),\ H=\mathrm{diag}(1,2,3)\), \(B=AH\), with weak commutator determinant \(17280i\). Iterate the reduced equations in \(t=\ln(\mu/\mu_0)/(16\pi^2)\) by dividing each RHS coefficient of order n by \(n+1\). The leading imaginary coefficient of the determinant normalized by its initial value equals that of the angle. It is \(-64t^3/35\) for initial \(x=1/2\) and \(21120t^4\) for \(x=0\). A common rescaling of A and B by \(\eta\) multiplies each order n by \(\eta^{2n}\), so the counterexample persists for arbitrarily weak couplings. These are iterated one-loop leading logarithms. They give no estimate of the missing finite terms or genuine two-loop and higher beta functions.

By contrast, if A and B are Hermitian, \(L=R\) and anticommutator evolution preserves both in this restricted ODE. Gauge splittings, leptons, CP-odd scalar terms, and the matching correction to the bare angle are outside that proof.

For \(v_2=x+iy\), \(\partial_y\arg\det(MN)|_{x=y=0}=\Re(b-a)\). At \(y=0\), both left Gram derivatives equal \(i(AB^\dagger-BA^\dagger)\). Hermitian H makes them zero and removes this quark-potential tadpole at matching. Generic real determinant pencils do not. Even Hermitian A and B separately allow a nonzero matrix derivative, but in that case its trace against any spectral function of \(M^2\) or \(N^2\) vanishes by cyclicity and the commutator with M or N. Other potential and matching effects are unconstrained.

## Numerical cross-check

Using the locked transfer inputs, an independent grid of starting points for the two trace roots led to four branches. This search by itself is not a completeness proof. Direct crossed-matrix and wavefunction contraction and the rational formula for \(x=10^{-6}\) agreed within \(10^{-12}\). For branches sorted by the first angle, the slopes \(W'(0)\) are −.59949035, .063323547, .23915093 and −.55672015. A single downward log gives \(-W/(16\pi^2)\) of \(+3.7960852,\ -.40102262,\ -1.5145235,\ +3.5252029\) in units of \(10^{-9}\). The positive polar and unitary parity arms give zero to this order.
