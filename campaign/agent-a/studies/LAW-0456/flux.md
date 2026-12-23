# What opposite local rotations can and cannot confine

## A different realization of the signs

In the [lump](lump.md) the rotating coordinate is global. In this branch gauge it under $U(1)_X$. With a neutral electroweak Higgs and left doublets, take the following fields for each full generation, including a right-handed neutrino.

|Field|$u_R$|$d_R$|$\nu_R$|$e_R$|$S_u$|$S_d$|
|---|---:|---:|---:|---:|---:|---:|
|X|1|−1|1|−1|−1|1|

Color anomaly cancellation imposes $u+d=0$. The $Y^2X$ condition is $4u+d+3e=0$ and the mixed gravitational condition $3u+3d+\nu+e=0$. Hence this assignment is unique up to normalization **within this generation-universal, right-handed, no-other-fermion class**. $SU(2)^2X$ is zero, $YX^2=2u^2-d^2-e^2=0$, $X^3=3u^3+3d^3+\nu^3+e^3=0$. The electromagnetic trace of opposite rotations cancels only with the charged lepton. Ordinary SM anomalies are unchanged. $X=2Y-(B-L)$ on fermions. The kinetic mixing trace $\sum Y X=4$ per generation is nonzero, so zero mixing at every scale is not protected. A global phase with these right-handed signs shares the linear anomaly cancellation but has no reason to lock to a metric lapse.

The effective Yukawa operator $\bar Q_L\tilde H Y_u u_R S_u/\Lambda$ and its down, neutrino and charged-lepton partners give masses $m_i=|y_i|v_H v/(2\sqrt2\Lambda)$ for singlet radii $v/2$ and Higgs radius $v_H/\sqrt2$. The singular values $y_i$ remain inputs. If equal they fail the charged-lepton ratios. Even the operator choice needs a rule since $S_d^*$ has the charge of $S_u$. Write
$S_u=(v/2)e^{i(\phi-\beta)}$ and $S_d=(v/2)e^{i(\phi+\beta)}$ in vacuum. The kinetic term contains $v^2[(\partial\phi)^2+(\partial\beta-g X)^2]/2$. The mass of the vector is $gv$. Physical gradients involve the covariant combination. A pure $\beta$ gradient can be canceled by $X=\partial\beta/g$ and gives no long-range axial signal or observable clock. A phase shift with winding has a distinct core test below.

## The strong-CP test

For the stated operators
$$
\bar\theta=\theta_{\rm bare}+\arg\det(Y_uY_d)+6\phi\pmod{2\pi}.
$$
Every $\beta$ cancels exactly, even with arbitrary flavor mixing. Turning off $\phi$ leaves an arbitrary constant. On integrating out a heavy quark its mass phase becomes a threshold contribution to the low-energy angle. Dropping it by hand gives a spurious light-flavor anomaly. The opposite rotation protects against a **change** in the strong phase from that coordinate. Setting the total angle to zero needs something else.

A shift symmetry for the common coordinate could give a Peccei–Quinn axion with $a=v\phi$, $f_a=v/6$, QCD potential minimized at $\bar\theta=0$ and $E/N=8/3$ for these common fermion signs. The photon anomaly weight per generation is $3(4/9+1/9)+1=8/3$ and the color weight is one. The gauge-invariant angle $2\phi$ has period $2\pi$, so there are three distinct QCD minima. A global common winding risks domain walls. A pure local winding has none. QCD susceptibility, cosmological history and the absence of other large phase potentials are needed.

**A protection obstruction.** An additional Abelian rephasing must allow full-rank up and down Yukawa operators. For one allowed determinant permutation in each sector sum the charge equations. The Higgs terms cancel. One obtains
$$
3(Q_{S_u}+Q_{S_d})=\sum_i(2Q_{Q_i}-Q_{u_i}-Q_{d_i}).
$$
The right side is its mixed color anomaly in fundamental-integer units. If it vanishes exactly or modulo $N$ for a discrete symmetry, $(S_uS_d)^3$ is invariant. This proof allows family-dependent charges and texture zeros. It assumes the two specified degree-five Yukawa structures, no extra colored sector, no compensating anomaly mechanism, and the stated modular rule. A new non-Abelian sector or different UV completion needs its own audit.

