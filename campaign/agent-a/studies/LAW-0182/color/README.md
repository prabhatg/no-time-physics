# Grounded color • an apparent screening signal without mobile matter

The short string can lose to two strings ending on opposite walls even in a strictly confining electric model. A **second** false positive survives matching the endpoint sector. Two static strings ending on the same wall and sharing a path have a calculable octet energy deficit of $x\ln(9/8)$ per transfer step. Neither observation requires a mobile bound state. The SU(3) continuation also loses the Abelian reader's linear singlet response.

Independent challenge to the [parent design](../protocol.md), using its supplied geometry and the [previous kernel](../../LAW-0181/color/README.md). [Freeze](protocol.md) · [checks](color.py) · [output](color.log) · [Lean](Bound.lean). Run `bash replay.sh` with Lean 4.19.0 and parent Python requirements. The endpoint recoupling fractions below are exploratory. The independent-column reduction and the Gaussian rival bracket interpretations. Neither samples the interacting color determinant.

## The grounded charge changes what a detector can see

Keep the proposed one Wilson fundamental with missing outer hops and one complex fundamental per face, both at mass m. Parallel boundary links are fixed to the identity. Constant rotations of each entire boundary preserve them. With gauge transformations fixed there, these rotations give an exact global $SU(3)_l\times SU(3)_r$ symmetry, also after tracing out the fermion. No boundary color-breaking state or external color reference is assumed. Write P for a through line from left to right and S for transport from a layer to the left frame. Under these symmetries

$$
 P\mapsto g_l P g_r^\dagger,\qquad S\psi\mapsto g_l S\psi.
$$

The latter is invariant under interior changes of gauge and admits a transverse momentum. Its two-point function can contract left indices between insertions. A product of any number of through lines and conjugates has zero **diagonal** triality. It cannot create this single fundamental. An adjoint source has zero triality and requires a different test. A direct neutral string and a pair of strings ending on opposite walls in the fundamental carry different independent center charges. For octet ends the full group orthogonality replaces the center test. These restrictions assume the boundaries retain their separate symmetries. A wall reservoir that exchanges color would change the experiment.

For the link reader $V=P(y)P(y+1)^\dagger$, take $V=e^{itH}$ with H traceless Hermitian. The coefficient of t in $\mathrm{Im}\,\mathrm{tr} V$ vanishes identically. For $H=\mathrm{diag}(1,1,-2)$ the odd trace starts at $t^3$, the even deficit at $3t^2$, while $\mathrm{Im}\,\mathrm{tr}(HV)$ starts at $6t$. A single adjoint component needs a frame. A sum over matched adjoint components at two insertions probes this representation without selecting one orientation. U(1) gives $\sin t$ directly. Near any common locked P the small waves transform under the unbroken diagonal SU(3) as an octet. A singlet has no single-octet matrix element. This does not exclude a singlet particle.

**Held-out Gaussian control.** Take independent free massless components on the plane with $E(n)=2\operatorname{asinh}\sqrt{\sum_i\sin^2(\pi n_i/L)}$. At leading order each leg of the y difference must have nonzero y momentum modulo L. Enumerating all partitions of the same total p gives the following minimum sums of transfer energies. The cubic trace has a nonzero symmetric tensor as witnessed by H. Contractions cannot produce an octet from a singlet.

| L | p | one | two | three |
|---:|---|---:|---:|---:|
|4|(1,0)|1.3170|3.0797|3.9509|
|4|(1,1)|1.7627|3.3804|4.3967|
|6|(1,0)|0.9624|2.5292|2.8873|
|6|(1,1)|1.3170|2.7252|3.2418|

These are vacuum thresholds for the leading operators. Thermal differences and interactions can change finite-period spectra. With continuous plane momenta, collinear sharing gives the same limiting slope for any multiplicity at small p with a y component. Slope alone cannot count particles. At increasing L and fixed W, test the adjoint correlator, a twist stiffness and the long-distance through-line correlator together. In a locked phase a nonzero asymptotic through correlation and stiffness should persist alongside a soft adjoint mode. Finite-volume symmetry averaging forces the one-point function to zero in both phases.

## Exact electric rival

