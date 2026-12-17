# LAW-0183 · Central charges and transverse fields

**A mobile signal survives moving the charge into the slab.** The field data in these independent streams remain too noisy to decide between the locked and free-photon interpretations. In a separate pure electric winding ring, increasing the circumference from 4 to 32 leaves a large background dependence at eight times smaller momentum.

## Independent central-source samples

The starting point is [LAW-0182's grounded slab](../../LAW-0182/slab.md). This directory includes the sampler, the Wilson projection with central endpoints, and the jackknife and free checks adapted from that study. In cutoff units T = 12, Wilson m = .1, square mass = .10652. Tangential links on x = 0,W are fixed. Normal links are in axial gauge with the through phase on the last link. Both spinor endpoints are at x = W/2. Left and right line dressings are distinct and have equal ensemble averages by reflection at the center. Fermions are antiperiodic in the temporal direction. The transverse field is the projected gradient sine of the through phase. The connected pseudoscalar at zero spatial momentum sums the spin and spatial squared norm of the central propagator, using γ₅ hermiticity. This omits disconnected contractions.

Two independent starts per geometry use 10,000 warmup sweeps, then 64 fields at spacing 12 each. All listed results use the exact single Wilson determinant by even-odd Schur LU. Each field supplies all channels. Center-projected inverses pass dense, gauge covariance and free antiperiodic Fourier checks. Effective sample sizes from determinant weights are 127.42–127.95 out of 128. No recorded cube defects occurred, but only zero or one accepted global twist per stream including warmup. Topological uncertainty remains open.

The table uses the symmetric triplet energy at t = 2. R divides the rest-subtracted left charged secant √(E(k)²−E(0)²) by the field energy at the same momentum. Entries separated by a slash are axial and diagonal. Numbers in parentheses are nominal jackknife errors in the last digits, deleting blocks of eight fields. [All scores](slab.log) include twice the block length, starts, right dressings, second axial modes, t = 3 and the underlying moments. Nonpositive samples or invalid inverse hyperbolic cosines yield nan.

| W,L | Field | Charged rest, axial, diagonal | R | Charged secant / free photon | Neutral t=2 → 3 |
|---|---|---|---|---|---|
| 2,4 | unresolved / 2.55(102) | .7804, 1.2667, 1.5542 | unresolved / .53(20) | .758 / .762 | 2.014 → 1.749 |
| 2,6 | .973(91) / 1.32(21) | .7775, 1.1004, 1.3113 | .800(74) / .800(130) | .809 / .802 | 2.198 → 1.940 |
| 2,8 | .660(65) / 1.087(169) | .7778, .9983, 1.1578 | .949(93) / .789(117) | .837 / .828 | 2.244 → 2.020 |
| 4,4 | 1.225(144) / unresolved | .7019, 1.2450, 1.5418 | .840(99) / unresolved | .781 / .779 | 1.816 → 1.362 |

At W2 L8 the axial field gives .753 and .560 separately. The locked and free benchmarks .626 and .748 each lie close to a different start. At second axial momentum the pooled field reads 1.797 ± .391 against .997 and 1.317. At W4 L4 the rest estimate drops from .702 to .624 one step later. Free center projection already mixes bands. Neither triplets nor the changing neutral energy certify spectral thresholds.

Central Polyakov work uses ln[⟨Re P(0)P(r)*⟩/⟨Re P⟩²]/12 with star averaging. At L4 increasing W from 2 to 4 raises the diagonal (1,1) value from .00314 ± .00091 to .01035 ± .00195. At W2 L8 axial r = 1,2,3,4 gives .00781(39), .00144(51), .00052(38), .00052(40). Even the larger slab retains grounded plates, so this cannot establish an unscreened force.

## Fixed electric winding at smaller momentum

Use the same pure transverse ring reduction as [LAW-0182](../../LAW-0182/field/README.md), keeping its electric line density F and one spatially compact polarization. The integrated square weight has Fourier ratio exp(−a|n|), a = 8 asinh(.10652/2). Write the trace of the transfer product using integer heights h(j,t), spatially periodic and with h(j,T) = h(j,0) + w. Sum over integer w. Set

```math
e_{jt}=F+h_{jt}-h_{j-1,t},\qquad n_{jt}=h_{j,t+1}-h_{jt},\qquad
S=a\sum_{jt}(|e_{jt}|+|n_{jt}|).
```

This gives the exact ring path weight up to constants. The change in e is the spatial difference of n. Conversely integrate e−F around the first circle and transport by n. Trace closure leaves a single common integer winding, and one global height translation is redundant. This representation avoids flux truncation. The singular integer zero mode is quotiented by ignoring the common origin in all measurements.

For one height the action is the sum of four absolute distances times a. Sort the centers. The conditional distribution has a flat middle, slopes 2a and then 4a outside. Every fourth sweep uses the exact discrete heat bath, the rest reflect about the plateau midpoint with Metropolis correction. Propose ±1 changes of w at the seam. Each start uses 4096 warmup sweeps and 1024 observations spaced eight sweeps apart. Initial heights are zero or independent uniform integers in [−50,50]. The first pass showed [different winding means](initial-scores.log). The [second pass](electric.log) also redraws row offsets every 32 sweeps. With free w, differences of these offsets across temporal bonds are independent conditional on the spatial profiles. Each has mass proportional to exp(−a∑ⱼ|nⱼ+d|) for integer displacement d. Enumerate the middle and sum the two outer geometric tails of ratio exp(−aN). Integrate the draws forward and update w by their sum. The target weight is unchanged. The logged move count covers the local seam proposals only.

For momentum k = 2πj/N use the time autocorrelation C of the electric Fourier mode, normalized by N and averaged over temporal origins. Define an effective E by matching C(t)/C(2t) to cosh[(T/2−t)E]/cosh[(T/2−2t)E]. This is a two-record diagnostic. Report E/k for t = 2 and check t = 8 separately. N = 4,16 use T = 256 and N = 32 uses T = 512. Errors delete blocks of 64 records.

| F | N=4 j=1 | N=16 j=1 | N=32 j=1 | N=32 j=2 | N=32 j=1 t=8 |
|---|---|---|---|---|---|
| 0 | .857(83) | .981(9) | 1.0094(57) | .9859(47) | 1.019(26) |
| 2 | .557(13) | .615(4) | .6055(44) | .6112(24) | .602(13) |
| 5 | .2980(24) | .3091(26) | .3107(32) | .3120(16) | .3056(51) |
| 10 | .14022(83) | .1464(18) | .1493(25) | .1452(13) | .1503(28) |
| 20 | .05424(43) | .0566(12) | .0562(16) | .05635(96) | .0558(17) |

At k = π/16 only 5.6% of the zero-field slope remains at F = 20. The adjacent momentum secant 2(E₂/k₂)−(E₁/k₁) runs approximately .963, .617, .313, .141, .057. The strong suppression persists. Precision is limited. The N=4, F=20 t=2 estimate .05424 exceeds the older transfer value .05197 by over five nominal errors. At t=16 it reads .05335 ± .00291. At N=32, F=20 the two second-momentum starts read .05933 and .05366. Short-window spectral contamination and slow modes can exceed block errors. This is a pure winding sector with fixed total electric flux NF. It cannot measure screening by mobile charges or a real-time front.

## Separate magnetic control

For total magnetic flux F through a periodic L² plane put φ = 2πF/L². The action log(b−cos φ), b = cosh a, has curvature K(φ) = (b cos φ−1)/(b−cos φ)². In a uniform xy background only the xy curl changes its quadratic coefficient. For momentum along x and polarization y the small-k speed squared is K(φ)/K(0). Polarization z or momentum along z gives unity. The lattice transfer energy is 2 asinh[v sin(k/2)]. For L=32 the affected speeds are 1, .99874, .99213, .96897, .88229. At L=16 and F=20 the curvature turns negative. [Hessian checks](magnetic.log) include Wilson and Maxwell comparisons. This is a bare uniform-background expansion. Its total magnetic flux differs from the ring's electric density.

**Emergence.** Duration uses an imposed temporal step and thermal trace. Distance uses an imposed site spacing and plate geometry or ring circumference. Correlators provide relative scales. A fundamental metric remains compatible with each test.

Run `bash replay.sh` with GNU C++17 and parent Python dependencies. The protocols and digests distinguish [initial scope](protocol.md), [electric extension](electric.md) and [winding revision](refresh.md). Five Z3 integer checks cover local algebra in the electric sampler. The full replay regenerates both passes and all slab records in temporary storage. Binary digests depend on compiler, math library and floating-point conventions.
