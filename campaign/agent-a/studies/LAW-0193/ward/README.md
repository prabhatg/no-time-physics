# What a gauge calibration cannot fix on a single face

**Certified finite counterexample.** Keep the entire gauge-field probability law, the charged two-point function at every link configuration, the matter twist free energy at every twist, and the zero-twist transmission of a neutral pair. Two positive local contact models still differ by **24.55%** in the pair's fractional response to a small flux. This is an identifiability test for one resolved face. The transmission is a separated bilinear correlator. It measures neither a propagating bound-state pole nor a limiting speed.

[Initial test](plan.md) · [Stronger match after first scores](match.md) · [Exact intervals](check.log) · [Lean](Face.lean) · [Z3](guards.py) · [Replay](replay.sh)

## Apparatus and current

Use a single open coarse two-face with four corners, four edge midpoints, a center and twelve fine links. At each corner put two complex scalar flavors of the same unit charge. For each flavor use the face-center average over all eight ordered paths, two routes from each corner to the center. The four fluxes θᵢ are independent normalized Haar angles after tree gauge fixing. This follows also by varying one distinct boundary link in each square. Insert the gauge factor P(θ₁)=1+r cos θ₁+s cos 2θ₁ at the first square. Use r,s positive, r+s<1. The other three fluxes are dynamical too. Omit faces outside this cell.

For path phases pᵢ,qᵢ write Bᵢ=(exp(ipᵢ)+exp(iqᵢ))/8, with θᵢ=pᵢ−qᵢ and xᵢ=(1+cos θᵢ)/2. Each |Bᵢ|²=xᵢ/16. Eliminating the center gives H=dI−wB†B, w=6/81, d=m²+w/4 and m²=w/4. In units ζ=√d φ, let G=dH⁻¹ denote the covariance. Set

    a=w/(16d)=1/8,     A=1−a Σxᵢ ≥ 1/2,     D=1−a Σ_{i≠1} xᵢ,     L=D/A.

The rank-one determinant is det(H/d)=A. The inverse is I+w B†B/(d A). Hence G₁₁=L and |G₁₂|²=a²x₁x₂/A², where 2 labels the opposite corner. The two-flavor weight after Gaussian integration is A⁻² before inserting contacts.

The phase derivative of each transported hopping is its link current. Along a path interior phase changes telescope. A single charged matrix element needs a return transporter, or two externally prepared opposite charges, to measure it. The same return path is used for both models. For Oᵢ=ζᵢ₁* ζᵢ₂ both endpoints are neutral, requiring no return line. A claim about a charged matrix at fixed field refers to its covariant form. There is no physical unscreened one-charge state inferred on this cell.

**Proved finite algebra.** [Lean](Face.lean) verifies gradient cancellation, the compensating endpoint and the two-path contact identity with additive phases in cleared units. In particular, for velocities of the two path phases p and q the paired charge factor has second derivative multiplier

    −p²−q²+2pq = −(p−q)².

The first two terms differentiate a single path twice. The cross term differentiates both. Dropping the first two leaves a spurious response 2p² even for a common gradient. The same cancellation holds for the two factors in any product with opposite phase velocities. In the full integral both the second action derivative and the current covariance enter the response, ⟨S″⟩−Var(S′). These are finite derivatives of smooth periodic functions with A bounded below and strictly positive P.

Insert an external angle F on one outer link seen only by square 1, holding the gauge prior fixed and rotating the matter phase. Let brackets denote the normalized flat Haar integral at F=0, with no prior or matter factor in the measure. Write W for the integrated matter weight and U for that weight times ⟨O₁ O₂*⟩ at fixed field. All functions after Gaussian integration are even in each angle. Put Wⱼ=⟨W cos(jθ₁)⟩ and Uⱼ analogously. Shifting the integration variable gives

    Z(F)=W₀+r W₁ cos F+s W₂ cos 2F,
    X(F)=U₀+r U₁ cos F+s U₂ cos 2F,      χ(F)=X(F)/Z(F).

If the same shift is applied to the whole measure, including P, **all** these integrated observables are invariant by Haar translation. The phase velocities in the conjugate Fourier terms then cancel. The fixed flat-background, no-contact matter curvature of 2 log A is a/A=1/4. The integrated matter-only curvature is different again. No photon pole is being measured here.

## Two calibrations on the same face

Let I and J be the two |ζ|² intensities at corner 1. Insert 1+u IJ in the Gaussian integral. This is a localized attractive polynomial reweighting, uniformly integrable at all finite u≥0. It changes the local contact law of the full disk. The one-flavor Gaussian moment is ⟨Iⁿ⟩=n! Lⁿ. Conditional on corner 1, each flavor at corner 2 has mean G₂₁ ζ₁/L with independent residuals. Thus

    W=A⁻²(1+u L²),
    U=A⁻² |G₁₂|²(1+4u L²).

Measure the temporal elementary Wilson square q, the matter-only twist curvature K and the paired fractional response t, all at zero twist.

    q=[W₁+r(W₀+W₂)/2+s(W₁+W₃)/2]/Z,
    K=−(log Z)″=(r W₁+4s W₂)/Z,       t=χ″/χ=K−(r U₁+4s U₂)/X.

**Certified.** Start with u=0, r=1/2, s=1/4. Hold q and K fixed by solving two linear equations for r,s at u=1/8. The exact solution is defined by these equations, with strictly positive determinant and prior certified by the interval check. [Z3](guards.py) checks the inversion and derivative reductions. Decimal figures here are rounded from the [outward enclosures](check.log).

