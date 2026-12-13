# Three pulses from one action

## Exact nonlinear solution

Use unit transverse area and the determinant theory of [the guide](selection.md). Take incoming vector profiles F leftward and G rightward, with $f=F'(s), g=G'(r), p=|f|^2, q=|g|^2, Z=f\cdot g$. Let $A(s)=\kappa\int_{-\infty}^s p$, $B(r)=\kappa\int_{-\infty}^r q$. The incoming labels s and r are coordinates used to solve the wave equations. They are never observer inputs.

$$u=t+x=s+B(r),\qquad v=t-x=r+A(s),\qquad\phi=F(s)+G(r).$$

Assume bounded profiles with $\kappa^2\sup p\sup q<1$ and regular positive branch. The Jacobian is $J=1-\kappa^2pq$ and substitution of one coordinate into the other is a contraction. Direct inversion gives

$$\phi_u=(f-\kappa p g)/J,\qquad\phi_v=(g-\kappa q f)/J,\qquad
\sqrt{1-2\kappa X-\kappa^2Y}=(1-2\kappa Z+\kappa^2pq)/J.$$

The field equation in these coordinates follows by writing $A_0=\mathcal L_{\phi_u}/2,\ B_0=\mathcal L_{\phi_v}/2$. Substitution gives $A_0\,dv-B_0\,du=-f\,ds+g\,dr$, an exact differential. Thus the Euler–Lagrange currents are closed, even across piecewise linear packet edges in the weak sense. [Symbolic calculation](action.py) checks the vector identities using the Gram entries. The solution includes backreaction on both packets. Orthogonal incoming polarizations are allowed.

After a complete crossing every F packet is translated by $\kappa I_G$ and every G packet by $\kappa I_F$, with $I_F=\int p\,ds$ and $I_G=\int q\,dr$. Their outgoing shapes, energies, integrated momenta and polarization directions before extraction are preserved. At a matched detector taking a fraction η the field amplitude in its output is multiplied by $\sqrt\eta$ with the assumed unchanged mode impedance. The injected and detected packets have opposite momenta for opposite propagation. There is no net asymptotic momentum change of either traveling packet relative to its own incident momentum. The launchers and absorbers still receive impulses.

**Composition.** For separated, same-direction pulses the energy is the sum. Reversing the order of F₁ and F₂ leaves G's delay unchanged while changing the time when a tagged packet arrives. The [swap test](swap.csv) recomputes crossings after exchange. If two profiles overlap, $|f_1+f_2|^2$ contains $2 f_1\cdot f_2$. [Coherent overlap controls](composition.csv) cover cancellation, orthogonality and reinforcement. Use the actual combined energy, including the work of preparing it. Even perfectly additive delays do not select one coupling. A direct sum of sectors or symmetric pairwise delay coefficients also composes. The common-cone requirement is doing independent work.

## An independent quantity to measure

Let ρ, M and T denote energy density, energy flux equal to momentum density, and longitudinal momentum flux. Direct constitutive differentiation gives

$$\rho=\frac{p+q+2\kappa pq}{J},\quad M=\frac{q-p}{J},\quad T=\frac{p+q-2\kappa pq}{J}.$$

The two currents $\rho\,dx-M\,dt$ and $M\,dx-T\,dt$ reduce respectively to $p\,ds-q\,dr$ and $-p\,ds-q\,dr$, proving conservation. Define the **longitudinal difference** $\tau=\rho-T$. It is the negative mixed-index trace for signature (−,+), and excludes transverse stresses in higher dimensions. The action implies

$$\tau=\kappa(\rho T-M^2)=2\kappa\,\partial_\kappa\mathcal L=\frac{4\kappa pq}{J}.$$

Here the derivative holds physical field gradients fixed. The middle identity also follows from scaling the invariants. Since $dt\,dx=J\,ds\,dr/2$ in absolute measure, the complete interaction satisfies

$$\boxed{\int \tau\,dt\,dx=2\kappa I_F I_G=2 I_F\Delta_F=2 I_G\Delta_G.}$$

Thus the same calibration predicts a signed stress measurement and a pair of delays. This provides a way to challenge a device that imitates the arrival order with extra propagation paths. It is distinct from measuring only arrival times.

For p=q=1/8 and κ=2, the overlap has $J=15/16$, $\rho=1/3$, T=1/5 and M=0, independently of polarization. A free superposition has $\rho=T$, even with arbitrary delays outside the measurement region. With separate absolute errors ≤.01, a threshold .10 on the instantaneous difference separates these two models **during known overlap**. The [observer study](observer.md) instead integrates locally without requesting an externally scheduled sample. The [polarization data](polarization.csv) cover scalar, second direction, mixed, cross-species and collective channels through 4,096 components.

## Predicted work, impulse and phase

The [frozen cases](protocol.md) have $I_G=9/8$ and $I_F=1/2+I_2$. The incoming labels have squared slope 1/8 on each packet and reverse sign to close the profile. Widths are 9, 4 and either 2 or 8. In a high packet use two balanced four-unit lobed sections if comparing a later diversion. Their squared slopes and energy match a single triangle of the same width. The assumed κ=2 comes from the [parent](../LAW-0130/collision.md) scalar pair calibration of a delay 2 against energy 1. No lengths or energies are inferred from the held-out order.

| Setting | Total F energy | Delay of F₁ and F₂ | Delay of G | Integrated difference | Launch reaction along unfolded x |
|---|---:|---:|---:|---:|---:|
| Low | 3/4 | 9/4 | 3/2 | 27/8 | −3/8 |
| High | 3/2 | 9/4 | 3 | 27/4 | +3/8 |

The main launch reaction is $I_F-I_G$, excluding the separate bypass. [Spatial integration](exits.csv) exactly integrates piecewise linear traces at the interaction corners. A second check inverts the two ray maps to compare intersection times. A surface at fixed x sees integrated T equal to the sum of transmitted energies. The [station table](stations.csv) includes both bare and extracted values. Matched taps lie outside all crossing regions.

**Classical phase.** With time dependence $e^{-i\omega t}$, translation by Δ contributes $+\omega\Delta$ modulo $2\pi$ at a nonzero spectral component. At $\omega=\pi/2$ this yields $9\pi/8$ for F₁ and $3\pi/4$ or $3\pi/2$ for G. A vanishing Fourier component has no readable phase. A phase reference and port calibrations are needed. [Instrument table](instruments.csv)

**Further quantum hypothesis.** Suppose an elastic diagonal scattering channel with $S=\exp(i\Theta)$ admits the same energy-dependent group delays for independently varied incoming energies after subtracting one-body phases. Stationary phase then gives $\hbar\partial_{I_F}\Theta=\Delta_F$ and $\hbar\partial_{I_G}\Theta=\Delta_G$. Integration gives, up to a channel constant,

$$\hbar\Theta=\kappa I_F I_G=\tfrac12\int\tau\,dt\,dx.$$

The actions are 27/16 and 27/8. Adding the two products of energy and delay would double count. The comparison requires coherent alternatives, common channel convention, compensation of source phase, a supplied value of ℏ and the ability to vary energy while matching other conditions. These are additional assumptions. A classical delay alone supplies no quantum evidence. Compare [Dubovsky, Flauger and Gorbenko](https://arxiv.org/abs/1205.6805) and their [effective-string analysis](https://arxiv.org/abs/1203.1054) for the distinction between special quantum scattering theories and general classical integrability. No exact quantum theory of 4,096 modes has been inferred.
