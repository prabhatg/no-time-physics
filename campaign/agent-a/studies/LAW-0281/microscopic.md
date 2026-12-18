# What the spinors actually generate

[Microscopic design](micro.md) · [Oriented action and exact exterior algebra](simplex/README.md) · [Connected expansion](cluster.py) · [Raw coefficients](cluster.log) · [Independent Grassmann and Haar checks](microcheck/README.md)

## One source test without a metric

Follow the [spinor simplex action](simplex/README.md) with one four-component Dirac Grassmann pair per vertex, link variables in Spin(4), independent normalized Haar measure and a periodic simplicial complex. The edge variable f is the transported fermion bilinear of [Vladimirov and Diakonov](https://arxiv.org/abs/1208.1254), Eq. 19. On each oriented simplex the two candidate interactions contract four edges into a volume V or two edges and a spin holonomy into R. These use incidence and orientation. They do not require edge lengths. [Lean](simplex/Wedge.lean) checks the cancellation of arbitrary invertible embedding Jacobians for the contracted determinant terms and underlying matrix transport identities. The interpretation of the wedges as determinants is analytic. The gauge-invariant Grassmann and Haar measures use no embedding. Changing the abstract complex, adding boundaries or proving continuum gravitational dynamics are different questions.

First set the curvature coupling to zero. Replace each outgoing f at base i by exp(hᵢ) f, h symmetric in an internal frame, with transforms of the spurion understood. A rooted volume acquires precisely exp(tr hᵢ). This is an identity before integration. A traceless wave of arbitrary wavelength gives **zero response at all orders**, wherever a normalized response exists. This test probes a source coupled to the interaction. It does not measure a Legendre effective action for a freely fluctuating metric. An auxiliary source coupled directly to a gauge-invariant composite two-point function can carry different information. A massless, single pure-volume simplex actually has zero partition function by orientation parity. The independent [cell calculation](simplex/cell.log) also gives zero at a special nonflat curvature-only control. Neither zero defines a log susceptibility.

## A finite microscopic response that is not identically silent

On each unit combinatorial cube take the 24 ordered chains of coordinate increments. Each simplex has five possible roots. A rooted star consists of its center and four rays. Relative to each center there are 120 distinct unordered ray sets. The vertices have integer names for Fourier analysis. No metric is needed to assign their action weights. Give every site a scalar insertion m ψ̄ψ, m>0, and every simplex a coupling λ to V. This monomer deformation provides a nonzero denominator around λ=0. Divide Z by its value at λ=0. This is a finite formal expansion, not an assumption of convergence at strong coupling. The mass source and the separate spectral mass need not describe the same degree of freedom.

A rooted star uses four generators at its center, one on each leaf, and has coefficient ±1/120 multiplying the determinant of four f's. The independent center sign of each integrated link forces even use of every undirected edge. Through four insertions, a single star at one root would require four other roots to reciprocate its edges. No root can carry three stars because it has only eight generators. Thus a nonzero diagram through this order consists of one or two doubled stars. A doubled center cannot be a leaf of another star. Each pair must use identical rays. This argument need not hold at order five.

For one pair use the Gaussian generating determinant with vector source t on each ray, normalized by the scalar mass. The four γ·t blocks give a central Schur complement (1+Σ |tᵢ|²)I at unit mass. Extracting one power of each |tᵢ|² gives 4!. Differentiating twice per ray and summing the two orientation tensors supplies 2⁴ 4!. Including both star factors and the exponential factorial gives the activity

    b = 2⁴(4!)² λ² / (2·120² m⁸) = 8λ²/(25m⁸).

For two distinct allowed centers let k be their number of common leaves. Rotate each nonzero source vector into a fixed axis using its own Haar link. The two-center Schur matrix has diagonal blocks a I, c I with a=1+Σ|tᵢ|² and c=1+Σ|sᵢ|². Its off-diagonal block is a sum of independent Spin(4) elements weighted by √yᵢ=|tᵢ||sᵢ| over the shared leaves. Each chirality gives a quaternion sum. The squared dot product of independent uniform unit quaternions has mean 1/4. The averaged determinant reduces to

    [(ac − Σ yᵢ)² + Σ_{i<j} yᵢ yⱼ]².

After stripping powers of ac the square-free coefficients for zero through four shared factors are 1, −4, 14, −36, 54. This gives rₖ=Σⱼ binom(k,j) cⱼ [(4−j)!/4!]². In order these ratios are 1, 3/4, 43/72, 23/48 and 41/96. Coincident centers or forbidden center-leaf incidences instead have r=0. The [independent verifier](microcheck/README.md) checks the one-star coefficient by exterior complementation and the chiral moments by finite cubature.

Write τᵢ=tr hᵢ. For rooted stars A,B the connected expansion is

    log Z = b Σ_A exp(2τ_A)
          + b²/2 Σ_AB (r_AB−1) exp(2τ_A+2τ_B) + O(λ⁵).

This includes identical-star exclusions. The Hessian of −log Z has a contact at order λ². Subtract the uniform Hessian and divide by mean-square wave amplitude and sites. The first gradient contribution is

    4 b² (tr h)² Σ_d C_d [1−cos(q·d)],
    C_d = Σ_{A based at 0, B based at d} (r_AB−1).

The exact enumerator counts 211 displacements. The sum of C_d is −652275/4. For N≥4 each nonzero pair interaction fits the periodic list without coalescing distinct incidences for the same two star shapes, since a star has coordinate width one. Integer arithmetic counts overlaps. Arb evaluates harmonics.

## Nine projections in the actual volume model

For the nine [standing probes](branch.md) subtract K(0), divide by q² tr(h²) and report the λ⁴ coefficient. Let L be the axis result for unit trace and norm, J the x+y result. At N=256, m=1 the vector is

    (0,0,0,0, L,0,L,2L,J/3),   L≈−21124.245,   J≈−31680.620.

Here probe 9 has trace 1 and norm squared 3. The first four entries vanish exactly at every coupling for this source. The continuum harmonic coefficients at fixed unit edges are L=−39611552/1875 and J=−19805776/625. At m=.5 multiply by 65536, at m=2 divide by 65536. These are Taylor coefficients, not measured stiffnesses at λ=1. The small expansion parameter contains λ/m⁴. The opposite diagonal has a different coefficient, exposing the triangulation orientation. This trace response fails the spin-two gate. Neither the absence of an elementary metric nor the invariance under reassignment of vertex coordinates guarantees gravitational dynamics.

The next test should retain curvature and dynamical links in the integral, use connected gauge-invariant bilocal composite sources, and look for a diverging tensor correlation length and positive pole residue before fitting a frame. A local gauge-variant one-point function is not such an order parameter.