| u | r | s | q | K | χ | t |
|---:|---:|---:|---:|---:|---:|---:|
|0|.5|.25|.33349843|.04661572|.01347132|−.24782775|
|1/8|.50066981|.00631582|same|same|.01922096|−.18648976|

The ratio of t lies between .752497501 and .752497502. This first rival spends two gauge adjustments and changes χ at zero twist. Both weaknesses motivate the following tighter test.

## Fixed gauge action and complete charged-line match

**Certified exploratory extension.** Keep r=1/2 and s=1/4 in both laws. For every even j define a balanced and an extreme insertion

    Bⱼ=I^(j/2) J^(j/2)/((j/2)!)²,      Eⱼ=(I^j+J^j)/(2 j!).

Both integrate to Lʲ. Weighting a single intensity gives (1+j/2)L^(j+1) in each case. Independent flavor phase rotations force mixed one-body covariances to zero. Conditioning the Gaussian on the first corner therefore gives the **same entire charged two-point matrix** for either insertion, for every field. The corresponding weights for the pair are (1+j/2)² and 1+j multiplying Lʲ|G₁₂|². [Lean](Face.lean) and [SMT](guards.py) check the difference j²/4 and the match algebra.

For h=4,8,16,24,32 compare

    law A     1+B₂+μ Eₕ
    law B     1+E₂+μ Bₕ.

Both preserve positivity and exchange symmetry of the two flavors. They give exactly the same W=A⁻²(1+L²+μ Lʰ) at every field, even under the external twist. Their equality extends to every vacuum gauge observable and every Wilson-compensated charged two-point reading in this cell. Define Yⱼ(F) as the integrated unnormalized pair contribution from A⁻² |G₁₂|² Lʲ with prior P. Then X_A−X_B=Y₂−μ(h²/4)Yₕ. Select μ=4Y₂(0)/(h²Yₕ(0))>0 once. This sets χ_A(0)=χ_B(0) without a relative source gain.

| h | μ | K | χ(0) | t_A | t_B | relative change in magnitude |
|---:|---:|---:|---:|---:|---:|---:|
|4|.181735|.082105|.043084|−.256566|−.262874|2.46%|
|8|.023665|.078603|.041883|−.262484|−.281969|7.42%|
|16|.001530|.075881|.040430|−.264595|−.304836|15.21%|
|24|.000167|.074949|.039831|−.264202|−.318788|20.66%|
|32|.000022|.074529|.039513|−.263425|−.328096|24.55%|

Each row compares two theories. The common K, charged and neutral calibrations need not agree between rows. The extreme terms can change even a one-site higher moment, giving a separate local discriminator. The stronger rival adds high powers of intensity, paid for by changes in the contact law. It respects the two flavor numbers and does not impose the full flavor rotation group. A pulse applied to both matter and the gauge prior would be a null test. A relative twist requires an independent reference establishing which term is held fixed.

## Lapse and stress

**Certified ambiguity given a lapse prescription.** Order four external lapse samples cyclically around the face, with second and fourth samples adjacent to the first. To any assignment of stress add the source term ξ(f₁−f₂+f₃−f₄) cos θ₁ to the action. Its uniform variation vanishes. It also vanishes for an affine profile on a square. It is gauge invariant, and the four energy changes sum to zero. A pulse at sample 1 changes the linear Wilson-square response by −ξ Var(cos θ₁). For the stronger match P≥1/4, W≥1 and [Z<8](check.py). Haar averaging (cos θ₁−q)² gives 1/2+q², so the variance exceeds 1/64. This gives a nonzero ambiguity for every nonzero ξ. It is an external mixed spatial difference if the face is spatial. No lapse dynamics, boost law, or value of Newton's constant is inferred. Absolute duration and length use supplied axes and scales. A fundamental metric remains allowed.

## Exact replay and audit scope

Run **bash replay.sh** here using Python 3.12, Lean 4.19 Std and z3-solver. [First generator](build.py) and [second generator](more.py) use ⟨xⁿ cos(jθ)⟩=binom(2n,n+j)/4ⁿ, expand D in the three spectator variables, and combine their moments by binomial convolution. The initial spectator vector was one entry short in a shifted convolution and the generator stopped before the first match. The corrected bound takes the shorter vector length.

The [separate verifier](check.py) uses D=A+x₁/8 instead. It expands (D/A)ʲ with only positive coefficients and obtains all angular moments by a walk on Fourier indices with integer weights (1,2,1), grouping corners in two different pairs. The counts are nonnegative even for cosine moments. After degree n−1 the remainder for each A^(−p) expansion is bounded by binom(n+p−1,p−1) 2^(−n) divided by 1−(n+p)/(2(n+1)), since aΣx≤1/2 and all remaining factors in the integral have modulus at most one. The checker encloses each independent moment in the proposed grid box, then propagates the boxes through all calibrations with rational outward endpoints. The log uses units of 10⁻⁹. No floating estimates are used for acceptance.

This physical audit was designed from the common architecture and the earlier studies, without using the new bulk scores. Its negative result concerns the interpretation of vacuum stiffness, charge and neutral response. A four-dimensional propagating theory still requires an independent spectral determination of the transverse photon and moving neutral pole, including recoil and contacts at the same coupling. The open cell has no thermodynamic limit, on-shell particle or dynamical clock in this calculation. It cannot reject a common speed derived for a fixed bulk law.
