# Can coupled local corrections dress one charge?

**Certified bounds under the analytical reductions below.** No product of bounded-range spatial phase corrections to a charged string has persistent bounded-energy overlap in the compact disk. The corrections can couple several circulations, use all the links, and even include local amplitude filters with zeros. Maintaining a two-step ratio of .01 needs interaction range at least of order √log R for this class. A second test constructs a charged rail with an explicit two-step effective energy ceiling **5.300296 + 4.492768 R**. Its cost grows with wall distance and its overlap fails. The isolated bulk upper edge remains open.

[Design](plan.md) · [Rail](rail.md) · [Amplitudes](amplitudes.md) · [Span](span.md) · [Lean](Patch.lean) · [Z3](guards.py) · [Route and Fourier checks](check.py)

## Model and measurement

Use the [previous disk and conditional bounds](../../LAW-0199/compact/README.md) with 256 replicas, m=.1, both plaquette calibrations and any g>0. Gauge transformations are fixed at the conducting faces, fine sup-radius 2R. All energies use the prescribed coarse time step and all spatial costs use supplied fine links. Counts alone set neither scale. A fundamental metric remains possible.

Write D for the spatial dressing at the first endpoint, and D_T for its translate at lag T≥2. Use the original stationary positive transfer. Z=E|D|² is positive and finite. The static reading A uses D and the opposite dressing at T joined by a straight temporal transporter, divided by Z. The charged reading C(T) uses the corresponding pair of matter fields instead of the transporter. At fixed links and disk auxiliaries the equal-site propagator lies between 1/d and 1 with d=1.51. Thus Z/d≤C(0)≤Z. By positivity the fraction at energies ≤E is at most exp(2E) C(2)/C(0). Remove the wall first.

## A phase has to be sensitive on each cut

Suppose D=U H. The phase U has modulus one, transforms with the required charge and is a product of measurable phase factors, each involving a set of fine spatial links of sup-diameter ≤b in link midpoints. H≥0 is a gauge-invariant product of nonnegative finite factors of that range. Use integer b≥0. Only the full phase and full amplitude need have these transformation laws. If H vanishes we require a phase extension of that form there too. This includes an integer string times arbitrary coupled local functions of plaquettes. Spatial position, arbitrary fixed coefficients and exact link readings are free inputs.

Take outward-oriented edges crossing a cut from radius 2r to 2r+1, 1≤r<R. Freeze everything outside the cut. Adding an angle to every cut link shifts U by that unit harmonic, by the interior gauge rotation. Sample an integer label vector k with probability |Û(k)|² in the **Haar** Fourier series on the cut. Parseval gives total probability one, and Σ kᵢ=1 by charge, with orientation chosen accordingly.

* The joint characteristic function for label coordinates S equals the Haar mean of U(θ+α_S) / U(θ), translating just those coordinates. This ratio depends only on cut links within b of S. For i farther than 2b from S the ratio for the combined translation factors, since no factor touches both. The two ratios have disjoint input sets under independent Haar angles. Hence kᵢ is independent of the entire remote family.
* There are at most q=6(4b+1)² cut links within 2b of i, counting i. Each of the six faces has a two-dimensional unit mesh. Some i must have Pr(kᵢ≠0)>1/(4q). Otherwise let Bᵢ be the event kᵢ≠0 and induct on sets S of avoided events. Deleting the neighbors of i gives T. The mass of Bᵢ avoiding S is at most 1/(4q) times the mass avoiding T by independence. If T is smaller, at most q removed events each cost at most 1/(2q) of the latter mass by induction. This proves the 1/(2q) bound for S. Successively avoiding every event would then leave positive mass, impossible for unit flux.
* Mark the patch of cut variables within b of that i. The Haar mean over all these variables has modulus ≤1−1/(8q), **for every fixed choice of remaining cut variables**, up to null sets. Indeed averaging first in i alone, the mean squared modulus of this average integrated over the other variables is 1−Pr(kᵢ≠0). Its modulus depends only on the marked patch by cancellation of all untouched unit phases. Apply Cauchy in the patch. This is the step that turns average Fourier sensitivity into uniform conditional dephasing.

