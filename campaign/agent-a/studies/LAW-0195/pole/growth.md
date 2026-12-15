# From 16 to 512 sites per side

**Certified interval comparisons under the [same Maxwell assumptions](README.md).** Keep W=8, e²=1/8, uniform charge compensation and the matched curl. All nonzero photon modes are included at each size, with no occupation cap. Energies below omit the constant per pair. Gaps and force differences are unchanged by it.

| L | P | Cluster interval | Neutral bottom interval | κℓ from rest | Kinematic ratio |
|---:|---:|---|---|---:|---:|
|384|0|1.99643399–1.99644401|1.99439799–1.99446001|13.396–13.639| |
|384|2|2.82205399–2.82217001|2.81499999–2.82055001| |1.03982–5.13809|
|512|0|1.99643399–1.99644401|1.99437499–1.99446001|17.861–18.287| |
|512|2|2.82203999–2.82217001|2.81499999–2.82053001| |1.03236–5.13809|

Only the lower ratio bound is discriminating. The 1% test fails at both volumes while the largest speed spread is below .413%. Here κℓ is a mass-deficit proxy for localization. No exponential image bound is assumed for a massless field. The discrepancy may still depend on the finite-size prescription, the wire or the missing nonlinear current. No large-volume extrapolation is made.

[Growth design](large.md) · [Momentum refinement](momentum.md) · [Interval kernel](large.cpp) · [Rest comparison](large.inc) · [Moving comparison](moving.inc) · [Trial amplitudes](trial.txt) · [Margins](big.log) · [Directed endpoints](big.txt)

## 1. Charge reference

Let d(i)=min(|i| modulo the zone as a circular distance, L/4) in mesh steps. It is subadditive. In motion use v=.706, c(i)=v d(i)h, b=.27h, h=8/L. At rest v=0 and b=.60h. Repeat the [high-sector completion](README.md) for an isolated charge. At all i prove a lower energy xᵢ=lb+vh[d(i)−d(P/2)]. For all i, wᵢ−Mᵢ+b>xᵢ. Thus at least one photon paying c+b always suffices by subadditivity. If even wᵢ−Mᵢ>xᵢ use completion from zero photons on. Otherwise keep the first transition and test the one-photon scalar Schur condition with the one-photon M subtraction. For n≥2 the previous inequality suffices. Free escaping photons also cost at least c. Thus the sum for any partition is ≥2lb. At equal partition a one-photon trial gives the upper endpoint, including for the projected calibration.

## 2. Rest lower comparison

For n≥1 the signed Gram penalty is at most 2(Mᵢ+Mⱼ) on the two charges by the two-term square bound. At test energy x let tᵢ=2wᵢ−4Mᵢ−x. At matter momentum R and retained photon energy y the diagonal is Dᵢ=y+(tᵢ+t_{R−i})/2. At n≥2 take y=2b, and at n=1 take y=Ω. The Coulomb matrix Uᵢₗ=A_{i−l} is entrywise positive. Bound the spectral radius of U D⁻¹ by its largest row sum. Convexity of reciprocation and rearrangement yield

    ρ(y) = Σ A↓ᵢ /(y+t↑ᵢ) ≥ max_i Σ_l Uᵢₗ /Dₗ .

Each half uses an independent permutation. The verifier sorts upper A and lower t, checks every denominator and ρ<1. Consequently D−U ≥ (1−ρ)D as forms by similarity to the symmetric normalized matrix. This proves high-sector positivity and bounds the one-photon inverse.

At total momentum zero the two velocities have opposite signs and so do the charges. Each emission row is proportional to the sum of the two corresponding vacuum amplitudes. For j and incoming i the eliminated quadratic term is bounded above by

    Jⱼ(i)² Σ_{q₁=j} g²/[(1−ρ(Ω))D_{i−j}] · |vᵢ+v_{i−j}|² .

This includes the coincident column case. The resulting lower Schur comparison is symmetric with nonpositive off-diagonal entries. Floating Cholesky proposes a positive multiplier z. Interval verification of all rows S z>0 proves positivity by diagonal dominance after congruence with diag(z).

## 3. Moving lower comparison

