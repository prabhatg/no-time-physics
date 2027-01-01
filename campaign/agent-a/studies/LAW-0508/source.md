# Independent source audit · A simple crossing survives determinant weighting

[Dyadic certificate](source.py) · [Checked bounds](source.log) · [Earlier sign and magnitude rule](../LAW-0507/flux.md)

The lead supplied the kernel and the proposed distinction between inverse moments and physical sources. I sought a simple transverse crossing on the actual four-dimensional compact link manifold. I found one by varying a second plane of flux. The construction and bounds below were developed during exploration. No random ensemble, gap prior, time slicing or spectral extrapolation is needed.

## Finite-volume result

Take $L=4$ in all directions, four spin components, one flavor, and all compact links integrated with normalized product Haar measure. Any imposed spin twists can be absorbed into the links. Use
$$
 B=3I-\sum_j(P_j^- T_j+P_j^+ T_j^\dagger),\quad
 H=G B,\quad G=\gamma_5,\quad R=|H|,\quad Q=G\operatorname{sign}H,
$$
$$
 D_m=(1+m/2)I+(1-m/2)Q,\qquad A_m=D_m R.
$$

The positive weight on nonsingular configurations is $w_m=\det A_m=\det D_m\,|\det H|$. The sign is unambiguous almost everywhere since H has trigonometric-polynomial determinant and the flat kernel is invertible. The nonreal eigenvalues of Q pair by conjugation. For $0<m\le 2$, the singular values of $D_m$ belong to $[m,2]$.

**On this fixed torus, the vacuum-weighted second moment of the operator norm of the inverse is infinite.** This holds for $0<m\le2$ and also at $m=0$ when the inverse observable is defined on the support $w_0>0$. The partition integral is finite and positive. The first moment is finite. This is a statement about a nonlinear observable. It does not by itself diagnose a long correlation length, a photon, instability of a normalized detector probability or a charged pole.

## A reproducible witness

Number coordinates 1 to 4, each from 0 to 3. Start near unit flux through plane 12 and an interpolating flux through plane 34. On each pair $(j,k)=(1,2),(3,4)$ take trial angles $A_k=b x_j\pi/8$, $A_j=-b x_k(\pi/2)\mathbf1_{x_j=3}$ with b respectively 1 and .544770498786105. The actual reference links are the rounded Gaussian integers $Z=\operatorname{round}(P e^{iA})$ divided by their moduli, $P=2^{27}$. Thus we need no bound on transcendental function evaluation to prove existence. The arithmetic checks hold for the integers the code actually obtains. Multiply every link in direction 3 by $e^{it}$. The other independent link coordinates can vary freely in a neighborhood. A common rotation of these links gives a valid local coordinate when supplemented by their relative phases.

Write $H(t)$ for the resulting Hermitian kernel. Tildes denote the dyadic approximation using $Z/P$ instead of unit normalization. The link check $||Z|^2-P^2|<2P$ implies a radial error below $2/P$. On each axis the two opposite shifts act on complementary spin subspaces, so the operator error for H is below $8/P$ and for its derivative below $2/P$. Both first and second derivatives of the exact H have norm at most one because just one conditional unitary shift varies. On $|t|\le10^{-4}$ we have $\|H(t)-\widetilde H(0)\|<.000101$.

The code uses numerical eigensolvers and an inverse only to **propose** dyadic matrices. The following bounds are checked by integer residuals. Write $Y_0=Y/2^{20}$ for the candidate basis, and $d_0=\operatorname{diag}(d)/2^{20}$ for its proposed eigenvalues with entry 512 set to zero (one-based). The other entries consist of 511 below −.6 and 512 above .6, all of magnitude at most 8. Verified bounds are
$$
 \|Y_0^\dagger Y_0-I\|_F<.001,\quad
 \|\widetilde H(0)Y_0-Y_0 d_0\|_F<.005 .
$$

Replacing the approximate kernel with $H(t)$ changes the latter residual by at most $.000101\sqrt{1024(1.001)}$. Its new norm stays below .009. Thus $\|Y_0^\dagger H(t)Y_0-d_0\|<.001\cdot8+1.001\cdot.009<.018$. On the strict positive columns the Rayleigh quotient is above $(.6-.018)/1.001>.55$. The negative columns give the corresponding negative bound. Min-max leaves room for only one eigenvalue inside $[-.55,.55]$.