Retain only temporal x plaquettes, remove sea propagation and use static external charges. This is a different dynamics with independent columns and vacuum transfer, leaving the same reference planes and weights on retained faces. Let $h=8\operatorname{asinh}(m/2)$ and $r=e^{-h}$. The integrated weight is proportional to $|\det(1-rU)|^{-2}$. The normalized SU(3) convolution eigenvalue on (a,b) is $r^{a+b}/D_{ab}$ with $D_{ab}=(a+1)(b+1)(a+b+2)/2$. Thus the per-link negative log eigenvalues are

$$
 E_1^{U(1)}=h,\qquad E_F=h+\ln3,\qquad E_8=2h+\ln8.
$$

At m=.1 these are .399834, 1.498446 and 2.879109. At .4 they are 1.589521, 2.688133 and 5.258483. Each through fundamental costs $W E_F$. A relative reader on two different columns costs $2W E_F$ in both odd singlet and adjoint projections since every constituent link carries F or its conjugate. Correlations between disjoint through columns vanish and the spectrum is flat in parallel momentum. The W=2 relative gap at .1 is 5.993783. An anchored static charge at x costs $xE_R$ on the left or $(W-x)E_R$ on the right. Only the minimum over both sectors is symmetric in the nearer wall.

Place R and its conjugate at $x<y$, with $d=y-x$ and $z=W-y$. A flux eigenstate has segment energies per link A,B,C allowed by fusion at the two sources. At either source the adjacent costs sum to at least $E_R$. For F or Abelian unit charge this follows from the lightest nontrivial flux. For the octet a trivial side forces the other side to be octet. Two nontrivial sides cost at least $2E_F>E_8$. Put $p=\min(x,d)$ capped at $\min(d,x+z)$ and $q=\min(d,x+z)-p$. The counts obey $p\le x,q\le z,p+q\le d$. Hence

$$
 xA+dB+zC\ \ge\ p(A+B)+q(B+C)\ \ge\ \min(d,W-d)E_R.
$$

Either the direct flux $(0,E_R,0)$ or the two outer fluxes $(E_R,0,E_R)$ attain this bound. Lean checks the allocation at every width and the inequality and attainment with integer costs. The displayed argument extends the same allocation to reals. Z3 checks the real normalized split using $u=\max(0,1-B/E_R)$ as a lower bound on both outer costs in units of $E_R$, plus triality exclusions and the dimension bound. Python independently fuses labels through $F,\bar F$ and $8=F\otimes\bar F-1$ with incoming labels through 8 per index, testing 29 single and 90 distinct pair placements per representation and mass. W=2 has only one interior layer.

At $W=12,x=1,y=11$ the fundamental minimum is 2.996892 at .1 while the direct string costs 14.984458. Their transfer cross term is zero by separate wall symmetry. A direct Wilson loop in this reduction retains its area exponent $d\,t E_R$. Inferring string breaking from the lower envelope would be wrong.

## Binding versus common flux

For two left strings at distinct transverse positions the disconnected cost is $(x+y)E_F$. Project their left indices onto either the singlet or octet. On the same column the shared x links instead carry $F\otimes\bar F=1\oplus8$, so the two exact energies are $d E_F$ and $d E_F+x E_8$. A normalized uniform trace over the nine initial color pairs gives weights 1/9 and 8/9 by projector rank. For $x=1,y=2$ at .1 the separated, coincident singlet and coincident octet energies are 4.495337, 1.498446 and 4.377554. The singlet fraction of this correlator rises from .690 at one step to .999 at three. The octet deficit $x(2E_F-E_8)=x\ln(9/8)$ survives the .4 control exactly. U(1) cancels all shared flux and has no octet branch.

For mobile matter compare the pair level with $\min_k[E_{Q,l}(k)+E_{\bar Q,l}(p-k)]$ at matched momentum, width and wall representation, including annihilation and other lighter allowed channels. Vary the string dressing, resolve the two color projections and increase W and L separately. A wall-independent moving level below all open thresholds would merit a binding test. Dynamical fundamental matter can neutralize a fundamental source, whereas adjoint gauge excitations alone preserve triality and can screen an adjoint. This reduction has neither sea screening nor transverse gluon dressing. The full phase, bound levels and limiting speeds remain open. Transfer steps supply Euclidean duration labels and the slab supplies spatial distances independently. These records allow a fundamental metric throughout.