Already $X$ alone allows $-b_2 S_uS_d+{\rm h.c.}$ and its square. For a small independent torque from that bilinear, $|\delta\bar\theta|\simeq |b_2\sin\delta_2|v^2/(6\mathcal X)$. Even if a further symmetry removes both low harmonics, $-c_6(S_uS_d)^3/M^2+{\rm h.c.}$ contributes a torque of magnitude $|c_6\sin\delta_6|v^6/(32 M^2)$ per unit strong angle. Here $\delta_i$ are the phases at the aligned minimum and $\mathcal X=(0.07544\ {\rm GeV})^4$ from [QCD susceptibility](https://arxiv.org/abs/1812.01008). For small misalignment the old $10^{-10}$ budget requires
$$
|c_6\sin\delta_6|<32\mathcal X M^2 10^{-10}/v^6.
$$
With $M=2.435\times10^{18}$ GeV an order-one perpendicular torque requires $v<9.22$ TeV. When the extra torque dominates the expansion fails and the minimum is generically displaced by order unity. Existence of the operator does not determine its coefficient. CP alignment, further dynamics or an extremely small coefficient can evade the bound.

**Threshold audit.** The relevant infinitesimal shift is $\operatorname{Im\,Tr}(M_u^{-1}\delta M_u+M_d^{-1}\delta M_d)$ plus any change of the bare angle. A permitted second up Yukawa proportional to $i10^{-8}Y_u S_d^*$ gives $3\arctan(10^{-8})$ at the original common-phase zero. This exceeds the budget by a factor of 300 before any compensating relaxation. With an otherwise free axion a *constant* shift can relax. An independent breaking potential obstructs that relaxation. Anomaly cancellation does not bound the Yukawa thresholds, radiative singlet potential or electroweak matching. The proposed symmetry therefore fails to guarantee $|\bar\theta|<10^{-10}$ in the full theory. We do not claim an unavoidable measured EDM.

## Magnetic string

Set $\Psi=(S_u^*,S_d)$, $\rho=\Psi^\dagger\Psi$, $\xi=v^2/2$, $D_i=\partial_i-ig X_i$. The two components now have the same charge. Choose a critical potential $g^2(\rho-\xi)^2/2$ plus positive modulus-difference cost. Assume the common-phase potential is nonnegative after vacuum subtraction, vanishes on the aligned branch at all radii and is regularized at $\rho=0$ by a vanishing envelope. This core completion is an assumption. With no kinetic mixing the transverse energy for positive winding is
$$
T=\int d^2x\,[|(D_1+iD_2)\Psi|^2+\tfrac12(B-g(\xi-\rho))^2+V_{\rm extra}]+g\xi\int B.
$$
With flux $2\pi n/g$, equal radii, opposite original phases and constant common phase, the two squares can vanish. Thus $T_n=\pi v^2 |n|$ on this Bogomolny branch. The usual radial equations in $x=gvr$ are $f'=(n-a)f/x$, $a'=x(1-f^2)/2$. This gives a finite transverse energy and a scale $1/(gv)$. A long string confines **inserted magnetic endpoints** with energy $T_1 L$ before any allowed breaking. There is no magnetic monopole in the stated Abelian matter list. Electric charges are screened. There is no derivation of the non-Abelian color string in [0313](../LAW-0313/README.md). A closed featureless string contracts under tension. Tangential sliding is a relabeling. Stabilizing it with current requires a carrier and the stresses of [0451](../LAW-0451/README.md).

**A joint prediction.** If the common direction is protected and the critical point is real, $T_1=36\pi f_a^2$, $m_a^2 T_1=36\pi\mathcal X$ in the light QCD limit and $T_1g_{ae}^2=\pi m_e^2$ for the tree-level electron coupling. Test the string, the axial coupling and the force normalization independently. They are not three independent predictions after fitting $v$.

* At a trial hadronic tension 0.18 GeV², $v=0.2394$ GeV. Inserting a measured top scale around 172 GeV and $v_H=246$ GeV forces $\Lambda\le1.52$ GeV if $|y_t|\le4\pi$. A perturbative heavy-operator origin valid at the top scale fails. Do not apply light-axion or stellar formulas in this regime.
* For an independently light free-streaming axion, [a three-cluster analysis](https://arxiv.org/abs/2609.08504) quotes $g_{ae}<1.49\times10^{-13}$ at 95%. Conditional on this model it requires $v>3.43\times10^9$ GeV, $m_a<9.96$ meV and $T_1>3.70\times10^{19}$ GeV². The corresponding dimension-six tolerance is below $3.78\times10^{-34}$. [A separate 27-cluster analysis](https://arxiv.org/abs/2608.04801) reports $3.8\times10^{-14}$ and would tighten the tolerance to about $1.04\times10^{-37}$. These are alternate stellar recasts, with no joint likelihood. They do not exclude every intermediate mass or trapping model.

## Gravity, mass and what the observer reads

A long straight string with energy per length equal to its tension has vanishing exterior Newtonian lapse force. With a supplied Einstein action, vanishing transverse stresses, no cosmological term and $ds^2=-dt^2+dz^2+dr^2+C(r)^2d\vartheta^2$, $-C''/C=8\pi G\,\mathcal E$. Integrating from $C'(0)=1$ gives the subcritical deficit $\delta=8\pi G T_1$ when a regular solution exists. The ordinary integer-charge Wilson phase outside is $e^{2\pi i n q_X}=1$. A transported tangent can detect the deficit. It measures an angle, not an absolute radius. Kinetic mixing can add an electromagnetic phase and shift the critical coupling. The exterior supplies neither an internal tick nor a $1/r$ particle potential.

If instead the Einstein coefficient is proportional only to $\rho$, it vanishes on the symmetric core. In the constant-Planck frame the angular radius then stays finite even as both fields vanish. For a regular axis and gauge potential the angular energy integral contains $\int dr/r$ for nonzero winding. A singular transformation cannot justify importing a regular weak-gravity string. Another order parameter or an independent kinetic coefficient is needed. This is a restricted obstruction for that core and regular-frame assumptions.

A hypothetical straight open string with massless ends rotating transversely at rate $\Omega$ gives $E=\pi T/\Omega$, $J=\pi T/(2\Omega^2)$ by integrating the relativistic energy and angular momentum. Thus $E^2=2\pi T J$. With the trial tension the slope is 0.884 GeV⁻². This is [standard rotating-string mechanics](https://arxiv.org/abs/1402.5603), conditional on the missing endpoints. A massive end obeys $T(1-\beta^2)=m_{\rm end}\Omega\beta$. Endpoint energy and field energy must both be included. Neither this relation nor the BPS bound selects the electron mass.

## An independent nonlinear falsifier

Let $y=1-\rho/\xi$. Replace the radial term by $g^2\xi^2[y^2+\epsilon(y^4-b y^5)]/2$. For the tested coefficients this is nonnegative for $y\le1$, and it agrees through third order at vacuum. The first slope in $T_n/(\pi v^2)$ is $I_{n4}-b I_{n5}$ with $I_{np}=\int x(1-f_n^2)^pdx/4$ at the critical profile. Choosing $b=I_{14}/I_{15}$ leaves $T_1$ unchanged to first order and shifts the double-flux work by −0.03144 per unit $\epsilon$.

[Independent radial calculation](vortex.py) and [values](vortex.log) refit only the single vortex for each nonlinear rival, then hold out the pinned double vortex. At $\epsilon=1$, $b=1.26833555$ matches $T_1/(\pi v^2)=1$ and gives $(T_2-2T_1)/(\pi v^2)=-0.03272464$ against zero. At $\epsilon=0.5$ the work is −0.01602734. Two boundaries and tolerances give agreement better than $10^{-7}$. These are constrained radial solutions. Unrestricted core splitting, competing phases and quantum corrections need separate tests.
