# Does the inertia of a transition determine its moving phase?

[Forecast](boundplan.md) · [Exact and numerical checks](bound.py) · [Output](bound.log)

The physical reviewer received the preferred timelike stress perturbation and the request to connect phase, recoil and binding. I derived these checks independently of the running-coupling calculation and used synthetic directions. The input is an initially Lorentz-invariant, interacting theory with conserved total stress. Work in units c=1. Use +−−− locally in this section, normalize the preferred vector by u²=1 and take **positive Hamiltonian** variation $\delta H=\sum_i C_i\int d^3x\,u_\mu u_\nu T_i^{\mu\nu}$. A structureless particle of type i has limiting speed $1+C_i$ at this order. Reverse the coefficient sign if using a convention with opposite Hamiltonian shift. Use a common ℏ for angular phases ($h=2\pi\hbar$). Neither ℏ nor the phase preparation is derived.

## What the stress insertion fixes

For an isolated, spin-averaged level of unperturbed mass M, write $E_0=\sqrt{M^2+p^2}$ and use relativistic normalization $2E_0(2\pi)^3\delta^3$. The forward matrix element has the form
$$
 \langle P|T_i^{\mu\nu}(0)|P\rangle
 =2 A_i P^\mu P^\nu+2B_iM^2\eta^{\mu\nu},\qquad
 \sum A_i=1,\quad \sum B_i=0.