## From Haar to the actual disk

Take n=⌈(R−1)/(b+2)⌉ cuts, starting at r=1 with spacing b+2 in r. Fix links outside their union to select patches as above. No factor touches two cuts, so a selected index depends only on those exterior links. Pick the first qualifying index in a fixed order. Now condition on all other links, auxiliaries and restored Gaussian matter fields. Each Wilson term and matter route touches at most one patch by spatial range at most two. The conditional law factors, as do U and H across patches.

Use Bₑ from LAW-0199, the sum of route-incidence weights on e multiplying the arithmetic mean of squared endpoint fields, summed over flavors and replicas. It bounds the absolute log weight from matter terms touching e. Put Y=Σ Bₑ/q on all marked links. Conditional on all links and auxiliaries, E exp(Y/200)≤exp(380n/200) by the earlier Gaussian trace and row bounds. Each shell uses total weight at most one, and the choice was fixed before integrating the matter. Thus Y>400n has conditional probability at most exp(−n/10). Otherwise at least n/2 patches have B sum ≤800q. The variable log density on each such patch has absolute value ≤(6·17+800)q, so normalized conditional density dominates ε=exp(−1804q) times normalized Haar. The phase mean modulus is then at most 1−ε/(8q).

Even if the amplitude is sharply selective, on a good patch

    |E[U H]|² / E[H²] ≤ E[(Re(λ U))₊²]
                           ≤ (1+|E U|)/2 ≤ 1−ε/(16q).

Choose the unit λ rotating the mean to the positive real axis and apply Cauchy. Zero second moment gives zero contribution. All other patches use Cauchy alone. Multiplication gives exp(−nε/(64q)) suppression relative to the conditional root mean square of D. The temporal line, second endpoint and both matter insertions were held fixed.

For clarity on normalization, use outer Cauchy to extract √Z from the conditional second moment of D. The other factor for the charged test is at most √(2Z), by the conditional Wick bound for two matter fields. For the bad event instead return to the unconditioned numerator restricted to that event, then condition on all links and auxiliaries. Cauchy gives √2 exp(−n/20) on the matter insertions and E|D D_T|≤Z. The good/bad flag depends on no marked variable once matter and exterior links are fixed. The static test uses 1 in place of √2. Consequently

    max(|A|, |C(T)|/C(0)) ≤ 5 exp(−nε/(64q)).

Thus .01 requires n≤64q exp(1804q) log 500. This asymptotic bound is extremely weak at accessible sizes. It complements the independent area cost for total links read in LAW-0199. In particular a small total number of reads and a short interaction range are separate obstructions. For a coherent sum of such insertions with coefficients aⱼ multiply the bound on C(2)/C(0) by

    (Σ |aⱼ| √Cⱼ(0))² / C_sum(0)

using the triangle inequality for the positive lag-two form. Bounded costs still fail. If the coefficient-weighted diagonal sum Σ |aⱼ|² Cⱼ(0) ≤ M C_sum(0), then .01 needs at least exp(nε/(64q))/(500 M) branches by Cauchy. Incoherent mixtures have no such enhancement.

## A finite positive trial, with costs

Take R straight coarse steps to the wall. For each retain all K routes between those endpoints via faces using only spatial axes. A face of dimension j contributes 1/[54·2ʲ(j!)²] per ordered pair of half-paths. Divide this local sum by its flat weight s=1/27. Multiply the R factors into D with appropriate orientation. Each step uses at most 54 distinct fine links after cancellation, with 125 distinct characters before wall identification. They fit in a box of fine side two. At zeros extend the phase by the straight character on that step. The preceding obstruction applies with b=2. At each r=1,…,R−1 only nine axial edges can cross the cut, at transverse coordinates in {−1,0,1}². The [prior reciprocal-width bound](../../LAW-0199/compact/README.md) thus gives the much stronger finite-size ceiling 4 exp(−(R−1)/(6810·9)) on either normalized reading. Z≤1. Its size matters for normalization.

