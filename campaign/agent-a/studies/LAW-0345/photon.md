# Which loops see both photon polarizations?

[Forecast](photon-plan.md) · [Quadrature](photon.py) · [Readings](photon.log)

**Only independent records retained before compression can help.** A single linear readout of two photon polarizations has rank at most one per complex Fourier mode. A second independent closed path can supply the missing row. Correlating copies of the first record cannot. This tests the physical photon, distinct from the charged matter multiplet of [the previous diamond](../LAW-0344/gauge.md).

## A null instrument in the specified cosmology

Take flat slicing with $a=-1/(H\eta)$, $H=6\times10^9$ GeV and natural units. For a free Maxwell field in four dimensions the $a^4$ in the measure cancels the two inverse metrics in the action. In temporal transverse gauge the radiative modes have conformal frequency $k=|\mathbf k|$. Choose the conformal ground state. For a known direction n and a real orthonormal transverse frame P, write the complex field amplitude as $P b\exp[-ik(\eta-\eta_0-\mathbf n\cdot\mathbf x)]$, with vacuum positive-frequency weight $\langle b b^\dagger\rangle=I/(2k)$ in unit comoving mode normalization. No scalar curvature mass or thermal conversion is inserted. This free-field reduction does not settle anomalies in the renormalized gravitational stress.

At $\eta_0=-1/H$ two rays follow opposite directions along axis j to comoving mirrors at $\pm d$ then return at $\eta_0+2d$. The difference of path integrals of A cancels the gauge endpoints and measures electric flux through a spacetime loop. Both paths are future directed. The signed subtraction occurs on return. This is an ideal conserved test current in linear response. Ordinary light does not carry electric charge. Realizing the phase with charged arms would require ultrarelativistic probes, deflection work and control of radiation. The model omits those costs. Integrated electrometer records with the same flux support would need their own synchronization and transport.

Ignoring the calibrated probe charge, the signal is $g_j(Pb)_j$. For $A=k d(1-n_j)/2$ and $B=k d(1+n_j)/2$, with $\operatorname{sinc}(x)=\sin(x)/x$,
$$
g_j=\frac{2(1-e^{-2iA})(1-e^{-2iB})}{ik(1-n_j^2)}
=2ikd^2e^{-ikd}\operatorname{sinc}(A)\operatorname{sinc}(B).
$$
The first form follows by integrating the outgoing and returning phases on both arms. The second extends continuously along the axis. The response vanishes as $k\to0$ at fixed d. The calibration only sees the conformal shape. A clock measuring the total proper echo duration instead reads $-\log(1-2Hd)/H$.

## Information lost and recovered

Collect rows of $M=\mathrm{diag}(g)P$. For two axes x and y the absolute determinant is $|g_xg_y n_z|$. For all three, if $0<kd<\pi$, every sinc is nonzero, so the map is injective in every direction. The correlated positive-frequency loop covariance is $M X M^\dagger$. A left inverse reconstructs X exactly. If $Mv=0$ a state with added noise proportional to $vv^\dagger$ fits the same loops. For axial z and x-only readout, even the entire temperature of the y mode is hidden.

* For $Hd=.1$ all nine lower-frequency cases recover both modes with three axes. The worst minimum singular value in H units is .01997664. A covariance error can be amplified by up to about 2506 in these dimensionless units. This rank test has no noise guarantee.
* For $kd=2\pi$ both axial controls lose **both** polarizations. The oblique direction still passes. Adding $d/\sqrt2$ restores rank in all twelve cases. Indeed each nonzero factor argument cannot be an integer multiple of π at both sizes. For a fixed axis one factor could vanish at one size and the other at the second. The test does not establish a universal two-size bound.
* The initial path evaluator added the two traversals instead of subtracting their integrals. The frozen analytic check caught that orientation error. Corrected direct quadrature agrees within $10^{-11}$ and all retained covariance inversions within $10^{-9}$.

The calculation requires the oriented mirrors and their common origin, a phase reference or frequency-resolved correlation apparatus, the supplied single-mode preparation, conformal support and repeated trials. Simultaneous multimode inversion, formation of these paths from the random receiver, and detector-independent selection of the conformal vacuum remain open. The same fundamental background with the same records passes. The two-size test changes the packet support before acquisition. No algorithm on a discarded polarization reconstructs an arbitrary state.

### Analytic attack on the size remedy

The two-size remedy actually fails for a specially chosen higher frequency. Take $kd=\pi(1+\sqrt2)$ and $n_x=n_y=(\sqrt2-1)/(\sqrt2+1)$, with the positive remaining z component fixed by unit norm. Then A is π and B is $\sqrt2\pi$ along x and y. Both rows disappear at both sizes. The polarization $(1,-1,0)/\sqrt2$ remains unobserved. A third size $d/\sqrt3$ suffices for exact rank for every single mode with $k>0$. Each axis has only two sinc arguments and each can hit a nonzero integer multiple of π at at most one of the three pairwise incommensurate sizes. Stack all nine rows. At least one row per axis survives, hence both transverse polarizations are accessible. Near zeros and finite sensitivity still preclude a uniform accuracy claim. This extension is analytic and followed the numerical tests.
