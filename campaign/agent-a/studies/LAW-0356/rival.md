# Can calibrated poles predict the work required to move the source?

[Independent calculation](rival.py) · [Results](rival.log) · [Prior activation geometry](../LAW-0355/variation.md)

## Design recorded before the numerical test

The identifiability reviewer was given the potential, mass and stiffness inputs, operating phase and claims about common strain. The evaluator is separate from the study implementation. Set $M=I=B=1$, $K=4$, $q=1/(2e)$, $\theta_0=\pi/2$ and use the full cubic-cell spacelike probability from 0355. Give both candidates identical fixed-source Hamiltonians at every angle, bare inertias at fixed source, a common initial classical minimum, static currents, response slopes, and all clamped spectral poles. Set the common shape strain to zero in the dynamic test.

Test a source with absolute rotor inertia ($\kappa=0$) against the same rotor with inertia relative to its return arm ($\kappa=1$). Prediction for a small prescribed harmonic source tilt at angular frequency .75 in the assigned units is a shape response ratio between .43 and .45, with no change in the poles. At $\omega^2=B\cos(a_*-\theta_0)/I$ predict an exact zero only for the relative drive. At the lowest line predict the relative model deposits less than one millionth the oscillator energy of the absolute model for the same weak pulse. Require agreement of two evaluations of the equilibrium and frequencies within $10^{-9}$ and of a direct linear pulse evolution and modal work ratio within $10^{-4}$ relative. Reject a uniqueness claim on any surviving matched pair with different transfer. No noise sample or new empirical likelihood. All numbers concern the undamped harmonic response about this minimum.

## Stable rival on the same graph

Use the given gauge-invariant loop angle a, return phase θ and shape x. Take
$$
V=\tfrac12 Kx^2+q p(x)\log[(47-2\cos a)/45]+B[1-\cos(a-\theta)].
$$
For a common strain u insert $x+u$ throughout V. Define an alternative coupling of the return arm in the kinetic energy
$$
T_\kappa=\tfrac12 M\dot x^2+\tfrac12 I(\dot a-\kappa\dot\theta)^2+\tfrac12 D\dot\theta^2 .
$$
If θ is itself released with inertia $D>0$, both forms are positive definite, with rotor block determinant ID. At prescribed, constant θ this kinetic modification is invisible even to a complete clamped quantum spectrum. Static shape force cancellation and its phase derivative are unchanged. This uses the **same physical angle a** in the determinant in both models. A coordinate change to $a-\theta$ would transform the determinant too and would not turn one experiment into the other. The two discrete choices tie on clamped calibration without any continuous fit parameter. A continuous interpolation adds one coupling. Driving a prescribed θ requires a source of work, and a released source would need D and initial data. A release experiment need not have the same eigenfrequencies as the clamped problem.

The potential is nonnegative and confining in shape. A trial at $(0,\pi/2)$ gives energy below .00661, bounding any minimum at $|x|<.058$ and $|a-\theta|<.116$ modulo a period. For $z=r e^{-4x}$, the active conditional probability is $1-(1-z)_+^2$. Its first and second shape derivatives average $-8z(1-z)$ and $32z(1-2z)$ on $z<1$, vanishing outside, without a first-derivative jump at the boundary. Hence $|p'|\le2$ and $|p''|\le32$. Together with $0\le\Gamma\le\log(49/45)$ and $|\Gamma'|\le 2/45$, $|\Gamma''|\le 2/45+4/45^2$, these ensure $V_{xx}>3.49$, $V_{aa}>.98$, $|V_{xa}|<.017$ on that rectangle. The minimum there is unique. The independent radial integral extends the 0355 density beyond separation one by subtracting three disjoint spherical caps per octant. For $1<r<\sqrt2$, each cap contributes per octant
$$
r\int_1^r (1-u)\left[\pi/2-2\sqrt{r^2-u^2}+(r^2-u^2)/2\right]du.
$$
The 12 and 48 node quadrature rules agree to the specified tolerance.

## Phase gain and independent work

Write H for the clamped Hessian, $b=B\cos(a_*-\theta_0)$, $C=H_{xa}$, $F(t)=\theta(t)-\theta_0$ and $z=(\delta x,\delta a)$. For the unit masses,
$$
\ddot z+Hz=(0,bF+\kappa\ddot F),\qquad
\frac{\delta x}{F}=-\frac{C(b-\kappa\omega^2)}{\det(H-\omega^2{\bf 1})}.
$$
Use the forced particular solution, or an adiabatically switched weak drive away from resonance. The static transfer at zero frequency coincides. At .75 the two shape amplitudes per unit angle are .00741069 and .00324209. The predicted node at .999989666 differs by only .000137 from the low pole. Even small unmodeled damping or frequency errors matter there. The slower .75 test is less sensitive to this problem. It needs a calibrated dynamic drive gain and a shape readout. An unknown frequency-dependent gain can imitate the change.

For a pulse with F and its derivative zero at both ends, project onto normalized eigenvectors $v_j$ of H. Starting at rest, the deposited energy in mode j is
$$
W_j=\tfrac12 |v_{aj}|^2(b-\kappa\omega_j^2)^2\left|\int F(t)e^{i\omega_j t}dt\right|^2 .
$$
Integration by parts twice gives the factor in parentheses. The direct time evolution for $F=\epsilon\sin^4(\pi t/3)$ on $[0,3]$ reproduces the ratios. The response at the lower line falls by a factor $7.459\,10^{-8}$ relative to absolute inertia, while the upper line gains a factor 8.678. Summing over modes gives the work left in the cell after the drive has stopped, in the limit of infinitesimal amplitude. This comparison also has a quantum version. Quantize each harmonic mode with an assigned ℏ. In a frame displaced by the classical solution, its Hamiltonian reduces to the undriven oscillator plus a time-dependent scalar. The vacuum is therefore displaced with the same excess energy, giving occupation $W_j/(\hbar\omega_j)$. This first harmonic calculation does not fix ℏ or imply that the poles are elementary particles. A classical oscillator realizes exactly the same mean energy test.

**Disposition.** Matching fixed-source poles and all static calibrations leaves the transfer to a moving source open. The driven test can select a kinetic coupling under calibrated conditions. If absolute rotor inertia in the laboratory frame is specified in advance, the rival violates that additional assumption. Time, inertia, reference phase, drive power, isolation and the frequency scale are supplied. Dimensionless work ratios leave the absolute clock and metric unresolved.
