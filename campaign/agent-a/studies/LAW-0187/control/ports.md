# A passive continuum control with two dynamical ports

[Kernel](kernel.py) · [Dynamics](ports.py) · [Audit](ports.log)

## Closed system

Use a transverse vector potential A in infinite flat three-space, E=−Ȧ and B=curl A. At positions 0 and R x̂, R=4, set f_i to translates of

$$
f(\mathbf r)=C(1-r^2)_+^3,\qquad C^2=45045/(4096\pi).
$$

Each has unit squared norm and squared gradient norm 27/2. Couple unit-inertia oscillators to magnetic flux with g=1 and bare frequency w=3/2. Put j_i=curl(f_i ẑ) and F_i=∫f_i B_z=∫j_i·A. A single Hamiltonian specifies both ends,

$$
H=\tfrac12\int(|E|^2+|B|^2)d^3x
+\tfrac12\sum_i(p_i^2+w^2q_i^2)-g\sum_i q_i F_i.
$$

Taking variations gives

$$
\ddot A-\Delta A=g\sum_i q_i j_i,\qquad
\ddot q_i+w^2q_i=g F_i,\qquad p_i=\dot q_i.
$$

The current has identically zero divergence and zero charge. The constraints div E=div B=0 propagate from zero initial fields. The two spatial profiles are orthonormal by disjoint support. Completing the square in B leaves at least (w²−g²)Σq_i²/2 in potential stiffness in addition to the square. Energy controls all the physical fields. The free-field power gΣq_i Ḟ_i and bare mechanical power gΣp_i F_i are canceled by the derivative of the interaction energy. No prescribed drive remains once p₁(0)=1, p₂(0)=0 and q_i(0)=0 are set. Initial energy is 1/2.

Both transverse photon polarizations have the same free pole ω²=k², with unit impulse slope on each physical vector component. Each chosen port couples to a single linear combination for a given k. A second orthogonal orientation can couple to the other, except at degenerate projection directions. The experiment does not measure two independent poles. For the coupled system the potential operator is the nonnegative free transverse wave operator plus two oscillator blocks and bounded symmetric off-diagonal couplings through the square-integrable j_i. The self-adjoint spectral resolution of this nonnegative stiffness gives nonnegative matrix weights for sin(√s t)/√s with reciprocal input and readout. For the impulse in the mechanical coordinates the spectral weights sum to identity, fixing q̇(0+). These are linear passive modes. No quantum interacting vacuum follows.

## Exact delay kernels

Let h(d) be the radial autocorrelation f*f and H₁(d)=∫_d² r h(r)dr, both zero for d≥2. For 0<d<2 angular integration gives

$$
h(d)=\frac{\pi C^2}{4d}
\int_{d-1}^1 r(1-r^2)^3[1-(r-d)^2]^4\,dr.
$$

The negative-r piece when d<1 accounts for the upper radial limit r+d on the angular integral. [Exact polynomials](kernel.log) check h(0)=1 and h″(0)=−9/2. The scalar wave kernel δ(t−r)/(4πr) between the profiles at R>2 is D(t,R)=H₁(|t−R|)/(2R), by integrating over the sphere of radius t. Since the currents are curls with normals transverse to the separation, the cross kernel is (−Δ+∂²_z)D=−D_tt+D_R/R. With b=t−R this yields

$$
K_R(t)=\frac{h(|b|)+|b|h'(|b|)}{2R}
+\frac{b h(|b|)}{2R^2}
-\frac{H_1(|b|)}{2R^3}.
$$

At R=0 isotropy gives

$$
K_0(t)=-\frac23 \frac{d^2}{dt^2}[t h(t)],\qquad K_0'(0+)=9=\|j_i\|^2 .
$$

This verifies field-port impulse normalization independently of the mechanical impulse. The exact retarded readout is F_i=g(K₀*q_i+K_R*q_other). Thus K_R vanishes through t=R−2 and after R+2. The second oscillator cannot respond before the front crosses the gap. The measured response continues after R+2 because the first oscillator keeps emitting and both respond to their own fields. A rigid port coordinates its entire support through one scalar degree of freedom. The support-to-support null says nothing about relativistic internal propagation inside this idealized apparatus.

## Independent mode ledger

The spatial Fourier convention is forward transform without prefactor. Radial integration gives f̂=192πC j₄(k)/k⁴ with j₄ the spherical Bessel function. Each direction contributes |k×ẑ|². Angular integration gives self spectral weight k⁴|f̂|²/(3π²) per dk and cross weight equal to the self weight times

$$
W(u)=\frac32\left(\frac{\sin u}{u}+\frac{\cos u}{u^2}-\frac{\sin u}{u^3}\right),
\qquad u=kR .
$$

Indeed W is the normalized weighted average of cos(k_x R), hence |W|≤1. Its two eigenfactors 1±W are nonnegative. Integrating the self weight gives slope 9 and integrating it divided by k² gives static response 2/3. The corresponding cross values are 0 by disjoint support and −|f̂(0)|²/(4πR³) from the static Coulomb derivative. The latter is −.00177331349 for this geometry. For Q_i(k)=∫₀ᵗq_i(s) exp(−iks)ds the exact free-field energy equals

$$
\frac{g^2}4\int_0^\infty
\frac{k^4|\widehat f|^2}{3\pi^2}
\left[(1+W)|Q_1+Q_2|^2+(1-W)|Q_1-Q_2|^2\right]dk .
$$

This expression follows by solving each driven Fourier oscillator and adding its kinetic and gradient energies. Thus field energy is never set by subtracting the other ledger terms from 1/2.

The numerical solution uses centered second differences, q₁(Δt)=Δt, q₂(Δt)=0 and trapezoidal memory integration. The endpoints of each convolution vanish. The independent mode sum uses trapezoidal time transforms via a zero-padded FFT with period 64, frequency spacing 2π/64 and cutoff π/Δt. The period exceeds the support width of the exact temporal autocorrelation with spatial smearing and separation included, suppressing image overlap. The finite-frequency cutoff and sampled trajectories still introduce error. [Scores](ports.log) record energy terms at selected times and the largest defect on all 16 integer times. The implementation originally omitted the time step in the convolution, which the energy check caught. The corrected integral includes Δt and the mesh refinement shows second-order behavior.

The continuum metric, rigid support shape, lab rest frame, separation, impulse, coupling and clock are inputs. The field equations alone do not select a preferred inertial lab. The apparatus does. These equations provide an independent control with an imposed light speed. They are not derived from the random order or the compact Euclidean gauge transfer.