## B extension • finite coupling and adjacent loop transport

Following Agent B's review of #397, separate the face input $m_{sq}=.10652$ from $m_f=.1$. This adds a parameter. [Finite-coupling plan](finite.md) · [follow-up motion test](hop.md) · [implementation](finite.py) · [log](finite.log). These three reductions share the couplings at which they are evaluated. The pure gauge open patch and the free bulk determinant do **not** constitute a color simulation of the grounded sea ensemble.

**Strip and positivity.** With $h=8\operatorname{asinh}(m_{sq}/2)$ and $r=e^{-h}$ the electric strip tensions above give

| $m_{sq}$ | $E_F$ | $E_8$ | ratio | Grassmann convolution on F |
|---:|---:|---:|---:|---:|
|.1|1.498446|2.879109|1.921397|−.133293|
|.10652|1.524491|2.931199|1.922739|−.130528|
|.33|2.412695|4.707607|1.951182|−.068047|
|.4|2.688133|5.258483|1.956184|−.055048|

The ratio $2-\ln(9/8)/E_F$ stays below 2 for every positive mass. The Casimir ratio 9/4 fails for this strip. A Grassmann copy inverts the bosonic weight. Expanding $\det(1-rU)=1-r^3-r\chi_F+r^2\chi_{\bar F}$ times its conjugate gives the F coefficient $(1-r^3)(r^2-r)-r^3$, divided by $3[(1-r^3)^2+r^2+r^4]$ for the normalized eigenvalue. Z3 excludes a nonnegative numerator for $0<r<1$. A through line with an odd number of links is an allowed negative mode in a grounded strip. Excluding this choice of determinant does not determine all possible microscopic statistics.

**Temporal and magnetic factors together.** Use an open spatial patch of one or two elementary squares with all vertices gauged and infinite transfer time. No wall or sea here. Haar gauge fixing on a spatial tree leaves independent loop variables U,V up to common conjugation. Write $k=(1-r^2)|\det(1-rU)|^{-2}$, normalized to unit Haar mean. Let E denote the product of normalized temporal convolutions on links, M multiplication by the product of spatial k factors. Use the positive symmetric transfer $T=E^{1/2} M E^{1/2}$, whose nonzero spectrum equals that of $M^{1/2}E M^{1/2}$. All matrix elements below refer to the former ordering. The constant wavefunction 0 and oriented characters $L=\chi_F(U),R=\chi_F(V),D=\chi_F(UV)$ have norm one. D is the outer rectangle, with the common edge canceled. Their E eigenvalues are respectively $1,\lambda^4,\lambda^4,\lambda^6$ with $\lambda=r/3$.

Since $\int k(V)V\,dV=\lambda I$, $\int k(U)|\chi_F(U)|^2\,dU=1+r^2$ and $\int k(U)\chi_F(U)\,dU=r$, one obtains

$$
 T_{00}=1,\quad T_{L0}=\lambda^2r,\quad T_{D0}=\lambda^3r^2/3,\quad
 T_{DL}=\lambda^6(1+r^2).
$$

Thus $T_{DL}-T_{D0}T_{0L}=\lambda^6=.0001065446$ for the B mass. In contrast $T_{RL}=T_{R0}T_{0L}$ at one step. A loop grows to a rectangle. Can it actually move after subtracting the contribution that factorizes?

**Two-step test.** Set $S=T^2$. Define $Y_A=r^{a+b}$ for representation $A=(a,b)$, $X_A=\sum_{B\subset A\otimes\bar F}Y_B$, counting multiplicity, and $\lambda_A=Y_A/D_A$ with $D_A$ its dimension. The two functions Y and X are the character coefficients of $k$ and $k\chi_F$. In the intermediate basis $\chi_A(U)\chi_B(V)$ the six external link integrals impose matching A,B across the step and supply $\lambda_A^3\lambda_B^3$. On the common link the opposite orientations insert a single shared group increment g with density k. Haar integration over the outer links contracts the two representations into normalized traces. The surviving factor is

$$
 K_{AB}=\int k(g)\frac{\chi_A(g)\overline{\chi_B(g)}}{D_A D_B}\,dg
 =\frac{\sum_C N_{A\bar B}^{C}Y_C}{D_A D_B}.
