# When does mirror intensity fall below one part per million?

[Plan](plan.md) · [Casimir and Arb](sector.log) · [Lean](Mass.lean) · [Exploratory rival](rival.md) · [Z3 and exact checks](rival.log) · [Replay](replay.sh)

**Certified for a constrained preparation of the same periodic interacting Hamiltonian.** At maximal 6Y with an empty neutral sector the low Nᶜ mirror addition weight exceeds 10⁻⁶ on odd sides 17 through 23 and falls below it on every odd side ≥25. At L=1023 it is 3.47×10⁻¹³. The [original ground](../../LAW-0212/color/README.md) minimized over neutral charge remains unresolved. The constraint changes the state. A negative-frequency line below shows exactly why one cannot use this preparation as that ground. Support alone gives no detector decision.

## Physical preparation

Take the local gap-restored action of LAW-0212/color, untwisted, no momentum-space patches. At maximal total 6Y every positive-charge orbital of c and d at each site is occupied, every negative one empty. There is one Nᶜ spin doublet per field with zero charge. Charged hopping and mixing are blocked. Filled color triplets have unit determinant and neutral modes are singlets. A Gauss-invariant ground of the links factors out for arbitrary electric and magnetic couplings. The mirror empty/full vertex cannot act on a site with charged orbitals both filled and empty.

The remaining total Nᶜ number is conserved on this face of charge space. For example, in the chiral even-subset basis indexed by five bits, the five Cartan weights are proportional to 1−2bit. Hypercharge is the subset sum of (−2,−2,−2,3,3), and Nᶜ is the empty subset. The total bit Cartan along the all-ones vector distinguishes neutral occupation when other occupations are frozen. It commutes with color, the onsite Casimir and the empty/full vertex (the sum of all weights vanishes). Use the sector with neutral number zero. This state has even parity and is a ground under both constraints. External preparation must supply the extensive charge, and the probe supplies neutral Cartan charge.

**Exact finite computation with analytical reduction.** For N=0,1,2 neutral d modes occupied at a site the Casimir is diagonal. For N=1 the two possibilities have different spin occupations preserved by the Casimir. For each of the five Cartan pairs, square the sum of occupied signs and divide by four. For each distinct bit pair there are four generators, each flipping both bits with matrix element of magnitude 1/2. In the norm squared, distinct allowed moves end at orthogonal occupation vectors. Thus each occupied-to-vacant bit-pair flip contributes one after summing generators. [sector.py](sector.py) counts them.

| 6Y | Casimir for N=0,1,2 | Including 16J and odd subtraction | First shift |
|---|---|---|---:|
| maximal | 112, 429/4, 105 | 144,112,137 | −32 |
| minimal | 105,429/4,112 | 137,112,144 | −25 |

Add a positive x-helicity neutral mirror at axis momentum p=2π/L and use the commuting visible zero-mode Majorana as parity spectator. The latter changes the neutral charge too, costs zero energy and leaves the line weights unchanged. Removing the spectator gives the same distribution across parities. The single active neutral has exact matrix

    [ k      W  ]
    [ W   −k−g  ],   k=sin p,  W=1−cos p,   g=32 or 25.

Let x=g+2k, r=√(x²+4W²). The upper pole e=k+2W²/(x+r) lies between k and 3k/2 since W/k=tan(π/L)<1/5. The other pole k−(x+r)/2 is negative. Thus a detector accepting positive frequencies through 3k/2 sees only the upper pole with raw mass (r−x)/(2r), before detector efficiency. A signed cutoff including all negative frequencies would give a different answer. The branch with the negative shift can be accessed even with parity restored. Consequently this is an excited preparation if the second Cartan constraint is removed. At full neutral filling Pauli blocking instead makes addition impossible.

[Mass.residue and shrink](Mass.lean) prove the normalized eigenvector ratio and its monotonicity in W/x. This ratio increases with p because the derivative of W/x has numerator g sin p + 2W. Arb brackets the last passing and first failing odd sizes. Leading mass for g>0 is 4π⁴/(g²L⁴).

