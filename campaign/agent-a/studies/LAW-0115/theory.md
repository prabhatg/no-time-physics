# A finite elastic source and the radiation that acts back on it

[Summary](README.md) · [Proposed law](principle.md) · [Quantum channel](quantum.md) · [Verification](replay.md)

## 1. The mechanical source

Use flat 3+1 spacetime, signature $(-+++)$, exterior inertial time, no incoming classical radiation and $G=c=R=1$. Each unoriented axis $e$ carries two opposite half rods of reference length one, each with rest line density $\rho w$ and modulus $K w$. Here $w$ is a weight, $\rho=10^{-7}$ and $K=\rho c_s^2$. Fix the common root to a hub of mass $10^{-6}$. The center stays at rest because each opposing pair exerts equal and opposite forces. A missing half rod would invalidate this reduction. Each tip is traction free.

For a half rod the quadratic action is $\int w(\rho u_t^2-Ku_x^2)/2\,dx\,dt$. The root condition and tip condition give the fundamental $u=A d_e \sin(\kappa x)\cos(\omega t)$ with $\kappa=\pi/2$, $\omega=\kappa c_s$ and $A=.001$. The signs $d_e$ select the collective motion. In the phase-error test they are phasors. The work supply is the initial strain energy. There is no maintained drive. The energy density $w(\rho u_t^2+Ku_x^2)/2$ and flux $-Kw u_xu_t$ satisfy local conservation. One pair at unit drive stores $E=K\kappa^2 A^2/2$. Measurements of E, A and frequency suffice to reconstruct K and density in this model. A single calibration fixes all layouts at that frequency. Varying frequency at fixed length and density changes the material stiffness.

To first order in displacement, extend the rest density by zero outside the segment. In local longitudinal coordinates the stress perturbations with upper indices are

$$
\delta T^{00}=-\partial_x(\rho w u),\quad
T^{0x}=\rho w u_t,\quad
\delta T^{xx}=-Kw u_x.
$$

The spatial derivative includes the displaced tip. Energy conservation follows by commuting derivatives, momentum conservation by the elastic equation, the free tip and cancellation at the hub. Omitting stress retains a moving density but loses the linear spatial source. For example at frequency .4 the largest sampled violation of the momentum constraint is .985 in units of $2KA$ after dividing the Fourier divergence by frequency. The complete perturbation gives less than $4\times10^{-15}$. These first-order gravitational sources and second-order mechanical energies are consistent leading approximations. A full second-order relativistic stress, prestress formation and supports during preparation are absent.

## 2. A correction to the proposed spherical null

Use the positive massless family of LAW-0114. A fraction $q$ of the static coupling goes to a trace-coupled scalar. Contact terms, extra poles, screening and changes to matter couplings are excluded. The static coefficient is fixed by a resting source. For harmonic radiation retain the spatial phase of the retarded integral. Opposite half rods give a cosine transform for the stress. Let $\chi=\omega R/c$ and $\mu_e=n\cdot e$ in direction n. Then

$$
S(n)=-2KA \sum_e w_e d_e\, e e^t F(\chi\mu_e),\qquad
F(z)=\int_0^1\kappa\cos(\kappa x)\cos(zx)\,dx
=\frac{\cos z}{1-z^2/\kappa^2}.
$$

The apparent singularities are removable. For a transverse orthonormal pair $b,c$ write $p=b^tSb-c^tSc$, $l=2b^tSc$, $s=b^tSb+c^tSc$. The three far-strain amplitudes are $(G/r)((1-q)p,(1-q)l,q s)$ at retarded time. The signed fractional changes of the two short arms are half the common amplitude plus or minus half the plus amplitude. At range 1000 these are ideal far-zone signals only. A common-mode reference is essential. The leading radiation power is

$$
P=\frac{G\omega^2}{2}\left\langle (1-q)(|p|^2+|l|^2)+q|s|^2\right\rangle_n .
$$

