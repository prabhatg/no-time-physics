# Waves, constraints and attraction in candidate C

**Assumptions.** Use real, noncompact symmetric h on the spatial cubic torus with continuous transfer time. In units of spacing and limiting speed one, put diagonal components at sites, spatial off-diagonals at face centers and mixed time-space components on links. The gradient and divergence act between staggered positions with symbols i dᵢ where dᵢ=2 sin(qᵢ/2). Gauge parameters are staggered likewise. This avoids a second zero at the zone boundary. Use Fourier normalization 1/√V, ℏ=1, t=d²=k², p=(ν,d), K=ν²+t. Remove the spatial zero mode throughout. A source on the torus comes with uniform compensation. Time, frame and the Euclidean continuation are supplied. This is a new realization of the quadratic kernel certified in LAW-0287, not a derivation from the compact theory.

## Local constraints

Write C(d)v=d×v and $S=-C(d)h_{\rm sp}C(d)^T$. This sign gives S=t h on transverse traceless (TT) fields. The spatial tensor annihilates a pure gauge change, obeys Sd=0 and has trace $d^Th_{\rm sp}d-t\operatorname{tr}h_{\rm sp}$. Conversely at t>0 any transverse symmetric S has a transverse preimage $-C^T S C/t^2$. Inversion is nonlocal, and the uniform harmonic stress is outside this representation.

For the free field, with symmetric canonical pairing, choose

$$H=\frac{1}{2Z}\big(\pi:\pi-\tfrac12(\operatorname{tr}\pi)^2\big)
 +\frac{Z}{2}h:S,\qquad F=\pi d,\quad C_0=\operatorname{tr}S.$$

Products denote the real Fourier pairing. Modes at opposite momenta are conjugate. Ignore conventional i in the definition of the momentum constraint. The [symbolic certificate](algebra.py) checks the polynomials. The three momenta generate spatial gauge shifts. They commute with each other, C₀ and H. The fourth constraint commutes with itself. Its evolution is $\{C_0,H\}=d^T\pi d/Z=d^TF/Z$. Thus the constraints are first class. The fourth is conserved on the constrained space, not identically on the enlarged space. If strong commutation at nonzero k is required, use the TT-projected Hamiltonian, which agrees on the constrained space up to gauge and is spatially nonlocal. With a source the constraints change, as below.

At d parallel to z, transverse h has components a,b,c for xx,yy,xy. The energy form h:S is $2t(c^2-ab)$. The two TT coordinates have eigenvalue +t and the transverse trace has −t. A positive unconstrained kinetic term would make that last oscillator unstable. With the displayed kinetic term the transverse trace kinetic energy is degenerate on F=0. One must still eliminate the negative potential direction. Setting C₀=0 fixes a+b=0, and its conjugate momentum is gauge. Six canonical pairs minus four first-class constraints leave two. Physical quantization gives two positive oscillators of frequency k with equal residues. No positivity is claimed for a Gaussian over the unrestricted Euclidean conformal mode.

More generally independent kinetic and gradient coefficients Zₜ and Zₛ give speed √(Zₛ/Zₜ) in the selected coordinate units. Equality is an input of the Euclidean kernel. It does not establish an experimental light speed or a common matter cone.

## One normalization

Couple a symmetric conserved external source with unit coefficient through −h:T. Fix Z>0. With I the identity, the local Euclidean operator is

$$G(h)=K(h-I\operatorname{tr}h)-p(hp)^T-(hp)p^T+pp^T\operatorname{tr}h+I(p^Thp).$$

It satisfies G(h)p=0, G(pξᵀ+ξpᵀ)=0, G(h)₀₀=tr S and G(T−I tr T/2)=KT for Tp=0. The response is h=(T−I tr T/2)/(ZK) up to gauge. In particular **Z tr S=T₀₀**. With d along z put ρ=T₀₀, j=(T₀₁,T₀₂), P=T₁₁+T₂₂ and τ the transverse traceless block. Then for real amplitudes

$$\frac{T:T-(\operatorname{tr}T)^2/2}{K}=
\frac{\tau:\tau}{K}+\frac{2j^2}{t}+\frac{K\rho^2}{2t^2}-\frac{\rho P}{t}.$$

The result follows by substituting T₃μ=−νT₀μ/k. Only τ has a propagating pole. The other terms are instantaneous or time derivatives of contacts. For two static positive density sources the cross energy is attractive, with kernel $-1/(2Zt)$ after discarding self energies. In infinite space this gives $-m_1m_2/(8\pi Zr)$ asymptotically in lattice units. The force is the negative spatial derivative of this energy. No absolute Newton constant has been determined.

For either Frobenius-unit TT component the curvature correlator at separation s is $W e^{-k|s|}$ with $W=k^3/(2Z)$. Thus **the static kernel magnitude equals W/k⁵**. The coefficient is conditional on one known detector normalization and unit source coupling. An unknown gain changes W quadratically. A second attractive scalar can leave every TT reading intact while adding g²/t to the static magnitude. In the [matter experiment](matter.md) an even stronger rival needs no extra field.

## Lattice prediction and errors

In [boxes.py](boxes.py) the L=8 lowest axial mode with Z=2 calibrates W/k³=1/4. All 21 test entries including the calibration are in the [Arb transcript](boxes.log). This is a synthetic transfer identity. A separate periodic Poisson calculation evaluates the unscaled Green function $G_L(r)=L^{-3}\sum_{q\ne0}\cos(q\cdot r)/t$ and checks the point-source normalization $6[G_L(0)-G_L(e_x)]=1-L^{-3}$. Equal-length axis and oblique sites differ. At L=64, G(3,0,0)−G(2,2,1)=0.001386422419248 ± 4.25×10⁻¹⁶. The positive sign survives all seven boxes. This is a finite-box difference, not a fit to a continuum coefficient.

For direction n of unit norm put H₄=Σ nᵢ⁴. Expanding t gives radial group velocity $1-H_4 |q|^2/8+O(|q|^4)$. For the infinite-volume static kernel, expand 1/t near zero using the same nearest-neighbor operator. The first correction is Σqᵢ⁴/(12|q|⁴). Away from the source use the inverse biharmonic kernel −r/(8π). Four derivatives give

$$G(rn)=\frac{1}{4\pi r}\left[1+\frac{5H_4-3}{8r^2}+O(r^{-4})\right].$$

This is the long-distance asymptotic expansion with contact terms removed. The smooth part of the periodic symbol away from the origin gives rapidly decaying Fourier coefficients. The differential coefficient is checked exactly and the asymptotic remainder is analytical. Directional differences in the displayed coefficients have ratio **−5**. Axis minus body diagonal gives +5/12 for potential and −1/12 for speed. Replacing each dᵢ by dᵢ+dᵢ³/24 removes the leading error in both if used throughout, including the gauge law. This is a regulator prediction. It does not fix a physical cutoff. See also [Katsura and Inawashiro on cubic lattice Green functions](https://doi.org/10.1143/PTP.50.82).
