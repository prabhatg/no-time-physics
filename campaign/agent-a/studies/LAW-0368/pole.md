# A test of the exchange between moving sources

[Protocol](protocol.md) · [Several speeds](extension.md) · [Angular extension](angleplan.md) · [Lean](Work.lean) · [Z3](gates.log) · [Rational cases](angular.log)

## From spherical sources to a transverse gravitational wave

Work to first order in the response of a translation-invariant isotropic medium to a conserved flat-space stress. Use signature −+++, time units c=1. The response is a symmetric bilinear form, given here by its quadratic form. An attractive dust exchange is positive. For each distinct squared wave speed $0<w\le1$, postulate the retarded pole

$$
 \frac{Q(T)}{q^2-(\omega+i0)^2/w},\qquad
 Q=A a^2+2B a s+C s^2+D|\mathbf j|^2+E\,U:U .
$$

Here $a=T^{00}$, $j_i=T^{0i}$, $U_{ij}=T^{ij}$ and $s=\mathrm{tr}\,U$. Real amplitudes suffice for real symmetric coefficients. Equivalently use absolute squares and the real cross term for complex sources. Sum a finite number of poles. Rotation and parity, reciprocity and a **constant** numerator give these five coefficients by the two scalars, one vector and one traceless tensor. Explicit wave-vector projectors, independent instantaneous singular terms, extra source charges and dispersion are excluded. Bounded regular terms disappear upon taking the static residue. These are strong physical restrictions. No Lorentz boosts or spin-two field are postulated. A healthy interacting completion is a separate requirement.

Calibrate only the aggregate coefficients $\sum A=1/2$ by slow motion and $\sum B=\gamma/2$ by the static spatial potential. For a unit dust source the response to a probe is $A a+B s$. Light has s=a. The scalar candidate gives $(a+s)^2/2$. It therefore passes the static dust row with γ=1.

### A single speed

For light speed and a null wave along z, conservation fixes $j_z=U_{zz}=a$ and $U_{iz}=j_i$ for transverse i. Write t for the transverse stress trace and H for its traceless two by two part. With A=B=1/2 the radiation numerator becomes

$$
 R(a,t)+(D+2E)|j_\perp|^2+E\,H:H,\quad
 R=(3/2+C+D+E)a^2+2(1/2+C)at+(C+E/2)t^2 .
$$

Assume radiative positivity on conserved sources. For a simple retarded pole this is the sign of the spectral weight at positive frequency, after factoring out the positive Jacobian. Rotations around z give helicities 0, 1 and 2 respectively. Use two [conserved spherical drives](physical.md) with Fourier amplitudes normalized to F=(1,2) and H₀=(0,1) in (a,t). F is an isotropic pressure perturbation, H₀ a self-balanced radial stress. A material oscillator preparation for the latter is given in the physical audit. The spectrum and illumination of those sources have to be checked experimentally. For arbitrary w, F has t=2wa and still spans the scalar plane with H₀.

Let X, Y, Z be R evaluated on F, H₀ and their coherent sum with the same phase. Let h be the bilinear cross entry. These are normalized **weights**, requiring division by source amplitudes, phase space and radiation transfer factors. Three measured powers without that calibration would not suffice. Expansion gives

$$
 h=(Z-X-Y)/2,\qquad
 D+2=X-3h,\quad E-1=6Y-2h,\quad C+1/2=h-2Y .
$$

Thus two exact silences imply Einstein exchange because $h^2\le XY$. At finite precision $|D+2-X|\le3\sqrt{XY}$. The scalar gives $(X,Y,Z)=(8,1/2,25/2)$ and D=0. The two zero readings are **hypotheses**, not measured properties of nature. Omitting either drive or positivity permits the [explicit alternatives](gates.py). Scalar monopole radiation and the absence of a spherical gravitational wave in GR are established physics.

### Several possible propagation speeds

At $\omega=\sqrt w\,q$ conservation instead gives $j_z=\sqrt w a$, $U_{zz}=wa$, $U_{iz}=\sqrt w j_i$ for transverse i. With the two independent spherical drives silent at **each** speed, the full scalar block vanishes. The vector and tensor weights are $V=D+2wE\ge0$ and $E\ge0$. Substitution yields

$$
 C=-E/2,\quad B=wE/2,\quad A=wB-wV,\qquad
 \boxed{\sum(B-A)=\sum\big[(1-w)B+wV\big]} .
$$

If γ=1 exactly, every summand on the right vanishes. Any nonzero residue must have w=1 and V=0. The total coefficients are $(1/2,1/2,-1/2,-2,1)$. Substitution gives

$$
 Q=T^{\mu\nu}T_{\mu\nu}-(T^\mu{}_\mu)^2/2,\qquad Q_{\rm radiation}=H:H .
$$

Only the two transverse traceless components remain on shell. The retarded inverse is realized, for instance, by the linear trace-reversed metric equation $\Box\bar h_{\mu\nu}=-16\pi G T_{\mu\nu}$ in harmonic gauge. Its divergence vanishes for conserved T with zero incoming gauge violation. This is a reconstruction of the **exchange kernel**. There is no deduction of nonlinear Einstein dynamics, quantization, or a microscopic composite graviton. A Lorentz-covariant conserved local stress carrying a composite massless spin-two particle's momentum still faces [Weinberg–Witten](https://doi.org/10.1016/0370-2693(80)90212-9). The scalar has a preferred frame and lacks that particle. The gauge description of GR has no such local gauge-invariant total gravitational stress.

