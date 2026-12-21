# The price of a preferred frame

[Supplement](supplement.md) · [Mean](invariant.py) · [Shell](shell.py) · [Intervals](leakage.log) · [Experimental comparisons](audit.md)

## An invariant control that can actually be integrated

Take a homogeneous Poisson sprinkling of intensity ν in flat, unbounded Minkowski space. For an ordered pair of distinct cubic vertices the expectation of $\nu^{-2}\sum_{x\ne y}F(x,y)$ is $\int dx\,dy\,F(x,y)$ by the factorial moment formula. Start with compact tests, remove coincident local terms, and prescribe invariant line functions of the separation on each pair. Take the translation invariant bulk Green function with Wick rotation defined by Euclidean proper times. This is an **embedded mean model**. The product of two prescribed lines is part of F. Inverting a random order operator and then averaging its product would introduce correlations. No assertion about that inverse is needed or obtained.

A covariant averaging law, vacuum, regulator, vertices and no boundary clock give a scalar function of $p^2$ for each scalar inverse, and $A_i(p^2)\not p-B_i(p^2)$ for parity-even Dirac matter. With a regular physical pole, mass shells are relativistic even for unequal residues and masses. For the quadratic approximation it suffices to impose a single boost with $(\cosh,\sinh)=(5/3,4/3)$ on $T p_0^2-S|\mathbf p|^2$ after rotations. It forces $T=S$ in [Lean](Work.lean). This is ensemble symmetry. A thermal state, finite boundaries, anisotropic probes or an individual sample need not obey that identity.

Test two Yukawa couplings .1 and 1/3. Set mass and smoothing scale to one. For both lines take $f(r)=\exp[-(1+r)]/(1+r)=\int_1^\infty e^{-s(1+r)}ds$. The vector part uses the Euclidean integral of
$$
 y^2 f(q^2) f((q+p)^2)(q+p)_\mu(1+\eta\hat q_0^2)
$$
with measure $d^4q/(2\pi)^4$. η=0 preserves rotations, η=1 is an intentionally anisotropic control. Differentiate at p=0. With $r=q^2$, the two diagonal gradients divided by $y^2/(16\pi^2)$ have integrand
$r f^2[1+\eta/4-2r(1+1/(1+r))d]$ with temporal $d=1/4+\eta/8$ and spatial $d=1/4+\eta/24$. Integration by parts gives T=J/2, S=J/2+ηJ/6 where
$$
 J=\int_0^\infty r f(r)^2 dr
 =\int_2^\infty (s-2)e^{-s}s^{-2}\,ds
 =0.011366248887571\ldots
$$
[Arb](invariant.log) integrates both forms through 160 in r and s−2 respectively. Beyond 160, the slower tail is bounded by $e^{-162}/162$, below the added $10^{-58}$. The preliminary upper limit 80 was inadequate for that tail allowance and was doubled. At η=0 the wave function terms are $3.59888\times10^{-7}$ and $3.99876\times10^{-6}$, with relative spatial minus temporal difference exactly zero and numerical enclosure within $1.4\times10^{-44}$. At η=1 that difference is $1.21295605\times10^{-6}$. These are low momentum gradients. No real-time positivity or front speed follows from the Euclidean smoothing. In particular this does not stabilize the [0362 inverse](../LAW-0362/README.md).

## A projected Wilson shell

Work to leading order in $g^2$, in a massless derivative expansion with soft external momentum well below the inner radius. Regulate the exchanged scalar momentum alone by $\mu<|Q_E|<\Lambda$, and define $L^2=G_N(\Lambda^2-\mu^2)$. Its variance is $(\Lambda^2-\mu^2)/(16\pi^2)$. The upper and lower radii themselves matter for logs. No physical value of L follows from the density.

Take $u=g\chi$ and $ds^2=e^{-2u}dt^2-e^{2u}d\mathbf x^2$ for the extra mediator. The minimal scalar kinetic prefactors are $(e^{4u},1)$, electric and magnetic $(e^{2u},e^{-2u})$, and symmetric Dirac $(e^{3u},e^u)$. The Dirac rescaling $\psi=e^{-u/2}\psi'$ gives $(e^{2u},1)$. Include the local quadratic expectation from those prefactors. The symmetric vierbein action here has no axial spin connection contraction for this diagonal isotropic tetrad. Assume flat one-point functions have been subtracted.