| Control | Last pass | First fail |
|---|---:|---:|
| Maximal 6Y, neutral vacuum | 23 | 25 |
| Minimal 6Y, neutral vacuum | 27 | 29 |
| Maximal, no odd subtraction | 29 | 31 |
| Minimal, no odd subtraction | 37 | 39 |
| Free g=0 | 1569 | 1571 |

## A sharp test for the unrestricted ground

**Proved in Lean with analytical application.** Let aᵢ be the measured visible addition weights in the band, xᵢ=(eᵢ−k)/W. The parent commutator gives mirror weights bᵢ=aᵢ xᵢ². Thus the exact criterion is a visible second moment above 10⁻⁶ in these units, including the probability of missing the band. For known membership and exact weights, if |yᵢ−xᵢ|≤d, [Mass.precision](Mass.lean) bounds the estimated second moment by (1+d)Σbᵢ+d+d². Exchange the frequencies for the reverse bound. As both true spectral masses sum to at most one, the absolute error is ≤2d+d². With d=4.9×10⁻⁸ it is below 10⁻⁷. At L=1023 this requires absolute energy resolution around 9.24×10⁻¹³ in hopping units. This test costs spectral access, baseline calibration, narrow passbands and sufficient counting accuracy. No such spectrum has been measured. Band-edge uncertainty and a decision inside the error margin would require additional information.

**Rival, exact algebra plus Z3.** The visible commutator, canonical normalization and nonresonance alone cannot imply the decision. Even impose d diagonal −k in a free quadratic surrogate, thereby fixing a third visible moment. Choose 0<δ<1, k<t<2k and set

    b=t+2k/δ,    λ=δW²/(tb),    a²=(1−δ)W²/(1−λ).
    Frequencies     k+a          k−a          k−b          k+t
    c weights       (1−λ)/2      (1−λ)/2      λt/(b+t)     λb/(b+t)

Here 0<λ<δ and 0<a<W. In this eigenbasis take the visible vector to be the square roots of the weights and d to be that vector multiplied componentwise by the centered frequencies divided by W. The first three centered moments are 0,W²,−2kW². Thus c,d are orthonormal, Hc=kc+Wd and ⟨d,Hd⟩=−k. Fill negative levels, leave positive ones empty. Exactly the first two poles lie in the target band and their mirror weight is **1−δ**. No single-particle pole equals k. For δ=1/2 and 9999999/10000000 both decisions occur with all absolute one-particle energies below 4.

Even full Fock differences avoid k for generic t in these two examples. Each candidate is an integer combination of the four frequencies with coefficients in {−1,0,1}. To equal k identically, the coefficients multiplying t and a must vanish because a is a nonconstant bounded algebraic function on t>k with a finite limit at infinity. Equal coefficients j on the near pair and n on the far pair then require 2(j+n)δ−2n=δ. [Z3](rival.py) excludes both cases. A generic t avoids the finitely many exceptional equations. This rival spends two extra orbitals and changes the interactions. It challenges inference from the calibration, without solving the original many-body spectrum.

## Color running at fixed free budgets

For the [91-group tower](../../LAW-0213/species/README.md), assume the same separate continuum one-loop SU(3) rule as LAW-0212/color. Repack triples of identical groups as a single triplet without changing any free mass, charge or multiplicity in the integrals. The 18 light and 51 fully charged heavy groups permit up to 6+17=23 such triplets. The final heavy group has neutral partners. With h=1 if the visible quark partners are triplets, h=0 otherwise, and n complete repackings, b=−7+2h+n in 16π² dg/d ln μ=b g³. Strict asymptotic freedom requires n≤6 or 4 respectively.

Allowing independent spin repacking gives Dirac classes 18,52 and complex scalar classes 36,102,2. For d,s packed triplets, 6b=−42+12h+4d+s. Of 57,330 multiplicity choices, 8,521 are negative for h=0 and 3,098 for h=1. Zero cases number 586 and 331. These are counts without a prior. Repacking assumes compatible charge signs and no new gauge dressing of the fitted free response. Confinement and nuclear masses remain open.

Run bash replay.sh with the parent toolchain. Time uses Hamiltonian evolution and supplied energy calibration. Length uses background pitch and Fourier preparation. A fundamental metric with identical records is allowed.
