# Finite duration, the missing position and the gravity phase

[Main derivation](README.md) · [Finite-duration plan](duration-plan.md) · [Transfer code](finite.py) · [Scores](finite.log) · [Information plan](info-plan.md) · [Triple code](fisher.py) · [Information](fisher.log)

## A rectangular null pulse

Take normalized focusing q(z)=k/w on the interval of width w about α, zero elsewhere. Here k=4GE U/R². The two source-free wings have lengths l=α−w/2 and r=1−α−w/2. The central solution has angular frequency ν=√(k/w). For a constant focusing q, propagation of a Jacobi vector (f,f′) across length L uses

$$
\begin{pmatrix}
\cos(\nu L) & \sin(\nu L)/\nu \\
-\nu\sin(\nu L)&\cos(\nu L)
\end{pmatrix},\qquad \nu=\sqrt{q}.
$$

Use the free limit for q=0. Write the product for the two wings and the pulse as M, D=M₁₂. The initial and final section parabolas have coefficients M₁₁/D and M₂₂/D. The cubic observables of the [untagged reader](README.md) are these coefficients times √W. Check D>0, νw<π/2 and positive Jacobi fields on the segments. Positivity follows from the initial free wing, positive sine and cosine in the pulse, then a linear interpolation to D>0. The diameter follows by maximizing 4j. When the maximum is inside the pulse, the maximizing offset from its start is

    [νw + arctan(νr) − arctan(νl)]/(2ν).

The formula comes from multiplying the two sinusoidal solutions from opposite ends. Otherwise the maximum lies at the stationary point of a wing. The measured diameter is the largest transverse section, not a simultaneous reading on a distant rod.

**Misspecification check.** At α=.5 a separate [direct integral](untagged.py) uses the product of the two central solutions and adds the wing polynomials. Match b and c with an impulse, then set its T to reproduce the total mean count. The inferred time is within 1% in all six symmetric finite pulses. The maximum diameter misses 1% in four. For w=.25 and k=2 it is too large by 5.60845% while T is low by .45191%. The two cubic coefficients and total volume alone fail. The raw threshold probabilities retain two nuisance coefficients per wing, so this is not a claim about equality of the whole order law.

**Controlled alternative.** Supply the finite family in [the second protocol](duration-plan.md), including its held-out combination, with no per-trial parameters. All nineteen candidates have a source-free wing extending to at least .23532 in square-root volume coordinates. The original .24 threshold misses one boundary, so the frozen fallback shrinks the three thresholds in both directions by .8. The minimum separation of the two-component coefficient vectors in maximum norm exceeds .00283815. Admit every member compatible with the two empirical coefficients within their [simultaneous radii](README.md). Reject unless the set is a singleton. On the concentration event the correct template is the only one remaining when twice the radius is less than the separation. The radius at λ=10¹⁵ is .00339723 and at 10¹⁸ it is .000115934. Thus 10¹⁸ is the first tested exposure to guarantee selection. Once selected, the count-ratio factor alone bounds both relative duration and diameter uncertainty, below 1% there. This is conditional on membership in a discrete family. No uniform finite bound for arbitrary smooth profiles follows.

## A different record separates matched impulses

**Analytical.** Add an auxiliary constant η to q over the whole interval, including both wings. This is a derivative of the propagator in the evaluator, not a new physical knob. Let D(η)=Sη(0,1). The inhomogeneous Jacobi equation for its derivative gives

    −D′(0) = ∫ S(0,z) S(z,1) dz,
    D″(0)/2 = ∫_{x<z} S(0,x) S(x,z) S(z,1) dx dz.

Consequently W=−6D′/D. A random interior event at z has position density 6j/W. Its lower-volume function is

    F(z)=6 ∫₀ᶻ S(0,x)S(x,z)dx / [W S(0,z)].

Indeed the numerator divided by S(0,z) is the integrated lower subdiamond cross-section factor. It multiplies the square of the fraction of available shifted v used by the event. Conditional on z this fraction has density 2(1−Z), so the expected predecessor fraction is F(z)/6. Averaging and counting both chronological orientations gives

    c_pair = (1/3) E[F] = 6D″/(DW²) = D D″/(6D′²).

