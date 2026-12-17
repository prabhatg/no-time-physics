# A test of changing expansion with order statistics

[Forecast](curved-plan.md) · [Additional discriminator](shape-plan.md) · [Exact algebra and interval tests](shape.py) · [Log](shape.log)

## A · When empty intervals give the right wave

Take a positive smooth spatially flat scale factor a in conformal coordinates. Hold the conformal time separation D fixed and approach the light cone from the interior, writing σ for the positive flat squared interval. A thin diamond has volume

    (πσ²/24) W(D) + o(σ²),
    W(D) = 6 ∫₀¹ x(1−x) a(xD)⁴ dx.

To see the weight, take null coordinates scaled by their full extents so the tips are (0,0) and (1,1), with transverse squared radius in units of σ. At (x,t) it is at most min(xt,(1−x)(1−t)). Integration over t gives x(1−x)/2. The measure includes πσ²/2 and conformal time tends uniformly to xD as one null extent shrinks. This is the thin limit at fixed chord, distinct from bringing both tips together.

The direct empty-link amplitude relative to the exact conformal Green function is

    A = a(0)a(D)/√W.

Normalize a(0)=1 locally and put a(v)=1+pv+rv²/2+O(v³). Then A=1+(r−2p²)D²/5+O(D³). Requiring equality for every short chord at every origin forces (1/a)″=0. Conversely [Cone.affine](Cone.lean) proves the full integral for a=1/(1+pv) with pD>−1. Thus flat and constant-H examples conceal a genuine restriction of the bare rule. Even a local scalar mass shift produces only interior tails and cannot fix the principal sheet weight.

## A/C · A correction that an order can test

Use two independent volume draws in the thin diamond. Let c be the probability of comparability in either direction. For fixed long null coordinate x, the squared chord from the lower tip to the selected point in units of σ is xZ with density 2(1−Z) on 0<Z<1. Indeed at fixed Z the allowed t ranges from Z to 1−x+xZ and the transverse change has Jacobian x. So E Z²=1/6. Average the subdiamond volume and double for both directions. With h(x)=a(xD)⁴,

    c = 2 ∫₀¹ x³(1−x) h(x) W(xD) dx / W(D)²
      = 1/10 + 2(r−2p²)D²/525 + O(D³).

The two integrals yield a short-chord relation A−1=(105/2)(c−1/10)+O(D³). Multiply the measured amplitude by 1−(105/2)(c−1/10). [SymPy](shape.log) checks the series and [Arb](shape.py) evaluates the limiting integrals. The correction is calibrated on a separate dense order in matching geometry. A single empty link contains no comparable pair. Identifying matching preparations and a thin interval family remains an independent resource.

| a(v) | D | c | Bare / required | Corrected / required |
|---|---:|---:|---:|---:|
| 1 and 1/(1+v) | .25,.5,.75 | .100000 | 1 | 1 |
| 1+v | .25 | .099632 | .980412 | .999356 |
| 1+v | .50 | .098863 | .937696 | .993648 |
| 1+v | .75 | .098004 | .886693 | .979600 |
| (1+v²/2)/(1+v) | .25 | .100277 | 1.014751 | .999986 |
| (1+v²/2)/(1+v) | .50 | .101151 | 1.062470 | .998255 |
| (1+v²/2)/(1+v) | .75 | .102534 | 1.139724 | .988110 |

The bare rule misses 1% on all six challenges. The correction passes four. Keep both failures at .75. The reciprocal powers use the positive binomial expansion in D(1−x)/(1+D) through 80, bounding subsequent term ratios by .45. The fourth power of the numerator is below 4 on those rows. Uniform h error ε<10⁻²¹ shifts W by at most ε and the unnormalized quadratic numerator by at most 10ε since the positive kernel integrates to .1. The limits and their series are analytical. These interval evaluations are conditional on the thin limit. Detecting a .01 fractional correction needs c precision around .00019. Even treating disjoint pair draws as independent, at c≈.1 the standard deviation .3/√n needs roughly 2.5 million pairs for that precision. Reusing pairs on one finite record does not yield that many independent draws.

## A · Adding a charged probe on the same sheet

For a complex scalar on the prescribed metric take a covariant kinetic term and potential t+ξR. Conformal rescaling to χ=aφ leaves the flat charged operator plus V=a²[t+(ξ−1/6)R]. A constant comoving magnetic field b in symmetric gauge with straight Wilson factor U produces an additional b² z/4 on the direct radial sheet, where z is squared transverse conformal separation. The term linear in the radial gradient vanishes by antisymmetry. A pure gradient contributes only endpoint phase. Insert the negative residual on a sheet and integrate the next sheet. On the light cone the two-step angular integral collapses to the uniform chord parameter u, the Wilson phases multiply to U, and transverse square on the first step is u²z. Thus the leading interior field at the cone divided by U is

    −[∫₀¹ V du + b² z/12] / (8π a₁a₂).

Higher bounded insertions vanish at that boundary by the shrinking interior phase volume. In de Sitter ∫a² du=a₁a₂ for a reciprocal affine a, giving the shift t+(ξ−1/6)R and b² z/(12a₁a₂). At minimal t=0 and b=0 the sign and magnitude match [the full solution](cone.md). Reversing charge conjugates the phase and leaves this real term unchanged. For example at a₁a₂=1/2, z=1, b=±1, H=1, t=0 the coefficient inside the physical brackets is −11/6 for minimal and +1/6 for conformal coupling. Straight transport alone misses this tail. [Z3](shape.log) checks the reduction after the chord integral. The [spin test](spin/README.md) is separately in flat space. Curved spin transport, backreaction, vacuum choice and the determinant regulator are still missing. No gauge field is inferred from empty intervals.