$$

This computes matrix elements between product characters. There is no assumption that they span the shared-edge Hilbert space. Put $u_A=\lambda_A^3Y_A^2$, $v_A=\lambda_A^3 X_A Y_A$. Then

$$
 S_{00}=u^t K u,\qquad S_{0L}=S_{R0}=\lambda^2 u^t K v,\qquad S_{RL}=\lambda^4 v^t K v.
$$

K is a Gram matrix with strictly positive density. The character expansions converge absolutely and u,v are independent since $X_0/Y_0=r$ and $X_F/Y_F=(1+r^2)/r$. Strict Cauchy gives **positive** $S_{RL}-S_{R0}S_{0L}/S_{00}$ at every finite positive mass. Disjoint plaquettes replace K by $\lambda_A\lambda_B$ and give zero exactly. This is a connected amplitude with constant boundary wavefunctions, neither a probability nor a subtraction of the interacting ground state.

At .10652 the raw amplitude .000969862924 leaves **.000000026199** after subtraction. Cutoffs $a+b\le6,10,12$ agree to the quoted digits. A uniform bound on the discarded part of each bilinear follows from $|K_{AB}|\le1$, $X_A\le3Y_A/r$, and $D_A\ge D_{a+b,0}$. For cutoff N and $q=r^5$ it is
$$
 2(3/r)^2\,\frac{q^{N+1}[N+2-(N+1)q]}{(1-q)^4 D_{N+1,0}^3}.
$$
At 12 this is below $7.2\times10^{-16}$. The proof of strict positivity is independent of floating-point subtraction.

**One-square spectrum.** On one square the character basis is complete. The magnetic matrix $M_{AB}=\sum_C N_{\bar A B}^C Y_C$ and the diagonal electric eigenvalues $\lambda_A^4$ give vacuum eigenvalue 1.00193593. Gaps from the leading excited states even and odd under conjugation are 5.591054 and 7.153906. The code builds tensor products recursively by inverting multiplication by F and checks dimensions. To control the truncation replace E by its cutoff in $M^{1/2}E M^{1/2}$. The discarded positive operator has norm at most
$$
 \|k\|_\infty\max_{a+b>N}\lambda_A^4
 =\frac{1+r}{(1-r)^5}\left(\frac{r^{N+1}}{D_{N+1,0}}\right)^4.
$$
Minimax brackets each sector eigenvalue between its truncated value and that value plus the bound, $6.48\times10^{-14}$ at cutoff 10. This controls omitted representations only. The eigenvalue solver uses double precision. A one-square transfer gap cannot decide a bulk mass gap or speed.

**Screening test.** In infinite flat bulk perturb the x link by $e^{iA_x H}$ at transverse momentum q along y with $H=\operatorname{diag}(1,-1,0)/2$. At quadratic order the three color eigenvalues weight the same unit-charge Hessian by $\operatorname{tr} H^2=1/2$. Hence the local face stiffness is $[2(\cosh h-1)]^{-1}=5.430923842$. For the Wilson part we use the [LAW-0181 Hessian](../../LAW-0181/hessian.py) algebra, evaluating the two propagators separately at $p\pm q/2$ and subtracting the zero mode that cancels the contact. Specifically $M_\pm=m_f+\sum_i(1-\cos p_{\pm,i})$, $s_\pm=\sin p_\pm$ and the bubble integrand without the spin and color factor is
$$
 B(q)=\frac{2\sin^2 p_x(M_++\cos p_x)(M_-+\cos p_x)-M_+M_--s_+\cdot s_-}
 {(M_+^2+s_+^2)(M_-^2+s_-^2)}.
$$
The addition $2\int[B(q)-B(0)]/[4\sin^2(q/2)]$ with normalized Brillouin measure is .02109964, .01906598, .01108878 at q=.025,.2,1. The 32 and 48 point per axis estimates agree within $6\times10^{-8}$ and the independent contact cancellation is below $10^{-7}$. This is a screening tendency of the carrier determinant, increasing infrared inverse stiffness. The induced face is local at this order. Gauge fluctuations are missing from this Hessian, so the sign of the full running and any antiscreening are undetermined. This test neither installs a separate bare color action nor explains the independent square mass. Both spatial links and Euclidean transfer counts remain supplied.
