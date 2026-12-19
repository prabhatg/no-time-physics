# A multi-scale stress test for long-range gravity

[Plan](plan.md) · [Blind data](blind.dat) · [Inference](bound.py) · [Frozen output](bound.log) · [Revealed generator](reveal.py) · [Audit](cross.py) · [Lean](Filter.lean)

## When can an extra scalar replace a tensor?

Work in linear response about 3+1 flat spacetime. Both sources are conserved, the vacuum is Lorentz invariant, couplings are universal and pole residues are nonnegative. Use the standard exchange structures discussed by [Niedermann and Padilla](https://arxiv.org/abs/1706.04778). For $U=T_{ab}T'^{ab}$ and $V=T^a_a T'^b_b$, massless spin two, massive spin two and spin zero contribute respectively $2U-V$, $(3U-V)/2$ and V, after normalization on two nonrelativistic sources. Multiply the static amplitude by the squared spatial momentum x in one common unit. A pole of squared mass b then contributes $f_b(x)=x/(x+b)$. A massless tensor with residue a, positive massive tensor sum Y, and positive scalar sum Z give

$$
G=a+Y+Z,\qquad H=a+3Y/4,\qquad
\mathcal A=2HU+(G-2H)V.
$$

G denotes a force coefficient, not Newton's constant inferred from entropy. H is the normalized response to a traceless probe. At one common momentum, with contacts removed, **every conserved stress measurement has rank at most two** in the three spin contributions. The shift $(a,Y,Z)\mapsto(a+3t,Y-4t,Z+t)$ is invisible within positivity limits. Shear distinguishes a pure scalar from a tensor but cannot solve this three-way decomposition. Even at x=1 and 4 the [two exact rivals](cross.log) agree on both channels with a=0 and a=1/2. At x=1/4 their optical coefficients are 1/3 and 9/17.

## A filter that tightens with additional scales

Allow separate additive polynomial terms in G and H with zero constant through degree two. They represent contact terms after stripping a massless propagator. Given N distinct positive common momenta squared, use

$$
E_N(F)=\sum_i w_i F(x_i),\qquad w_i=\prod_{j\ne i}\frac{x_j}{x_j-x_i}.
$$

These are the Lagrange interpolation weights at zero. Constants pass, and powers of x through N−1 vanish. The useful fact for gravity is that **every positive exchange pole retains positive sign**, despite the alternating weights. One elimination at p sends $F(x)$ to $[pF(x)-xF(p)]/(p-x)$. Substitution gives $f_b(p) f_b(x)$. Iterate on the remaining nodes to get $E_N(f_b)=\prod_i f_b(x_i)$. The elimination and the weights agree by interpolation, since each elimination reduces polynomial degree and preserves the constant. [Filter.lean](Filter.lean) proves the elimination identity for arbitrary distinct positive node lists, linearity, positivity for finite lists of poles, contact cancellation for the quadratic case and enclosure arithmetic. [Rational checks](cross.log) compare both forms. Spectral integrals require integrability and the same subtractions.

For N at least three the contact terms disappear. Thus $4E_N(H)-3E_N(G)=a-3E_N(Z)$ while $E_N(H)=a+3E_N(Y)/4$. With absolute error ε in each measured value, put $D=\epsilon\sum|w_i|$. Then

$$
\boxed{4E_N(H)-3E_N(G)-7D\le a\le E_N(H)+D.}
$$

In noiseless data the interval nests because each new factor is in [0,1]. A massless scalar leaves a permanent lower slack. No unknown mass gap or pole-count limit is used to form the interval. A common calibration matters. Relative errors from clock, baseline or source renormalization must first be bounded on that same scale. At doubling steps in inverse x the weight norm is $\prod_{j=1}^{N-1}(2^j+1)/(2^j-1)$ by expansion of the weights, checked exactly for the tested sizes. This product stays finite because the log increments are summable. It does not eliminate the cost of reaching long wavelengths.

## A challenge with hidden coefficients

The mathematical reviewer proposed the recurrence and chose the hidden model. The analyst knew the generation class and lower bound on the generating a, but did not use that information in the interval. The [data and inference commit](https://github.com/prabhatg/no-time-physics/commit/7b61e291835bd58c632284317ad5d590086c5025) precedes the [reveal](https://github.com/prabhatg/no-time-physics/commit/8b53209f27775b479a9f8a24f7e12faf8fa0a76a). These are synthetic exact fractions with a worst-case error allowance, not noisy observations.

|N|Lower at ε=10⁻⁵|Upper|Width|
|---:|---:|---:|---:|
|3|.121925|.971279|.849353|
|4|.540417|.869476|.329059|
|5|.726401|.812574|.086173|
|6|.776843|.791082|.014239|

The hidden value 11/14 lies inside. At ε=.001 the six-point width grows to .07566. Both six-point tests exclude zero within this family. This is one validation of a conditional inference method, not an experimental discovery of a graviton. The exact adversary $a[1-\prod_i(1-x/x_i)]$ replaces the massless response while matching every sample and vanishing at zero. It pays for a sixth-order contact and violates the assumed degree ceiling. Ghosts, nonlinear screening, nonuniversal sources and arbitrary form factors also evade the inference. An additional longer-wavelength measurement or a physical contact bound is essential.

## How to match a light ray to a force reading

For a point source with a Yukawa potential the radial force weight is $F(u)=(1+u)e^{-u}$, u=mr. A straight ray of impact b with endpoints at infinity instead uses
$$
\int_0^1 F(mb/\sqrt{1-w^2})\,dw=mb K_1(mb).
$$
This follows by differentiating the line integral of the potential with respect to impact, or using $w=z/\sqrt{z^2+b^2}$. Weight the radial force measurements by the same positive kernel **before** applying the spin inequality. The [quadrature](optics.py) verifies nine cases. With no massless tensor, a single positive massive tensor and b/r₀=.01, choosing mr₀=.961775 gives an apparent optical-to-force ratio 1 if force is measured just at r₀. Moving the force measurement to 2r₀ gives 1.756. Matching the filters yields .75 exactly. This is a counterexample to a normalization shortcut, not a fit to the solar system.

Only in an unscreened effectively range-independent comparison can one use $H/G=(1+\gamma)/2$ directly. The [Cassini measurement](https://doi.org/10.1038/nature01997) then gives a nominal 1.96-error lower massless fraction .99995184 in the positive universal family without contacts. This estimate assumes the point-mass normalization and the common long-range regime. It does not convert the six synthetic momenta to six spacecraft readings.

## A physical shear source and its null

Take $E_y=2\cos x\cos t$ and $B_z=2\sin x\sin t$ in rationalized units. Rotate polarization by 90 degrees. Energy, x flux, normal load and electromagnetic scalar invariants stay the same. Half of the rotated minus original transverse pressure has $T_{yy}=-T_{zz}=\cos 2x+\cos 2t$. In units $16\pi G_N=1$ a trace-free wave-equation solution is $h_{yy}=-h_{zz}=(\cos 2x-\cos 2t)/4$. The differential spatial curvature $R_{xyxy}-R_{xzxz}=\cos 2x$ survives time averaging. A pure trace source gives zero. The [checks](optics.log) include conservation, both polarizations' pressure relation and a support that cancels the difference.

Boundary data matter. This calculation uses periodic waves with no additional free perturbation. The static pure-shear difference of a compact conserved source has no exterior curvature at linear order with decaying boundary data. The time components vanish, and spatial Ricci flatness in three dimensions then forces full spatial flatness. The static signal requires source overlap. An exterior test needs radiation or another component. Mirror stresses, preparation, timing, material response and direct optical effects remain costs. A clock phase over paths held at equal proper lengths can cancel a coordinate delay. No unmeasured apparatus or optical force is counted as gravity.