At fixed auxiliary radii the cosine correlations of the link and auxiliary angles obey the [Ginibre comparison](../../LAW-0195/force/README.md) by the expansion into positive cosine interactions. The square of the modulus of any retained route sum is a nonnegative linear combination of cosines. It follows by expanding products into cosines and applying positive correlation repeatedly that

    E[|D|² |D_T|²] ≥ Z (z/s²)^R,    Z ≥ (z/s²)^R,
    z = 3443/15116544,    z/s² = 3443/20736.

Indeed z is the sum of squared grouped coefficients for one unnormalized step. An independent count cancels the common ordered transverse suffix of the two half paths. With j active axes left, their last axes may coincide only on the longitudinal axis. For fixed signed transverse choices this gives (j!)²−(j−1)((j−1)!)² reduced routes. Restoring any ordered suffix of unused signed directions gives their grouped weights. The resulting class counts are 1, 12 and 112. Equal characters supply the constant z and all remaining terms have nonnegative means. Pinning wall links can only add coincidences. For the first bound keep the actual first-end norm at fixed radii and use the uniform floor on the second, then integrate. This avoids assuming the two radial configurations are independent.

Retain in the charged inverse the same routes out to the wall, two straight time steps there of weight k=1/108 each, and the reversed family back. Their phase sums pair exactly with the endpoint probes. Immediately before each outgoing spatial step and after each returning spatial step allow any number of self hops with identical outgoing and returning half paths. The available weight is c=Σⱼ binom(4,j)/(54 j!)=209/1296 on the interior corners. Every omitted complete walk has nonnegative average against the probe pair by Fourier positivity. Summing the geometric series gives

    C(2)/C(0) ≥ (k²/d³) [ z/(d−c)² ]^R,
    −½ log[C(2)/C(0)] ≤ 5.300296 + 4.492768 R.

This improves the slope 5.094241 of retaining only the direct axial paths without self hops. Positive transfer makes the effective energy a finite-box upper bound on the visible spectral bottom. The upper bound diverges. More strongly the support bound forces this probe's effective energy to diverge, while the spectral bottom could stay finite with vanishing overlap. The net-electric floor .194267, independent charge-pair floor .388534, shallow window and unresolved long-range strength remain unchanged.

## Review and failure record

**Proved in Lean** are the local-lemma induction for common-denominator masses under the indicated split and union assumptions, nonzero flux, shell separation and good-block counting. **Certified** by Z3 are the real scalar implications, including the same induction step without rational discretization. Exact enumeration and Arb check the rail constants. An initial arithmetic guess s=9/216 failed. Direct counting gives 1/108+4/216+4/432=1/27. The slope rule was unchanged.

The cyclic tests enumerate a binary cut with a truly coupled phase given by one bit times signs from adjacent pairs of bit differences. Its Fourier labels pass the remote independence check. A sum of twelve separate single-bit characters has uniform one-hot labels, with remote dependence. Using its labels as independent would be invalid. Odd majority on 2m+1 bits has unit modulus and each label is active with probability binom(2m,m)/4ᵐ by conditioning on the tie of the other bits. This tends to zero, bounded by 1/√(m+1) by induction. The global rule evades the local argument. Neither cyclic control establishes an overlap in the physical disk. The [bounded-link rival](../../LAW-0199/compact/README.md) still evades the density hypothesis, and a lone integer string still has a unit Fourier label on every cut.

[Replay](replay.sh) with Python, python-flint, Z3 and Lean 4.19. I used the earlier Gaussian, cosine and spectral comparisons and independently derived the locality and rail tests. The analytic Fourier, probability, geometry, transfer and limiting arguments are outside the proof assistants. A viable next challenge is to coordinate the phase across whole cuts and bound its conditional noise under the disk measure. No actual preparation protocol, screening length or isolated particle follows from these tests.
