# From a failed charge rule to a geometric flavor proposal

This extension uses known data to construct and constrain a model. It is exploratory. Its sector of extra dimensions has no complete higher-dimensional field equations in this study. We use standard ingredients from [magnetized compactification](https://arxiv.org/abs/hep-th/0404229) and [μ–τ reflection](https://arxiv.org/abs/hep-ph/0210197). Our comparison is the specific restricted projection, spectral bound, radius response and free-fall check below. No priority claim.

## Two failures of a single circle

The supplied [CODATA data](https://physics.nist.gov/cuu/pdf/all.pdf) imply α(mPlanck/me)²=4.16561×10⁴² with a linear sum of three-standard-uncertainty relative contributions of 6.62×10⁻⁵. This uses the unreduced Planck mass. The force ratio for the geometric current alone is at most 4 since adding nonnegative parent mass squared increases inertia at fixed momentum. In the massless-parent version equal charge magnitudes also imply equal masses, in contrast to the proton/electron ratio 1836.153. This last comparison targets the direct mode identification and omits proton substructure.

Freeing the visible vector from this momentum permits common electric charge. Can a single tower with arbitrary constant shift and common parent mass explain charged leptons? For masses equal to norms of vectors v+n w, scale m₀=1 and m₁=206.7682827. The orthogonal component of v supplies the parent mass and its parallel component supplies a [Wilson shift](https://arxiv.org/abs/hep-th/0305085). The triangle inequalities imply

$$
\left|m_n-|n|m_1\right|\le |1-n|\le 1+|n|.
$$

For |n|≤16 the upper limit is 3325.293. For |n|≥17 the lower limit is 3497.060. The tau interval 3476.54 to 3477.92 uses three quoted standard uncertainties. This covers all integers **conditional on adjacency**. A Z3 witness with muon level 5 and tau level 84 admits a real two-vector construction. Set the cosine between v and v+5w to −.220804063. The [replay](audit.py) gives masses 1, 41.1844, 206.7683 and 3477.23 at 0,1,5,84. It also requires a physical explanation for the intermediate charged states. We do not claim an exclusion of every compactification.

## Flux instead of momentum labels

Take fractional coordinates x,y of period one on a rectangular torus with aspect L=length(y)/length(x). Set the internal magnetic flux to three quanta in a distinct background gauge sector. In a gauge with linear x connection the zero-mode equation is (∂ᵧ+iL Dₓ)ψ=0 for Dₓ=∂ₓ−6πiy. The x Fourier coefficient of index a is a Gaussian centered on y=a/3. The twisted boundary at y+1 identifies indices separated by three, leaving j=0,1,2. Normalize with respect to dx dy, absorbing the common area in field conventions.

$$
\psi_j=(6L)^{1/4}\sum_{k\in\mathbb Z}
 e^{2\pi i(j+3k)x-3\pi L(y-k-j/3)^2}.
$$

Orthogonality follows by integrating over x and unfolding y. A uniform vector zero mode acts as the identity. The assumed visible electric representation is a separate input. Assign the two chiralities of each Dirac overlap equal internal wave functions. This can use opposite higher-dimensional chiralities. It does not supply a full electroweak or anomaly-canceling construction.

A narrow scalar stripe proportional to δ(y−a) gives diagonal masses proportional to √(6L) Σ exp[−6πL(k+j/3−a)²]. Fix e,μ,τ in that order. Solving for the two observed charged ratios on .5<a<2/3 gives L=2.620469 and a=.5857094. Three-standard-uncertainty input corners give L from 2.620374 to 2.620564. The normalization is set by me. There are no remaining charged mass predictions in this fit.

## A necessary hierarchy in the neutrino sector

Use a Hermitian positive semidefinite Dirac mass matrix in this charged basis at vacuum, with μ–τ reflection. Require normal ordering. Normalize it by subtracting the lightest mass times identity and dividing by the mass span. Eigenvalues become 0,s,1. Writing w=m₁/(m₃−m₁), we have s(s+2w)/(1+2w)=Δm²₂₁/Δm²₃₁≤.04, hence s≤.2. Let p,q be electron probabilities in columns 2 and 3, bounded by .35 and .024. These envelopes include the relevant marginal three-sigma ranges in [NuFIT 6.0, Table 1, IC19 without SK atmospheric data](https://arxiv.org/pdf/2410.05380). We choose this fixed benchmark for reproducibility. Correlations are not used to narrow the box.

The electron diagonal is d=ps+q. Both other diagonals equal h=(1+s−d)/2. Reflection equates the magnitudes t of the two electron links. Let u denote the magnitude of the remaining μ–τ link. The electron second moment and the trace of the square give

$$
2t^2=ps^2+q-d^2\le .038,\qquad
1+s^2=d^2+2h^2+4t^2+2u^2.
$$

Since d≤.094 and h≤.6, it follows that 2u²≥1−.008836−.72−.076=.195164. Thus **u>2t**. The result is unchanged by a positive overall scale or common diagonal shift. It does not cover general non-Hermitian matrices, arbitrary mass signs or inverted ordering.

## Constructing the missing interaction

Project a real, y-even scalar profile

$$
Y=C+B\cos(2\pi y)+2\operatorname{Re}\{ e^{2\pi i x}[P+Q\cos(2\pi y)]\}.
$$

Here Q is a complex profile coefficient unrelated to radial flux. The y Fourier factor is Fᵧ=exp(−π/(6L)), the x displacement overlap is Fₓ=exp(−πL/6). Completing the square in the wave functions gives

$$
M_{jj}=C+B F_y\cos(2\pi j/3),\quad
M_{j+1,j}=F_x[P+Q F_y\cos(2\pi(j+1/2)/3)]
$$

with cyclic indices and Hermitian completion. An additive profile Q=0 forces u=t, violating the preceding inequality. One mixed harmonic distinguishes the μ–τ entry from both electron entries while retaining reflection. This term can in principle arise from interaction of two scalar profiles. Its dynamics are unspecified.

Choose lightest mass zero. The fitted quantities are the two squared splittings, sin²θ12 and sin²θ13. Set the real electron row to (c12 c13,s12 c13,s13). Complete by two conjugate rows (r±i h)/√2 from an orthonormal real basis transverse to this row. [Code](flavor.py) specifies the orientation. Invert the overlap equations on this representative. The coefficients in eV are

| C | B | P | Q |
|---:|---:|---:|---:|
| .0196644 | −.0194910 | −.0211166 + .0137650i | .0784605 + .0139614i |

Two full spatial quadratures using 64² and 160² points checked normalization, the charged stripe and complex projected entries to 7×10⁻¹⁶. The off-diagonal ratio is 3.8164. The six real profile coefficients allow flexibility. The chosen vacuum phase convention matters when the profile is extended away from vacuum, so the particular dynamical trajectory is conditional.

For distinct eigenvalues the antilinear reflection interchanges μ and τ while conjugating, hence their column magnitudes agree. In the usual mixing parametrization with nonzero mixing this requires θ23=45° and cos δ=0. The conjugate solutions give J=±.03342 and δ=90° or 270°. The selected global analysis gives θ23 between 41.0° and 50.5° and δ between 96° and 422° at three sigma on the quoted normal-ordering projections. The 90° branch falls outside this CP interval even modulo 360°. The 270° branch remains inside. The global analysis is known, the test is retrospective, and these intervals cannot establish a joint likelihood. The reflection condition is imposed on the profile and is the origin of this prediction.

## Conditional dynamical transfer

Identify the changing long cycle with the circle's proper length, L(t)=L₀ exp(2χ/√3), at areal radius 4. Hold the short length and the four scalar coefficients fixed. Transport the instantaneous orthonormal basis in a fixed fractional coordinate convention. Its diagonal derivative connection vanishes by real normalized Gaussian coefficients and distinct Fourier indices eliminate off-diagonal terms. Neglect transitions out of the lowest band, gradients, matter refraction and backreaction. A gap calculation to justify this approximation is outstanding.

For a supported ideal guide evolve the flavor amplitude with Hamiltonian .65 N M†M/Δm²₃₁, using the local lapse N. This fixes an energy-length conversion for the stress test. The simulation units and terrestrial particle scales have no established common calibration. Hold production and measurement flavor labels fixed. The charged matrix remains diagonal during the aspect change.

| Background | μ to e, changing aspect | Fixed aspect | Reversed history | Conjugate profile |
|---|---:|---:|---:|---:|
| Vacuum | .004515 | .004515 | .004515 | .121617 |
| Opposite waves | .013115 | .009173 | .014344 | .083232 |
| Stronger waves | .020839 | .013960 | .024137 | .037753 |

The reversed history reverses the sequence of Hamiltonians. It does not reverse the sign of the Schrödinger generator. Conjugating each Hermitian generator transposes each exponential, so reversing and conjugating transposes the total transfer. Probability closure and this relation held within 1.4×10⁻¹². Halving the step from 1/160 changed probabilities by at most 2×10⁻⁹. The largest channel difference from the fixed aspect reached .352 on the stronger background. The charged tau/e ratio there reached 7,373. These enormous hypothetical changes motivate an adverse gravity check.

## The free-fall obstruction and one possible remedy

Differentiate the electron overlap at vacuum holding normalization fixed. Its logarithmic response αₑ=∂χ log me equals −9.21418. The shift of this coefficient at the charged input corners is below .00022. With scalar kinetic term −(∂χ)²/2 and 4πG=1 the weak-field scalar force relative to ordinary gravity is the product of the two bodies' logarithmic mass derivatives. To isolate the issue, assume the new ordinary electromagnetic sector, nuclei and binding energies have no scalar response. Only electron rest energies vary. The assumption can change in a complete model.

For composition f=Σ mass fraction × Z/A, use αbody=αₑ (me/u) f with me/u=.0005485799090441. Use the [MICROSCOPE alloy compositions](https://arxiv.org/pdf/1909.10598#page=7), [final measurement](https://arxiv.org/abs/2209.15487), [orbital altitude](https://cnes.fr/sites/default/files/2024-06/rapport-cospar-2018.pdf#page=94) and [NIST electron mass](https://physics.nist.gov/cgi-bin/cuu/Value?meu). Treat Earth as a uniform sphere, radius A=6371 km, orbit B=A+710 km, fEarth=.48 with a .4 to .6 sensitivity sweep. For Yukawa range L use x=A/L, z=B/L and

$$
F=3(x\cosh x-\sinh x)(1+z)e^{-z}/x^3,\quad
K=(\alpha_e m_e/\mathrm{u})^2 f_{Earth} F,\quad
\eta=\frac{K(f_{Ti}-f_{Pt})}{1+K(f_{Ti}+f_{Pt})/2}.
$$

The form factor follows from integrating the Yukawa potential over the sphere and differentiating outside. Independent quadrature checks the expression. The long-range prediction η=6.96×10⁻⁷ varies from 5.80 to 8.70 times 10⁻⁷ over the sweep. MICROSCOPE reports (−1.5 ± 2.3 statistical ± 1.5 systematic)×10⁻¹⁵. The [preselected stress-test cut](stabilization.md) is 1.3×10⁻¹⁴. At these assumed charges the maximum allowed range against that cut is 52.56 km, varying between 51.76 and 53.23 km. The uniform source and neglected nuclear response matter far more than rounding. Local, laboratory and astrophysical constraints have not been cleared.

Propose a potential for displacement of the inverse radius, V=M²(1−exp(−βχ))²/(2β²), β=2/√3. Near zero its curvature is M². In weak static flat space the linear response has range 1/M. The radial solver adds both the potential energy and its derivative. It keeps the same strong-field equations otherwise. The following masses are dimensionless in simulation units. They have no assigned conversion to the kilometer bound.

| M | Peak absolute χ | Echo shift | First phase shift | Max flavor change vs frozen shape |
|---:|---:|---:|---:|---:|
| 0 | .09079 | −.45145 | −1.21099 | .222686 |
| .5 | .04860 | −.44164 | −.73712 | .036426 |
| 2 | .01519 | −.43565 | −.63973 | .002270 |
| 4 | .00550 | −.43456 | −.63470 | .000555 |

The shape signal falls monotonically in this sample while metric effects remain. The mass drift stayed below .000002 at fine resolution. A possible source of such stiffness is a balance of quantized flux energy and an opposing stress. A size minimum and acceptable vacuum energy must be derived before adopting that explanation.

## A constraint on the origin of stabilization

As a final analytical check, consider the area modulus of a two-dimensional compact space. Use a four-dimensional Einstein-frame metric factor x and an internal metric factor 1/x, with x=1 at the target area. The volume determinant contributes x. A six-dimensional cosmological density contributes a x, internal curvature contributes b x², and a fixed magnetic flux with positive kinetic energy contributes c x³, c>0, because two inverse internal metrics enter. Ignore warping and all other sources.

A stationary Minkowski point at x=1 requires a+b+c=0 and a+2b+3c=0. Hence a=c, b=−2c, and V″(1)=2c. A flat torus has b=0 in this truncation, so **flux plus a cosmological term cannot supply the required stationary zero-energy vacuum**. The witness a=c=1, b=−2 gives x(1−x)². A curved compactification changes the wave functions. A negative contribution with this scaling needs its own physical derivation. Even this tuned witness leaves the area-preserving shape free because the flux energy depends only on area. This calculation tests a candidate origin of stiffness. It does not derive the phenomenological potential used above or impose zero cosmological constant as an observation.
