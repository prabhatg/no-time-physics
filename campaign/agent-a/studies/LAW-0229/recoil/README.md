# A closed kick leaves a measurable quadrupole

[Protocol](plan.md) · [Supplement](extra.md) · [Z3, Arb and angular tests](check.py) · [Log](check.log)

The [dipole](../../LAW-0228/review.md) cannot detect an internal kick from outside a closed apparatus. The second angular harmonic can. It reads the product of gravitational coupling and anisotropic stress. A tracking arm can still imitate that product. A stronger test uses a separately calibrated bound on **all** incoming conjugate momentum and a hard transverse aperture.

## Local scattering and the observable

Use the [flat transfer model](../../LAW-0228/route/README.md). Write lengths in a and null momenta in E. Each of two banks comprises eight positive massless rays with P⁺=1/4 each, moving with transverse velocity of magnitude 1/100. They converge on a common vertex from octagonal directions. A local rule for each opposite pair redirects the momenta into an opposite pair on the selected axis, or passes them through. A setting can be carried as a degenerate internal label on the incoming rays. This costs no extra momentum in the point model. We have no dynamics that creates or resets those labels for free.

Write k=Pˣ+iPʸ and e=P⁺. At every turn the outgoing P⁻=|k|²/(2e) is unchanged, total transverse momentum is zero and all angular momentum components balance at the common event. Total P⁺=4 and P⁻=.0002. All rays on the outgoing cut U=100 have |z|=1 and v−v₀=.005. No reaction mass at rest or remote simultaneous kick is needed for this collision. This is a local positive kinematic implementation at the source. It does not close the external probe or its readout.

The profile under test is F(φ)=g Σe log|R exp(iφ)−z|, with R=2. For |z|<R, expansion of the logarithm gives

    −4R² mean[exp(2iφ) F(φ)] = g M₂,    M₂=Σe z².

After free flight M₂=U² Σ k²/e for this vertex. Its modulus is bounded by I=Σe|z|²=2U²P⁻. A turn to x or y gives M₂=4 or −4 when both banks turn, while the dipole stays zero. At a general vertex the same quantity is continuous with continuous first derivative by conservation. In a conserved field with decaying boundaries its second derivative is twice the integral of Tˣˣ−Tʸʸ+2iTˣʸ on the null cut, by twice integrating the conservation law by parts. The quadrupole probes shear. It cannot measure an isotropic pressure or the exterior Ricci trace by itself.

**Sampling.** For N≥5 points and |z|≤qR the harmonics jN±2 imply an absolute moment error ≤4gR²Σe q^(N−2)/[(N−2)(1−qᴺ)]. At N=4 a rotated pair at π/4 reads zero even for |M₂|=4. At N=8 the x example reads 4.086605, at N=16 it reads 4.000146. These angular evaluations are numerical. The four-point discriminator below uses the actual logarithms including their aliases.

**Tracking.** At full coupling, switch one bank and leave the other as an octagon. At half coupling, switch both banks. Incoming powers, radial moments, outgoing totals and recoil agree. On the eight-point grid the octagon contributes a common constant by rotational symmetry. Every angular difference is identical between the two models. Sixteen samples expose a spread of .00195313 for this particular octagon. A bank with as many identical directions as the grid defeats this fix. The switch difference cancels a static contribution at every angle. Resolving the outgoing power by direction or measuring a second radius provides additional information. The rival uses correlated choices, which are possible because both beams meet locally.

## Force a one-sided separation

Switch **both** banks to x at full coupling. Compare against all positive half-coupling layouts with independently bounded total power ≤4.004, actual radial second moment I≤4.004 and radius ≤1.5. The radius is a separate record. In the ideal point-vertex null model, the moment follows from an early measurement of P⁻ at known U. For distributed preparations one needs the initial moment, its slope and any intervening trace and boundary stress. This comparison does not assume a particular angular distribution in the half model.

Use a coherent superposition of two counterpropagating probe rays at ±y versus two at ±x, each ray carrying p/2 with 4GEp=1. Both rays propagate against the source. Set the analyzer orientation so the calibrated differential is

    Δ=[F(π/2)+F(3π/2)−F(0)−F(π)]/2
     =g Σ (e/2) log |(R²+z²)/(R²−z²)|.

