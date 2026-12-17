# The missing vacuum transitions reverse the sign

**Exploratory after the positive-band test.** [Protocol](crossed.md) · [Finite calculation](sea.py) · [Data](sea.log) · [Radial integrator](radial.py) · [Intervals](radial.log) · [Algebra](checks.log)

Work strictly to order q=e² with the same photon, free spinors and [notation](README.md). Fill the negative-energy band and subtract its vacuum energy. The added positive state can emit into a positive state. It also blocks vacuum transitions from occupied negative states into that added state. Blocking removes a negative second-order energy and supplies the opposite sign. Completeness replaces S by 2−S. Use k↔−k symmetry to give both terms the same r=p−k. Similarly the instantaneous constraint contributes qρ(k)†ρ(k)/(2K²) with the box normalization. The direct zero transfer is absent. Summing the allowed density transition and subtracting the blocked one projects Π_r−(1−Π_r) on the external spinor, giving (1+p·r)/(ε_p ε_r). Thus the one-line shift before rest matching is

    D(p) = q/2 (h/2π)³ Σ {
        Z [(u_p+u_r)/2]² /Ω × [−S/(ω_r+Ω−ω_p)+(2−S)/(ω_r+Ω+ω_p)]
        + (1+p·r)/(K² ε_p ε_r) }.

The shift after rest matching is D(p)−D(0)/ε_p in unit-mass conventions. We assume a filled free sea with all required intermediate momenta available. Unlinked vacuum contributions subtract. Only the specified Coulomb-gauge pole action is used. At zero mass and zero external momentum take the rest spinor as a positive β eigenvector. S=1 and the density difference vanishes, so the two transverse terms cancel. This checks an additive mass control in the reduced action.

**Certified coefficients.** At the main setting the two-line P=2 shift splits into −.003132795 (positive), +.000262522 (blocked) and +.003360757 (constraint), approximately +.00049048 total. The normalized shallow edge changes are +1.826%, +6.945%, +14.268% at P=1,2,3. Changing h to 1/8 gives +6.187% at P=2. Matching a second, kinetic coefficient z p²/ε at P=2 [leaves](fit.log) +.091% at P=1 and −1.366% at P=3. Sea logs use lower 10⁻⁹ ticks. Config gives 1/h, cutoff R, inverse pitch, three rest terms and their sum. Each sea row gives P, three rest-subtracted edge terms, sum, normalized changes and pass flags. The comparison concerns symmetric splits at order q. Higher orders and readjustment of binding are open.

## Continuum-pitch, infinite-volume lab cutoff

**Analytical reduction with certified algebra.** Restore mass m>0 and replace the box sum by the spatial integral over |k|≤R. Use e=√(m²+p²), x=p cosθ, y=k−x, u²=e²−x², L=√(y²+u²). Here k,p are magnitudes and u denotes a transverse mass. With angle average over cosθ, the factor outside the radial integral for eD is q/(4π²). The numerator 1 in the density and spin products becomes m². Since (L+k)²−e²=2k(L+y), the radial integrand is

    I = (m²−xy)(L+k)/[L(L+y)] − e²/(L+y) + (u²−xy)/L.

Set t=(L+y)/u. A primitive is

    C log t − 2xL − xm²/(ut) + u²/(4t²),    C=m²+u²/2−x².

Indeed dy=L dt/t. [Z3 and exact polynomials](checks.py) check this rational derivative and the following endpoint and angular identities. At k=0 the even part of the primitive is −x²m²/u²+(e²+x²)/4. The log is odd there. At k=R the primitive is C log(2R/u)−2xR+2x²+O(1/R), uniformly for fixed m,p since u≥m and R−x≥R−p. The odd term averages to zero. The mean of C is 3m²/2. This produces the perturbative logarithmic mass shift 3qm log(2R/m)/(8π²) at rest.

Subtract mD(0) from eD(p). Inside the mean the finite part is

    −C log(u/m) + 2x² + x²m²/u² − (p²+x²)/4.

An antiderivative of C in x is x(m²+u²/2). At x=±p, u=m. Integration by parts therefore replaces the first term in the average by −x²(m²+u²/2)/u². The remainder (5x²−p²)/4 averages to p²/6. Consequently

    lim [D(p)−mD(0)/e] = q p²/(24π² e).

This is the cutoff limit of the **order-q coefficient**. The spherical cutoff is on lab photon momentum and breaks boosts. The finite defect has the form of a spatial kinetic counterterm. Fitting that one coefficient at any nonzero momentum cancels the defect at all momenta in this limit. No claim of physical Lorentz violation follows.

[Arb complex-ball quadrature](radial.py) evaluates the exact primitive before taking R large and encloses the angular integral. Rows give R, P and lower 10⁻¹⁰ ticks for the symmetric edge change, normalized shallow change, then the change with z fixed at P=2. At P=2 the raw normalized shift grows from .05372 at R=2 to .10568 at R=65,536. All three final edge shifts agree with the limiting formula within 10⁻¹⁰. [Checks](checks.log) give the limiting edge change, shallow fraction, soft exponent and cloud probability in the same ticks. An initial symbolic endpoint test left a free e² in place of its defining value. The corrected equality uses e² on both sides. Lean proves cleared finite implications, including the common speed correction. The sea reduction, integral interpretation and limiting argument are analytical.