For no wave, D=sin(√η)/√η and c_pair=1/10. With arbitrary finite focusing this derivative test probes more than the two outer coefficients. [Arb series](finite.py) to order two give nonzero gaps for all nineteen finite pulses against their matched impulse inverses. The smallest absolute gap is 1.2687×10⁻⁶. The code evaluates these gaps with interval enclosures including uncertainty in the root. It also checks both matched coefficients explicitly.

The total pair fraction is a U-statistic on M points. Conditional on M, a disjoint random matching has floor(M/2) independent Bernoulli edges and the same conditional mean given the events as the all-pair fraction. Jensen and Hoeffding therefore give tail ≤2 exp[−2 floor(M/2) ε²] about the true pair mean. For two fixed candidates choose ε=gap/2. A midpoint test costs at most 5% per hypothesis with M=2 ceil(2 log(40)/gap²) events. This gives at most 9.17×10¹² in the hardest listed comparison. The auxiliary test assumes fixed rival parameters. Applying that threshold after fitting both models on the same data would not have the stated coverage.

## Information with no inner marker

**Numerical lower bound with analytical reduction.** Condition on M events and partition them independently of their positions into disjoint triples. The complete order includes this experiment. For the impulse family parameter θ=(α,u), each triple has five unlabeled oriented shapes. Let G be the upper analogue of the lower volume function F in this section. Put A=E[F²]/15, B=E[G²]/15 and C=E[FG]/90. These follow by integrating the two allowed v fractions over the uniform simplex. The probabilities of a chain and the two oriented forks are 6C, 3(A−2C), 3(B−2C). Complete the one-edge and empty probabilities from the expected edge count 3c_pair and normalization, as in [LAW-0225](../../LAW-0225/pairs/README.md). For this finite multinomial law, the per-triple matrix is

    I = Σ (∇p)(∇p)ᵀ / p.

The conditional order information is bounded below by floor(M/3) I. The full likelihood with total count adds a Poisson term for λW. Fitting the unknown overall exposure separately removes that term from the conditional shape inference. No equality with the Fisher information of the particular cubic estimator is asserted.

The [code](fisher.py) integrates both affine wings separately. At a point s in the wing of length t, the normalized lower and upper subvolume functions in inward orientation are s²/W and

    [(1−s)²+2k(t−s)²(1−t)²/(1−s−k(t−s)(1−t))]/W.

The latter is the integrated volume of a shorter impulse diamond. The 48- and 96-node Gauss rules with complex-step derivatives agree in Fisher entries to 10⁻¹¹ absolute, and the independent propagator expression for c_pair agrees to 10⁻¹². All twelve nonzero cells have positive minimum eigenvalues numerically, at least .00062919. At α=.5,u=.5, omitting the fork orientations loses all first-order location information by time reversal. Retaining them gives .00450898 per triple in that direction. At u=0 the likelihood is exactly independent of α. The physical restriction u≥0 also makes this a boundary case. No regular two-parameter error law applies there.

## Which part of the quantum phase is predicted?

For a common affine pulse span U, v extent V, and T²=2UV, the supplied annular eikonal phase satisfies

    χ=4GEp log(b/a)=2k (R/T)² (pV) log(b/a).

This uses meter radii a,b, independent of the cubic coefficients named in the reader. The interior order identifies k under the template conditions. It does not give the source edge R or a phase reference pV. Vary E and R² by the same positive factor with the same U and normalized waveform, keeping the diamond inside the source. Its full metric and record law there are unchanged after removing an unobservable axis shift. The predicted phase changes by that factor for fixed meter and fixed radius ratio as long as the paths still meet their aperture conditions. Thus the interior likelihood has zero information about this scale direction. A homogeneous material radius calibrated by a separate flat radar experiment and a measured unwrapped axial carrier phase could replace direct affine input. Both add information. No identification of the gravitational coupling from the order alone is claimed.