An individual absolute contribution is at most ge atanh(|z|²/R²), with equality on either axis. Since atanh(x)/x is increasing, the ideal half-model magnitude is at most I atanh((1.5/2)²)/(2×1.5²). The ideal full value is 4 atanh(1/4)=1.02165125.

Allow independent absolute displacements .002 of each probe and each full-model source. At full power allow relative weight error .001 and bounded additive phase .01. The half-model cap applies to actual source positions. For log distance with relative displacement ≤d<1, the absolute error is ≤−log(1−d). With W=4.004 this gives

    full Δ ∈ [.999,1.001]·4 atanh(1/4) ± [−2W log(1−.004)+.01],
    half |Δ| ≤ W atanh((1.5/2)²)/(2×1.5²) − W log(1−.002/.5)+.01.

Arb gives full [.978533,1.064770] and half |Δ|≤.592377 rounded outward. The full displacement allowance does not by itself imply I≤4.004. The full lower bound even allows that extra uncertainty. Exact full rays satisfy the common constraints.

**Statistical gate.** Set the reference phase to .785454882, the midpoint of the closest endpoints. The ideal conditional sign mean is V sin(Δ−reference), with .85≤V≤1. The full interval and both extremes of the half interval stay in the monotone lobe. The two possible means are ≥.1630989 and ≤−.1630989 before silence. At most .1 missing probability per setting, even selectively chosen by sign, changes each mean by at most .1 when silence scores zero. Record one sign or zero per launch, including all failed detections. Assume independent preparations and no false signs, revocations or unresolved outcomes apart from that silence. Classify by the sample mean sign. For n attempts the simultaneous radius √(2 log(80)/n) covers two setting means with probability ≥.95 by Hoeffding. The .06309 margin passes at 10⁴ and 10⁵ attempts, while 10³ fails this sufficient bound. These are design calculations with no observed launches.

For a calibrated angular profile Δ=gA, fixed V and independent detection η, Fisher information per launch is ηV²A² cos²(Δ−reference)/(1−V² sin²(Δ−reference)). A free A leaves g unidentified. Selective missingness can also erase local information even where the two separated hypotheses can be tested.

**Remove the aperture.** Keep all total powers, zero dipole and I=4. In the half model put fraction 1/(4q) of the weight in a symmetric x pair at radius 2√q and the balance at the center. A common vertex can split into these positive outgoing rays with fixed total four-momentum because I fixes P⁻. Individual outgoing velocities differ in this extension. The reading at R=2 is atanh(q)/(2q). It equals the full prediction at radius 1.96105212 with outer weight fraction .260029. At R=3 this specific rival gives .2374545 against .4462871. This is a test of the projected-sheet model with different longitudinal offsets. An unbudgeted tracking bank that simply duplicates the full source defeats every radius if the incoming powers are not measured.

## Physical scope

The clock U and radius a are supplied by a calibrated flat frame. Order records alone have not prepared the source, verified enclosure or supplied the analyzer. A fundamental metric generating these records remains viable. The assumed transverse projected log law omits finite-velocity corrections, massive exchange, boundary fields, dephasing from recoil and probe-induced motion. The .01 allowance requires independent validation of their combined effect.

As a supplementary scale check take G=1, E=1000, a=10¹². The full opposing probe momentum p=.00025 is 6.25×10⁻⁸ of the incident bank power, and 4GE/a=4×10⁻⁹. With rms width .002a, each half-ray has a diffraction floor on transverse spread divided by longitudinal momentum of 2×10⁻⁶. This avoids the specific high-momentum obstruction of the small-radius proposal, at a much larger supplied length. An rms width does not certify compact support. Detector tails, which-path recoil, free evolution, preparation, extra stress and coherent phase recovery remain unpriced. No claim of a working apparatus follows.

Z3 checks six polynomial or linear exclusions and one free-anisotropy witness. The logarithm and stress reductions are analytical. Arb checks the phase, probability and radius inequalities. The original forecast was amended after inspecting aperture margins as recorded in [the supplement](extra.md).
