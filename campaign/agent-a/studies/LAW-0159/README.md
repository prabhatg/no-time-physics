# LAW-0159 · Can worldsheet instantons select both particle-physics conditions?

**VERIFIED within the holomorphic model.** There is a bundle deformation that changes both the light-Higgs condition and proton protection while leaving **every individual pure-degree visible instanton determinant unchanged**. The first mixed degree detects it. Four explicit hidden SU(2) examples close the ordinary second-Chern-class gap and are stable at the visible polarization.

**REFUTED for the stated pure-degree mechanism.** With coefficients independent of this deformation, no choice of weights on these determinants alone can select either locus near our witness. This holds even if cancellation fails.

**CONDITIONAL mixed result.** A meromorphic residue prescription with the new hidden determinants gives a nonzero first derivative at all four benchmarks. Taken literally it pushes the system away from stationarity at the desired point. A competing worldsheet charge argument predicts zero under additional assumptions. **UNRESOLVED** Which prescription is physical, and whether the full theory dynamically selects a viable vacuum. No new observation of nature is claimed. Unification is primary. The manuscript remains on hold.

**VERIFIED symmetry screen.** No additional free or geometric R action survives the specified bicubic scan. A nonfree exchange forces Δ=0 in an even subfamily but fails the universal anomaly test for the target spectrum. Eleven abstract charge assignments pass the limited R screen. All permit a linear Δ term. [Results and a four-field alternative](gate-results.md).

**REFUTED diagonal route.** The proposed points are outside X. The nonzero visible factor requires the untwisted restriction to be trivial, or equivalently the spin-twisted bundle to be O(−1)⁴.

## The test that changes the conclusion

**VERIFIED setup.** Use the [LAW-0158 checkpoint](https://github.com/prabhatg/no-time-physics/tree/6020e5c4a122720a799f16750d3e3af18dc14afc/campaign/agent-a/studies/LAW-0158). On the smooth bicubic X with free Γ = ℤ₃² action the visible stable bundle V is the kernel of
$$
O(1,0)^3\oplus O(0,1)^3\longrightarrow O(1,1)\oplus O(2,2).
$$
The first row is made of coordinate forms, with coefficients a=b=1. All input polynomials are in [bench.py](bench.py), [geometry.py](geometry.py) and [screen.py](screen.py). The first shape w and map v are unchanged. Use the Wilson choice with color 10 and weak 01. The two local targets are h=0 for the weak Higgs pair and Δ=b c₁−a d₁=0 for the two right-handed proton operator zeros. The left-handed QQQL operator already survives. The inherited model has three generations, full Dirac ranks, no light Higgs triplets and unbroken gauged B−L.

**VERIFIED deformation.** Add s times the invariant bilinear ∑xᵢyᵢ times the first row to the second row **only in the first three columns**. This sends (c₁,c₂,c₃) to (c₁+s,c₂+s,c₃+s). A common change to all six columns would just be a basis change. Here the [exact differential](mathreview.log) gives
$$
\Delta(s)=s,\qquad h(s)=-200263524620\,s+O(s^2).
$$
The large coefficient is in the inherited polynomial normalization. It is not a physical mass. At fixed P both targets fail for sufficiently small nonzero s.

**VERIFIED all pure degrees.** On a sphere of degree (k,0), k>0, twist by the spin line O(−1). Only the first source block has sections. The target section spaces have dimensions k and 2k, matching the 3k source sections. The change above acts on these targets by a triangular transformation of determinant one. In degree (0,k) the shifted source block is acyclic. This includes multiple covers by smooth spheres, irrespective of whether a particular curve actually contributes. For a nodal extension see [the physical audit](physics/review.md).

**CONDITIONAL inference.** In a local presentation slice set a=b=1, fix the common shear using d₁ and the remaining scale using c₄. These choices commute locally with the tested shift. For a rigid holomorphic superpotential
$$
W=\sum_\beta e^{-T_\beta}\sum_{C\in\beta} w_C\,D_C(V)
$$
take the complexified areas T, the other determinants, phases and any other coefficients in w to be independent of s in this frame. If only pure classes contribute, W is independent of s as a function of **all** the other coordinates. Thus every solution of ∂W=0 lies on a flat family if it lies in this patch. A null direction of one matrix at one point would not by itself give this conclusion. Supergravity, s-dependent weights and extra interactions can evade the hypotheses.

## Results by class

| Calculation | Result | Status |
|---|---|---|
| Lines of types (1,0) and (0,1) | 189 simple lines each upstairs, 21 orbits each, no visible determinant zeros | **VERIFIED** |
| Visible polynomial spans | Rank 7 at fixed shape, 21 with first shape variations in the reference frame | **VERIFIED** |
| Axis sums with global complementary sections | All cancel, including the new hidden line factors | **VERIFIED** algebraic residues |
| First mixed graph | Modulo 7 its Jacobian is 4 and its determinant is 5+3s+4s² | **VERIFIED** nonzero coefficients lift |
| Mixed virtual count | 8,262 upstairs, no reducible solution at the witness | **VERIFIED** intersection number |
| Mixed boundary calculation | 1,701 simple auxiliary points in either orientation. The linear and quadratic functionals are independent. | **VERIFIED** boundary algebra |
| Candidate class sum | Nonzero linear and quadratic response for each of four hidden choices | **CONDITIONAL** on the measure and trace interpretation |
| Two-field Minkowski test | All four require the entire constant polynomial to vanish | **CONDITIONAL** on the isolated mixed prescription |
| Joint vacuum | Neither stationarity of all fields nor two stabilized normal directions established | **UNRESOLVED** |

**VERIFIED reading guide.** [Cancellation gate, orbit labels and symmetries](gate-results.md) · [Axis proof](lines.md) · [Mixed calculation and hidden bundle](mixed.md) · [Independent pole audit](trace-review.md) · [Physical weights](physics/review.md) · [Hidden-sector audit](physics/hidden-review.md) · [Replay and Agent B handoff](review.md).

**UNRESOLVED physical priority.** Even if the mixed coupling is real, selecting the two targets requires the complete potential. The next discriminating calculation is a worldsheet derivation of the measure and its reducible-curve boundary terms for this explicit completion. Pole data and a cancellation argument give opposing predictions for the same shear response.