A more accurate trial vector $v$ (the code's v divided by P) has $.999<\|v\|<1.001$, $\|\widetilde H(0)v\|<10^{-6}$ and $v^\dagger\widetilde H'(0)v>.105$. Its unit normalization u has $\|H(0)u\|<2\times10^{-6}$. Hence exactly one simple eigenvalue $\lambda(t)$ lies in the central interval and its magnitude stays below .000102. The norm of the component of u away from its eigenspace is at most $.000102/.55$. The difference in derivative expectation between u and the exact eigenvector is at most twice that component norm, by the trace distance of two pure states. It follows that
$$
 \lambda'(t)>.105/1.001^2-2/P-.0001-2(.000102/.55)>.1.
$$
Thus $\lambda$ changes sign once in the interval. The strict bounds persist for nearby transverse coordinates. With index convention $-\operatorname{Tr}\operatorname{sign}H/2$, the jump is from 0 to −1.

### Checking the massless side

Let S be diagonal with signs negative for the 511 negative columns **and** the central column, and positive on the rest. For $\lambda(t)<0$, the wrong-sign projection of each trial column has norm at most the corresponding spectral residual divided by .55. Indeed the strict trial values have magnitude above .6 and the central column's wrong-sign space has eigenvalues above .55. Therefore
$$
 \|\operatorname{sign}H(t)Y_0-Y_0S\|_F\le2(.009)/.55 .
$$
For $C_0=G Y_0+Y_0S$ the checked approximate inverse T satisfies $\|T\|_F<20$, $\|C_0 T-I\|_F<.01$. This yields $\sigma_{\min}(C_0)>.99/20$. Consequently $\sigma_{\min}(D_0)>(.99/20-2(.009)/.55)/1.001>.01$, uniformly on the negative side and by continuity on a smaller open patch of transverse coordinates there. On the positive side the index enforces a zero and the vacuum weight vanishes at m=0. This sector still matters for unnormalized Grassmann insertions.

### Arithmetic scope

Dense matrix products of integer data in the verifier use separate binary64 real dot products. Before multiplication a bound on the **sum of absolute products** is checked below $2^{52}$, so ordinary binary64 dot products are exact regardless of summation order. Sparse products split one factor into base-128 limbs with checked bounds on both partial and recombined integer values. Norm comparisons sum squares as Python integers. The trial-vector residual and derivative use explicit arbitrary precision integer arithmetic. The certificate assumes ordinary binary64 arithmetic, conventional sparse and dense dot products and the displayed matrix construction. This is a numerical witness with a posteriori integer checks, not a formal proof of the linear algebra library.

## Why the second moment diverges

Use $s=|\lambda|$ on the negative side. The coordinate Jacobian is bounded above and below on a small patch. All other H singular values are at least .55 there. The bounds on $D_m$ yield $c_m s\le w_m\le C_m s$ and $1/(2s)\le\|A_m^{-1}\|\le C'_m/s$ for positive constants, also at zero mass on that side. Hence the local weighted pth moment behaves like $\int_0^\epsilon s^{1-p}ds$. At p=2 it diverges logarithmically on this patch. No conclusion about the *degree* of divergence from other singular sets is needed. A rank-one pole also forces the sum of squared matrix entries to diverge. This argument alone does not select a given displacement or a fixed gauge-invariant channel.

There is a global first-moment bound. For any invertible $N\times N$ matrix A with singular values in descending order,
$$
 |\det A|\,\|\wedge^k A^{-1}\|=\prod_{j=1}^{N-k}\sigma_j(A).
$$
Here $\|A_m\|\le14$. The bound $14^{N-k}$ suffices at fixed volume. Physical same-flavor fermionic source coefficients contain the alternating minors of the inverse, including exchange contractions. The product of two unrestricted inverse entries or the norm squared can retain two copies of one pole, whereas the antisymmetric combination cannot. A second independent valence species would require an explicit accounting of its determinant. Bounded photon observables multiplying finite source minors preserve integrability. At m=0 the unnormalized minor is a complementary minor of A defined even on a zero-determinant sector. Reweighting only inverses on $w_0>0$ can omit that sector. No volume-uniform bound or cluster property follows from these finite-dimensional identities.