This uses the same retarded work formula as the previous study, now evaluated on the wave cone. In the long-wave limit $S=\ddot I/2$ in amplitude units. For background on multipole radiation see [Thorne](https://doi.org/10.1103/RevModPhys.52.299). The power pattern is even under $n\to -n$, so net radiated linear momentum vanishes. Each half still transfers momentum to its support. This setup tests recoil cancellation, not an asymmetric kick.

Divide the tensor and scalar sky averages by $(2KA)^2$ and call them T and B. Let the opposing x,y shear reference give $T_s,B_s$. At a common frequency the rate ratio of negative log visibilities against an inactive branch is

$$
r=\frac{T+q(B-T)}{T_s+q(B_s-T_s)}.
$$

With ideal spherical and shear moments the four coefficients are $0,4,8/5,4/15$. This recovers the previous $q_{\rm point}=6r/(15+5r)$. With finite rods use

$$
q=\frac{rT_s-T}{B-T-r(B_s-T_s)} .
$$

This inversion requires independently known geometry, excitation and a nonzero denominator. Inverting synthetic ideal data using their generating geometry is a consistency check. Mistaking a six-rod assembly for a spherical continuum causes the false signal. No perfectly spherical continuum has been shown to radiate tensor waves.

## 3. A hierarchy and a finite-array obstruction

Choose equal drive. An isotropic direction moment through rank $2j+2$ gives, for a general vector n,

$$
\sum_e w_e\,ee^t(n\cdot e)^{2j}=
\frac{3}{(2j+1)(2j+3)}
\left[I |n|^{2j}+2j\,nn^t |n|^{2j-2}\right].
$$

The second term is omitted at $j=0$. This follows by differentiating the corresponding isotropic scalar moment twice. Transverse trace removal kills both terms. The coefficient of $z^{2j}$ in F is $(-1)^j\int_0^1\kappa\cos(\kappa x)x^{2j}dx/(2j)!$, nonzero at every order.

Let $a,b,c$ denote per-axis weights on the three coordinates, four body diagonals and six face diagonals. Cubic symmetry reduces the first constraints to

$$
3a+4b+6c=3,\quad 40b+45c=18,\quad 140b=27.
$$

These set the mass, mixed fourth and mixed sixth moments respectively. Without faces, the first two give $a=2/5,b=9/20$. With all groups the unique solution is $a=2/7,b=27/140,c=8/35$. None of these weights were tuned to measured radiation. Exact polynomial integration gives the following first surviving angular squared norms before multiplying by the Taylor coefficient squared and dividing by the zero-size shear norm.

| Axes | First surviving j | Mean squared tensor projection | Leading power ratio |
|---|---:|---:|---:|
| 3 | 1 | 8/105 | $4.27190\times10^{-4}\chi^4$ |
| 7 | 2 | 512/307125 | $1.12095\times10^{-8}\chi^8$ |
| 13 | 3 | 64/962115 | $1.47427\times10^{-13}\chi^{12}$ |

**No exact cancellation across a frequency interval.** Consider N distinct unoriented axes, the same radial form factor and fixed nonzero relative amplitudes. Pick a generic view with all $r_i=(n\cdot e_i)^2$ distinct and no axial alignment. The excluded directions form a finite set of points and great circles. Choose a transverse plus basis in which the first rod has nonzero difference. A null in every direction throughout a frequency interval would give an analytic identity $\sum_i c_i F(\chi\sqrt{r_i})=0$, where $c_i$ includes weight, drive and projection. The first N Taylor conditions are $\sum_i c_i r_i^j=0$ for $j=0,\ldots,N-1$. Subtract $r_N$ times each preceding equation from its successor. This removes the last axis and multiplies each remaining coefficient by $r_i-r_N$. Iteration forces $c_1=0$, a contradiction. The same conclusion follows for zero sky-integrated tensor power by positivity and continuity. [Finite.lean](Finite.lean) proves the elimination step and arbitrary-list induction for integers. The analytic and real extensions are by the argument above. This does not exclude an isolated tuned frequency, a continuum, a different radial spectrum or frequency-dependent drive ratios.

## 4. Passive feedback and reversible field energy

Use a single collective displacement Q for a selected mode with mass $M=\rho\sum w_e |d_e|^2$ and stiffness $M\omega^2$. Replace the harmonic-only radiation prescription by propagating lines with ports spread over signed projected coordinates. For each polarization and sky quadrature point, project the stress per unit Q onto piecewise-linear interpolation functions. Multiply by the square root of half the angular weight times the polarization residue. This gives real port coefficients $b_j$ for the real drive patterns tested. Both propagation directions are retained. Each cell carries energy $\Delta t$ times its amplitude squared. With midpoint velocity v the local rule is

$$
L'_j=L_j+b_jv,\quad R'_j=R_j+b_jv,\quad
F_{\rm rad}=-2\sum_j b_j(L_j+R_j+b_jv).
$$

All lines enter the sum. Advance Q and its speed by the implicit midpoint rule with elastic and radiation forces. The field gains exactly $-\Delta t\,v F_{\rm rad}$ by expanding the squares. The oscillator loses that amount by the difference of squares. Shift once, placing the two boundary outputs in the escaped ledger. No incident waves enter. Thus initial work equals current mechanical energy plus internal traveling energy plus escaped energy on every step. The internal part can flow back. Replacing it by irreversible heat would overstate radiation.

In steady harmonic motion the two terminal powers sum to $(A\omega)^2\sum_{\rm lines}|\sum_j b_j e^{i\omega x_j}|^2$. This tends to the retarded angular formula as spatial and angular sampling converge. The chosen passive linear realization specifies a reactive part as well. It is one reduced model. Its internal waves are not a gauge-invariant local gravitational energy density. It omits other elastic modes, the gravitational field of the lines and nonlinear radiation reaction. See [Blanchet on radiation reaction and balance](https://doi.org/10.1103/PhysRevD.55.714) for the distinct post-Newtonian problem.

## 5. Test a defect independently

For one coordinate-pair error, viewing along the faulty axis removes its perturbation from every transverse contraction. The two other axial views have a tensor difference proportional to the fault. Select the smallest tensor difference in magnitude. Divide that view's signed common signal by the calibrated common response per unit scalar fraction. With normalized real additive errors at most $10^{-7}$ the selection is robust if both other differences exceed twice that bound. This works in the sampled complex phasor cases. A common bias of $10^{-5}$ times the normalization in every view exactly imitates the scalar fraction $10^{-5}$ at those poles. A shared gain error scales the estimate. Neither extra axes nor more precision cure this ambiguity without a separately calibrated reference.