$$
Both coefficients can run and depend on the operator definition. At rest the integrated sector energy is $M(A_i+B_i)$ and the integrated spatial stress trace is $-3MB_i$. The weight $MA_i$ is the energy **plus one third of the stress trace**. This is the familiar pressure constraint in [Lorcé's decomposition](https://arxiv.org/abs/1706.05853). [Gagnon and Moore](https://arxiv.org/abs/hep-ph/0404196) already use parton momentum fractions for Lorentz-violating dispersion. For a traceless projection replace $B_i$ by $-A_i/4$ and include scalar terms separately. In the full-stress convention used below $B_i$ is free subject to its sum rule. Match the operators, coefficients and fractions at the same scale.

Define $a=\sum C_iA_i$ and $b=\sum C_iB_i$. To first order, contracting in the preferred frame and dividing by $2E_0$ gives
$$
 \delta E(p)=aE_0+bM^2/E_0,\quad
 R=M(1+a+b),\quad I=M(1-a+b),\quad R-I=2Ma.
$$
Here R is the energy at zero momentum and $E(p)=R+p^2/(2I)+O(p^4)$ defines the inertia I. Additional Lorentz-scalar mass perturbations shift R and I together. The physical references matter. Subtracting the common photon coefficient from every $C_i$ sets the photon cone to unity. A common shift changes a by that constant and leaves b invariant. It is invisible in the relative test.

For a source traveling at fixed velocity v, the phase accumulated on its trajectory uses the stationary value of $E(p)-vp$. To first order the momentum change cancels in that Legendre transform. With $\Gamma=(1-v^2)^{-1/2}$ it gives $M/\Gamma+M(a\Gamma+b/\Gamma)$. Let Δ be excited minus ground at fixed v, and $\Omega(v)=\Delta(E-vp)/\hbar$. Then
$$
 \boxed{\frac{\Gamma\Omega(v)}{\Omega(0)}-1
  =(\Gamma^2-1)\,K_X+O(C^2),\quad
 K_X=\frac{\Delta R-\Delta I}{2\Delta R}=\frac{\Delta(Ma)}{\Delta M}+O(C^2).}
$$
The slope is defined for a nonzero gap and a perturbative level shift small compared with it. The leading $v^2$ relation is **kinematic** for any regular isotropic dispersion, from $E-vp=R-Iv^2/2+O(v^4)$. The entire finite-v shape is the stronger test. A differential clock comparison $\Omega_X(v)\Omega_Y(0)/(\Omega_X(0)\Omega_Y(v))$ measures $K_X-K_Y$ times $\Gamma^2-1$ above unity. A constant, material-dependent phase scale per clock also cancels. This relation alone cannot establish universal ℏ.

The two levels have different momenta at common velocity. The coherent reference must supply their difference and the corresponding phase. Two light pulses along opposite directions can supply a timelike gap four-vector with positive frequencies $(\Delta E\pm\Delta p)/(2\hbar)$ when $\Delta E>|\Delta p|$. Their source and supports lose that energy and momentum. Use equal helicities on the two counterpropagating rays to give opposite spin projections on a common axis, or account for the missing angular momentum in the support. The net momentum and reference phase must be measured. Neither a fixed-momentum beat nor a raw emitted photon frequency measures the boxed quantity. A reversal with velocity control and two independent phase baselines is needed to test the Doppler and cycle conventions. Recoil curvatures require a separately calibrated momentum transfer, e.g. small equal and opposite light kicks with a check for interaction or trap shifts. Using untested photon momentum per cycle imports the photon action scale. [Fast optical clocks](https://doi.org/10.1038/nphys778) and [Penning-trap measurements of metastable mass changes](https://doi.org/10.1038/s41586-020-2221-0) provide distinct precedents. No such combined data were fitted here.

## Leading Coulomb example with a composite nucleus

Use two ideal hydrogenic systems, each with a point electron of mass m and point nucleus of mass N. The latter may have $c_N=\sum_i(C_i-C_\gamma)A_{iN}$ from quarks, gluons and light fields. Use the corresponding matched electron coefficient $c_e$. Independent scalar and trace terms are allowed. The calculation neglects nuclear size, magnetic and spin effects, radiative matching, retardation and recoil corrections beyond the reduced mass. It treats the center-of-mass level as narrow and resolves neither nuclear excitations nor the field of the apparatus. The Coulomb expectation values at leading order are
$$
 T_n=\frac{mN}{m+N}\frac{\alpha^2}{2n^2},\qquad
 w=\frac{N}{m+N},\qquad
 T_e=wT_n,\quad T_N=(1-w)T_n,\quad V=-2T_n.
$$
Use the symmetric gauge-invariant kinetic matter stress and Maxwell stress, subtracting isolated self energies into the matched constituent parameters. Each free constituent contributes its energy plus $2T_i/3$ to the integrated spin-two weight. For a composite constituent, the $B_i$ trace cancels even in motion because $E_i+\sum T_i^{jj}/3=A_i(E_0+p^2/(3E_0))$. The Coulomb cross term contributes energy V and integrated stress trace V, from the classical Maxwell trace identity. Thus the total stress trace is zero by the virial theorem. Individual binding contributions to $Ma$ are $5T_e/3$, $5T_N/3$ and $-8T_n/3$ times their respective raw coefficients. The last number is a binding correction to a renormalized matrix element. It need not represent a separately positive population. Summing these weights with equal coefficients gives the correct total binding $-T_n$.

In photon units this yields, within the leading binding expansion,
$$
 M_na_n=mc_e+Nc_N+\frac53 T_n[w c_e+(1-w)c_N],\qquad
 K_X=-\frac53[w c_e+(1-w)c_N].
$$
Missing Maxwell stress makes a common shift spuriously observable. The [test](bound.log) gives an error of −14/3 per infinitesimal deformation when the common direction is +7 and the photon pressure alone is omitted. This bookkeeping error is an inconsistent test control. State-dependent radiative and structure corrections are physical alternatives. See [Kostelecký and Vargas](https://arxiv.org/abs/1506.01706) on hydrogenic Lorentz tests, [Exirifard, D'Errico and Karimi](https://arxiv.org/abs/2504.10547) on electromagnetic mass, and the [2026 multiscale QED analysis](https://arxiv.org/abs/2601.11403) on trace corrections.

## A second-material forecast and its cost

Define $A_X^{\rm free}=(1-w)c_e+w c_N$. It is the mass-weighted coefficient of the separated pair. In the two-level Coulomb model $T_1=4\Delta M/3$ for $1\to2$. Linear extrapolation yields
$$
 A_X^{\rm free}
 =\frac{(R_1-I_1)/2+(4/3)\Delta R\,K_X}{R_1+(4/3)\Delta R},\qquad
 c_e=\frac{-3wK_X/5-(1-w)A_X^{\rm free}}{2w-1}.
$$
The mass-weighted and kinetic-energy-weighted rows become degenerate for equal constituent masses. For a distinct heavy mass use the first system to infer $c_e$. Given a separately supplied $A_Y^{\rm free}$ and $w_Y$, predict
$$
 K_Y=-\frac{5}{3w_Y}\big[(2w_Y-1)c_e+(1-w_Y)A_Y^{\rm free}\big].
$$
In the executable check the second free coefficient is obtained by **rest and recoil extrapolation**, using $K_Y$ from the second *inertial defect*, before comparing with the moving phase. Only the second moving reading is held out. Absolute free rest energy is an extra and difficult input. The [December 2026 proposal by Bagci, Patel and Oikonomou](https://arxiv.org/abs/2612.16222) compares Bloch spacings and redshift to infer rest energy over h under universal coupling and matched traps. Using this to verify the same universality would be circular. In addition to the idealized accuracy cost, uncertain higher-order atomic matching can dominate a small isotope difference.

The [synthetic test](bound.py) uses rational derivatives at zero deformation, mass ratios 1836 and 3670 and common Coulomb strength 1/137. At direction (2,−1,4) for electron and the two heavy constituents the clocks give −18355/5511 and −12240/3671 per ε. The inferred electron direction is exactly 2 on both. Decimal velocity solves at ±10⁻⁹ agree to within $4.1\times10^{-16}$ for the derivative in the chosen toy dispersion. This checks numerical and algebraic consistency under shared inputs. It does not predict a physical isotope anomaly.

## A surviving rival

Add only to the excited level
$$
 \delta E_{\rm extra}=\epsilon\,\Delta M\frac{(p/M_2)^4}{[1+(p/M_2)^2]^{3/2}} .
$$
It leaves both R and I unchanged. At the unperturbed $p=\Gamma M_2v$ it adds $\epsilon v^2$ to the inferred finite-speed coefficient $(\Gamma\Omega(v)/\Omega(0)-1)/(\Gamma^2-1)$. At .3 and .6 the discrepancies are .09ε and .36ε. This rival costs a state-specific dispersive operator with an assumed profile. It is a low-energy example, without demonstrated ultraviolet locality or a radiative stability proof. Two nonzero speeds at the same measured recoil calibration distinguish it. A shared fitted kinematic slope alone misses it.