[The independent check](multispeed-review.md) recovers the result. It also defeats extrapolation from exact equality to finite Cassini precision. A 2 ppm calibration error can conceal E above 2000 if $w=10^{-9}$. A subluminal mode requires long settling and may face additional radiation constraints. This is a counterexample to parameter identification, with no claim that the full model survives astrophysics.

## An angular bound with finite errors

This extension arose from the slow-mode counterexample. Take a static modulation with momentum along z and transverse null stresses $T^{\mu\nu}=n^\mu n^\nu$ with $n=(1,\hat n_x,\hat n_y,0)$. These obey conservation for each Fourier component. For x the cosine between beams, their exchange coefficient is

$$
 K(x)=\sum(A+2B+C+Dx+Ex^2).
$$

GR gives $(1-x)^2$. Equal and opposite beams give 0 and 4. For a *passive linear source on a common unconstrained domain*, minus the ground-energy Hessian is a positive Gram matrix with weights $2/(E_n-E_0)$ as in [0367](../LAW-0367/order.md). A leading static residue retains this positivity. A two-beam difference has GR quadratic form −8, so entry error is at least 2. The constant scalar value 2 attains it. At six azimuths the eigenvalues are −6, −6, 0, 1.5, 1.5, 9. Negative static entries in the eigenbasis are compatible with positive **radiation**. Constraint energy, as in Gauss's law, can supply them. [Independent attacks](rival.md) preserve this distinction.

The next inequality needs **no prescribed spherical silence**. Use totals for the observables

$$
 g=K(1),\quad \delta=\sum(B-A),\quad
 m=\frac{K(-1)+2K(1/2)}3-\sum(A+2B).
$$

The 180° and 60° weights cancel the current and leave $m=\sum(C+E/2)$, the normalized trace radiation coefficient. This compares static and radiative observables only under the constant shared numerator assumption. Parallel response can also be interpolated as $[K(-1)-6K(0)+8K(1/2)]/3$, amplifying uniform errors by up to five. A fourth angle tests the quadratic assumption.

For each mode rewrite the scalar block in variables (a, **full** s) as

$$
 Y a^2+2r as+\xi s^2,\quad
 Y=A-w^2E/2+wV,\quad r=B-wE/2,\quad \xi=C+E/2.
$$

Let $L_i=(1-w_i)E_i/2+V_i$ and $L=\sum L_i$. Substituting $(a,s)=(u,u+v)$ and adding the nonnegative term $(1-w)L_i u^2$ gives a positive matrix with entries $g_i, r_i+\xi_i,\xi_i$. Summing and taking its determinant gives $h_*^2\le gm$ for $h_*=\sum(r_i+\xi_i)$. Direct expansion gives $L=g+\delta+2m-3h_*$. Therefore

$$
 \boxed{(L-g-\delta-2m)^2\le 9gm,\qquad 0\le L\le g+\delta+2m+3\sqrt{gm}.}
$$

This controls vector response and slow tensor weight without a minimum speed. It also gives $|\sum(E/2-B)|\le L+m+\sqrt{gm}$. For example, actual upper limits $g,m\le10^{-4}$ and $\delta\le4.5\times10^{-5}$ would imply $L\le0.000645$. **The angular upper limits are hypothetical.** Do not insert negative central estimates for g or m into a square root. Use a joint confidence region including calibration covariance and upper endpoints. The scalar model has L=0 but nonzero g and m, so a small L by itself cannot identify GR. Exact $g=m=\delta=0$ forces the scalar block to vanish as well.

The independent reviewer supplied the stronger shifted-matrix argument after receiving my proposed two-angle combination and the bound under both silences. [Lean](Work.lean) proves the finite-sum inequality. [Rational checks](angular.py) include the earlier slow mode. A .001 rad error at 60° shifts the inferred m by −1.15346 for that rival. Calibration errors can dominate.

### How the strongest test can fail

One design uses two broad radiation sheets with narrow disjoint z profiles. Compare the transverse impulse on a weak probe from opposite sides with source on and off, keeping source energy per area fixed. The planar static inverse of $-\partial_z^2$ has derivative $-\mathrm{sign}(z)/2$, common to the angles. Subtract the common background with a balanced modulation. Isolate the part bilinear in prepared energy densities. This requires steady illumination, energy calibration, recoil and boundary control, and the same gravitational coupling in the two carriers. Infinite sheets are Fourier idealizations. A finite return path adds stress, and a finite observation time can miss the slowest fields. No feasible sensitivity has been shown.

A regular local contact at one chosen q₀ changes K by $-g(q/q_0)^2(2x^2-1)$, preserving m and dust calibration while hiding g at q₀. [The test](angular.log) recovers a huge signal at q₀/2. Separate supports or an independently bounded extrapolation to the leading pole are essential. An instantaneous singular constraint outside the common exchange ansatz can alter the static residue with no corresponding radiative pole. Those possibilities limit the claim to the stated class.
