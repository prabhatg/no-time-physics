# Which charged matter could serve both roles?

**A quark doublet is necessary in the tested high-scale class.** Neither a lone doublet dark relic nor completing a single 5 repairs the running. A conditional split example works only after adding a heavy mass and further assumptions. The strongest exclusion uses no scan over the continuous thresholds.

[Design](plan.md) · [Multiplet calculation](gauge.py) · [Outputs](gauge.log) · [All spectra](spectra.tsv) · [Z3](constraints.py) · [Filters](allow.tsv) · [Proofs](Projection.lean) · [Continuous bounds](interval.py) · [Enclosures](interval.log) · [Independent anomaly challenge](rival/README.md)

## Definitions and limits

Use the [B #560](https://github.com/prabhatg/no-time-physics/pull/560) effective boundary at 91.19 GeV, x=α⁻¹=(59,29.57,8.47) in SU(5) normalization and z=1/y_top²=1. Run the full SM from there. The top and electroweak matching corrections are folded into these assumed inputs. For each active Dirac field use indices T_i including all multiplicities, Casimirs C_i, C₁=3Y²/5. Compare [two-loop formulae](https://arxiv.org/pdf/1910.00847), [Unificaxion](https://arxiv.org/abs/1204.5465) and the [anomaly analysis](https://arxiv.org/abs/2206.07053). With t=ln(μ/M_Z), a_i=1/x_i, c=(17/10,3/2,2), d=(17/20,9/4,8), v=y_N²,

    Δb_i=4 T_i/3,     ΔB_ij=T_i[4 C_j + δij (20/3) C_adj,i].
    x′ = −b/(2π) − B a/(8π²) + [c/z + (.3,.5,0)v]/(32π³)
    z′ = z d·a/(2π) − (9+2vz)/(16π²)
    v′ = v[(5v+6/z)/(16π²) − (.45a₁+2.25a₂)/(2π)].

Use v=0 except above the singlet threshold in the final joint trials. Yukawas feed the gauge equations at two loops and run at one loop. The singlet uses the one-generation neutrino Yukawa equation for the same active gauge representations. Continuous step matching at each mass, no finite jumps. Degenerate electroweak components above breaking, small splitting relevant at recoil only. The phase, radial mode, metric and neutral singlet carry no gauge indices. Their direct one-loop gauge contribution vanishes. Drop bottom, lighter SM Yukawas, κ≈10⁻⁸ mixings and small carrier couplings of nominal size m/f. Higher-dimensional operators generating the cubic mass, their possible UV states, gravitational corrections and unknown GUT matching are **outside** the certificate. The flow through f assumes a continuation with these same charged states. No mirror contribution. This tests specified effective thresholds and cannot supply a precision UV match from an incomplete action.

D,U,Q,L,E are (3,1,−1/3), (3,1,2/3), (3,2,1/6), (1,2,−1/2), (1,1,−1) plus conjugates. Use the first x₁=x₂ crossing in the numerical scan, x_i>5, up to reduced Planck M. Require μ≥10^15.5 GeV and |x₃−x₁|<.25 as design thresholds. The crossing alone cannot test proton decay, group breaking, charge quantization or family structure. A zero scale with gap 999 denotes no accepted crossing.

| Extra spectrum | One-loop gap | Two-loop gap | μ₁₂ GeV at two loops |
|---|---:|---:|---:|
| SM |−5.575|−4.895|1.085×10¹³|
| D at 60 TeV |−7.925|−7.376|5.488×10¹²|
| D,L both 60 |−5.575|−4.931|1.123×10¹³|
| L at 60 |−3.046|−2.257|2.346×10¹³|
| L at 1.1 |−2.513|−1.698|2.764×10¹³|
| D at 60, L at 1.1 |−5.061|−4.395|1.315×10¹³|

The last two compare [B #562](https://github.com/prabhatg/no-time-physics/pull/562) before singlet feedback. The lone L cannot generate the required QCD anomaly.

## Analytic separation

Let P(x)=x₁−.6x₂−.4x₃. If all pair gaps are ≤h then |P|≤h. P(b)=8.8−1.6 n_Q+.8(n_U+n_E) and P annihilates both Yukawa terms. The SM projected two-loop row is (3,−2.6,12). Per active D,U,L,E the sum of negative entries is ≥−4. For n_Q=0 and ≤6 new fields at arbitrary masses, P′≤−8.8/(2π)+26.6/(40π²)<−1.33318. Vary the boundary x by ±(.05,.05,.10). Then P₀≤37.99 implies P≤−3.57487 by the target scale. Even a net **+3** projected matching shift cannot close the gap while those assumptions hold. Lean checks projection and the last inequality with slack. Arb checks rational matrices and constants. Z3 allows +3.6 for the relaxed scalar inequality only. This obstruction concerns a bounded family of representations and perturbative trajectories.

Selected gaps use 144-bit Arb Taylor flow. On each log step ≤.25 check strict inclusion X₀+[0,h]F(B) inside B, away from singularities. The image then contains the solution tube by continuation. Recursively form coefficients via (i+1)Xᵢ₊₁=F(X)ᵢ. Evaluate degree d−1 at the initial box and enclose the dth remainder using that tube. Check endpoint signs and crossing derivative on each final bracket. Selected d=6 and 8 results agree. The certificate isolates a crossing locally. It does not validate every floating scan row or unknown input errors.

## What Z3 keeps

Use signed net mass-phase windings d,u,q,l,e in {−1,0,1} per copy, with the first D fixed positive. Require C=d+u+2q=1 (unit domain wall for the primitive phase). A common anomaly in the level-one test further requires W=3q+l=1 and Y=2d+8u+q+3l+6e=5. Then E/N=(3W+Y)/(3C)=8/3. The anomaly condition is extra physics. Gauge running is blind to signed windings at fixed thresholds. If every colored field winds positively, Q violates C=1. Zero or opposite windings change the conclusion. For D alone E/N=2/3. A neutral L can preserve this value at identical gauge thresholds. Opposite L gives −4/3. See [other solutions](rival/README.md).

Z3 enumerates 252 multisets with D present and ≤6 fields, then all net assignments per spectrum, checked against Cartesian enumeration. Permit ≤3 copies per colored representation with independent full-rank mixings to ordinary families through the phase-neutral chirality. These are sufficient assumed decay operators. For κ=10⁻⁸ and open channels, 32πℏ/(κ²m)≤2.21×10⁻¹¹ s at m≥30 TeV. No exact colored parity, aligned degeneracy or absent mixing is allowed in that screen. Neutral spectators may decay, with parity reserved for the odd sector. Of 219 rank-eligible spectra with C=1, 43 do no worse than SM numerically at 60 TeV, 31 also allow universal anomalies and seven cross high enough. Zero pass the gap. The numerical one-loop hits DUQQ, DDQQE and DDUQQL become gaps above 1.22 (Arb). Only the last admits common anomalies. There are 35 missing two-loop crossings in the full scan. Z3 verifies discrete membership given the numerical tables, never the ODE by itself.

## Split masses and a joint example

[Split design](follow.md) · [Fits](split.log) · [Threshold changes](sensitivity.log) · [Odd extension](dark.md) · [Joint design](jointscan.md) · [Enclosures](jointscan.log) · [Boundary failures](stress.log) · [Joined gates](constraints.log)

At 60 TeV except one mass, DDQL with bare D₂=f yields −.04008 at 5.81×10¹⁵ GeV. DDUQQL with Q₂=G yields +.01693 at 1.019×10¹⁷. Both are post-selection. Boundary variations can break both. Making L a 1.1 TeV relic destroys these matches. For DDQL, G and f now give −.458 and +.532. Solving instead for D₂ gives 37.123 PeV, with gap tolerance spanning roughly 6.56–212 PeV before singlet feedback. For DDUQQL the fitted Q₂ is 8.357 PeV. These thresholds have no derived relation to G.

Keep D₂=37.123 PeV, L=1100 GeV, N=G rounded to 1555850 GeV. D₁ and L wind positively. Q and D₂ have bare masses. The [odd singlet](dark/README.md) splits the neutral states. In the [joint test](jointscan.py), tie Q to D₁ and vary both. Of 30,45,60,90,120 TeV with y_N=.16 or .32, all ten pass central running. Only 30 and 45 survive the [nominal heat test](heat/README.md). At 45 and .32 the meeting is within .005% of 6.54646×10¹⁵ GeV with x≈33.59 and gap in [.05007754,.05022823]. At the corner (59.05,29.52,8.57,.96) the gap exceeds .268, certified outside. Two of sixteen corners fail for 45, four for 30. These are stresses, without probability weights. Both surviving masses imply E/N=8/3 and |g_aγ|≈5.74×10⁻¹³ GeV⁻¹ under common anomalies. No uniqueness over continuous thresholds follows.

**Cost to the action.** A portal through N and the linear L coupling permits a radial mass contribution of dimensional scale [m_L y_N G/(16π² f)]². For .32 that is ≈1.60×10⁷ H_inf². This is a power-counting warning, with no computed finite coefficient or sign. A cubic profile reduces the linear coupling at the origin at tree level but allows radiative mixing. Both need a symmetry or explicit matching. Changing the colored thresholds also changes dimensional transmutation. The inflation calibration keeps the condensate fixed. No protected theory spans this trajectory.
