# What winds in the complex-field test?

[Plan](plan.md) · [Refinement after failure](extension.md) · [Data](data.log) · [Full samples](path.log) · [Lean](Angle.lean)

The [two Cartesian components](run.py) obey the late radial potential G⁴(1−r⁴)² in units v for each field. The angular degeneracy is exact in this reduction. The tiny explicit term in the full action has been dropped here. For each component u in (X,Y),

    u″=Δu+r²(1−r⁴)u/4−(3H/mI+γr⁶)u′,    r²=X²+Y²,
    γ=mI²/(64πv²),  H=G²/(√3 M),   z=mI t.

X starts near .1 on the first outward motion with the [parent pulse](../../LAW-0257/phase/README.md), Y at zero mean. The two independent Gaussian streams use the same mode normalization but the growing inverse-square potentials 6/z² and 2/z² give different mode functions. This is a planar proxy, not a continuation of every primordial mode. The clock, Euclidean periodic box, vacuum normalization and truncation are inputs. [Early](early.cpp) uses DOP853 coefficients on 48². At z=200 Fourier interpolate both coordinates and velocities. [Late](late.cpp) uses nearest neighbors and fourth-order composition, step .5/sub, sampling every five. No randomization at interpolation. The stencil changes. Drift uses the first fine energy.

At a site angular kinetic energy is 16(XY′−YX′)²/r², zero assigned at r=0. A bond contributes 32(ru rv−u·v)/dx² to the angular part and 16(ru−rv)²/dx² to the radial part. The split is positive and additive by [Lean algebra](Angle.log). The near-well diagnostic counts kinetic terms above radius .8 and bonds with both endpoints above .8. The winding count uses oriented ray crossings around each plaquette. Collinear antipodal ties are flagged and omitted. A nonzero count requires winding on the interpolated loop, without resolving the core. Net winding vanishes on these periodic samples.

| Seed | Mesh | Angular kinetic | Angular with bonds | Near-well part | Mean unsigned winding | Final UV velocity power |
|---|---:|---:|---:|---:|---:|---:|
|274|96²|.1852|.4041|.2528|59.33|.766|
|275|96²|.1783|.3944|.2420|99.52|.783|
|274|144²|.2331|.4857|.3616|16.19|.742|
|275|144²|.2341|.4845|.3537|18.76|.736|
|274|216²|.2467|.5066|.4169|13.90|.667|
|275|216²|.2482|.5100|.4168|14.57|.672|

Averages from 1000 to 1100. UV means at least one Fourier component at or above half Nyquist. First winding at 795 and 740. Energy drift <3.5×10⁻⁵. Angular kinetic clears .04. The initial .05 mesh-change gate **fails** on both seeds. Further refinement moves the fractions by .021 and .026. Halving the coarse step moves .4041 to .3996. Amplifying transverse seeds by 1000 gives .4603. With zero transverse seed angular kinetic vanishes but the chord assignment still counts .0638 from reversals. No inference of a precise free radiation fraction or cosmic string abundance is justified. High-frequency power, topology and late transport remain unresolved. The [radiation calculation](../radiation.md) tests additional assumptions.

Reproduce with bash replay.sh or add --skip-lean. No empirical likelihood. Duration and length need separate metric inputs. A fundamental metric reproducing the same records remains possible.