For each bubble use external $hp$, $p=(1,0,0,1)$, unit Wick momentum $Q=(it,x,y,z)$, internal $k=hp-Q$. Expand the projected numerator $N=\sum h^jN_j$. Since $N_0=0$, the coefficient from $N/(-k^2)$ is $\langle N_2-2p\cdot Q\,N_1\rangle$. Exact fourth moments and a finite stencil on eight axes plus sixteen half-coordinate corners agree within $10^{-8}$. The two routes share vertices. [Results](shell.log) in inverse $E^2$ units of $g^2$ times the variance follow.

|Field|Bubble|Local term|Sum|
|---|---:|---:|---:|
|Scalar|−4|8|4|
|Photon|0|0|0|
|Dirac, reduced|−7/3|4|5/3|
|Dirac, original|−19/3|8|5/3|

For dispersion, multiply by −1/2. Thus $\delta=v_e-v_\gamma=-5aL^2/(48\pi)$ for this prescription. The field change gives the same sum only with the contact terms. A different theory with the reduced **linear** interaction alone gives $+7aL^2/(48\pi)$. Both give the [same quartic logarithm](bridge.md). A finite independent electron kinetic counterterm can give either answer. These power terms are regulator and completion dependent. The exponential metric is a choice for the additional scalar. The full constrained gravity theory has other vertices, gauge fixing, vacuum and matching terms. No complete gravitational renormalization, gauge independence of these power terms or viable UV cutoff at the illustrative scales is claimed.

For the old forward timing model take the constant pole of [bridge.md](bridge.md). Keep the Einstein part Lorentz invariant. For the extra terms choose massless on-shell trace zero as an off-shell convention, drop redundant vertices, and omit quadratic contacts. Use Dirac $2r=P^0\gamma^0$, $2j_i=(P^i\gamma^0+P^0\gamma^i)/2$, $P=p_{\rm ext}+k$. For Maxwell use energy density and Poynting vector. The $4(j^2-r^2)$ insertion gives 8/3 and 0 for Dirac and photon respectively. Thus $\delta=-L^2(-7g_0+8V)/(48\pi)$. The [static inputs](leakage.py) include explicit rounding brackets. The inherited gate itself has no prediction for off-shell currents. Neither example computes quantum corrections to the tensor pole. We set $v_T=v_\gamma$ for that screen.

## From the same seed to clocks and matter

Run a unit Dirac speed seed relative to zero photon and gluon at 80 GeV. Use [leading QED and QCD stress mixing](rg.md) with a bottom switch at 4.5 GeV, then freeze 2 GeV coefficients. The ultraviolet transfer to 80 GeV and the freeze below 2 GeV are assumptions. Independent electron–muon and d–s perturbations retain .988082 and .695750 of their initial differences in the central run. A universal shift is unobservable. The bottom matching projection even hides a nonzero direction. Gauge interactions alone do not force equality over this range.

The [combined run](transfer.log) gives relative lepton response .952348742 and composite .446720807 using synthetic fractions (.01,.49,.33,.17) for photon, gluon, u, d. The [binding analysis](bound.md) uses the kinetic stress including Maxwell pressure. In the leading unpolarized Coulomb model the moving transition coefficient is $K_l=-5[w_l c_l+(1-w_l)c_N]/3$ in photon units, $w_l=M/(M+m_l)$. For a common nucleus and equal lepton shifts, eliminate the nucleus by
$$
 c_e=-\frac35\frac{(1-w_\mu)K_e-(1-w_e)K_\mu}{w_e-w_\mu}.
$$
With M=1836 and lepton masses 1 and 206.77, the two coefficients −1.58678916 and −1.50194813 recover .952348742. A 10% increase in the second nuclear response biases it by −.0000244494 of the seed. A distinct [rest and recoil test](bound.md) predicts a held-out moving phase but a fourth-power dispersion rival evades the low-speed calibration. Finite nuclear size, radiative shifts, different wavefunctions and a nonperturbative hadronic matching are absent. This is a proposed consistency check. There are no measured isotope anomalies here.

For a thermally occupied massless mode at fixed static susceptibility, the symmetrized variance per susceptibility in the observer's coordinates is $\omega\coth(\gamma_u(1-u)\omega/(2T))/2$ for propagation parallel to the bath velocity. At T=1 and frequencies 1,3 this gives 1.08198 and 1.65719 at rest, 1.08308 and 1.65778 at .0012. A moving bath alone produces directionality in an invariant theory. Reversing the apparatus and changing the bath independently is necessary. The luminal free scalar quanta in a dilute isotropic gas have $p=\rho/3$. They cannot provide pressureless cold matter in that regime. A massive sector, nonlinear condensate or initial abundance needs more input. A single homogeneous volume subtraction in 0371 says nothing about the naturalness of Λ or the renormalization of all preferred operators.