A preliminary all-sector triangle estimate only gave 2.7622, too loose to score speed. Complete squares from zero photons with c as above but b=0. Keep the **full signed current Gram** M_R. At every residual charge momentum R test H_R−M_R+c(P−R)−x>0. A diagonal estimate using the Coulomb row sum and twice each emitter cost suffices far from the minimum. In 34 and 46 remaining blocks respectively reconstruct the full matrices. The off-diagonal overlap of emitters entering with opposite signs partially cancels the Coulomb entry. Bound the absolute value of each combined entry outward, including the j=0 cross term. A floating iteration proposes a positive multiplier. The actual decision checks every row of absolute dominance by interval arithmetic. This gives the improved floor 2.815 before outward rounding.

## 4. Trial, overlap and one readout

The vacuum trial is real and even in relative momentum, supported within 128 steps of equal partition. Coefficients in [trial.txt](trial.txt) are in 10⁻⁷ units and ordered by L then momentum. Use the lower bound Umin on the minimum real-space eigenvalue of U obtained from all L Fourier sums. Thus −U≤−Umin I. In each recoil row with total matter momentum R, take amplitude −g(Bⱼu)ᵢ/[wᵢ+w_{R−i}+Ω−top−Umin]. The verified upper quadratic form at top is negative, so the normalized dressed trial has energy below top. The relative squared norms of its added cloud are bounded by .001 at rest and .005 in motion. No assumption on higher occupations is needed for a trial with zero components there.

Use the moving dressed trial as the readout in each box. At rest translate the two charge indices back by P/2, leaving the photon modes unchanged. This is the **same** relative and photon source, prepared with the same relative weights at the two momenta. It is spatially extended and chosen after exploration. The auxiliary rest trial above is used only to prove overlap. The normalized vacuum overlap exceeds .976. Allowing the two photon components their worst phase still gives full overlap >.97, hence state distance <.25.

At spectral floor B with trial energy ≤Y, the projection below a cut D>Y weighs at least (D−Y)/(D−B). With the lower cluster endpoint minus .00180 at rest and .00149 in motion these fractions exceed .6 and .0002. The rest projection on the translated common source is therefore at least (√.6−.25)²>.25. The moving cut guarantees a deficit exceeding 1.01 times the largest localized kinematic prediction allowed by **any** subthreshold rest energy in the interval. [Scoring](score.py) checks these inequalities directly. These are inclusive weights, not a resolved pole identification. The sharper simple-pole result is limited to L≤64.

## 5. Error control and a background rival

**Certified intervals.** [Arb inputs](large.py) enclose all trigonometric and energy data to one tick at 10⁻¹⁴. Nonnegative modes with fixed axial index are binned in frequency by a binary lower endpoint and the largest enclosed upper endpoint. Multiplicities account for transverse permutations and signs. Positive spectral sums monotone in Ω are evaluated at the bounding endpoints. The kernel uses IEEE binary64 round-to-nearest, no contraction or fast math, outward adjacent values at arithmetic operations. Exceptions are positive sums of fewer than 8192 terms in the resolvent loops. Each term has at most three additional operations on normal values. For these, the accumulated relative error is below 8200·2⁻⁵³/(1−8200·2⁻⁵³), covered by a 10⁻¹¹ allowance. The amplitude weights, denominators and finite grid stay far above underflow. [Z3](guard.py) verifies scalar inequalities. Endpoints are widened by one tick at 10⁻⁸. The [search](search/) files are exploratory only. Replay consumes the retained trial, never its optimizer's eigenvalues.

**Certified sensitivity.** Adding a nonnegative zero-mode capacitance δQ²/2 in units of the elementary charge and readjusting the per-charge mass by −δ/2 preserves the one-charge line, the transverse vacuum and the two work differences. The neutral pair moves down by δ. Both gaps increase by δ. For positive rest energies ≤2 the kinematic target rises at rate at most 1/√2 under this change. This family cannot repair an excess over 1.01 times target. This statement covers the two-particle sectors and positive shifted rest energies only. It leaves more general compensation, transverse vertex and finite-volume effects open. Absolute pair insertion work could distinguish the rival.
