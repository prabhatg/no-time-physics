|Sector|Movement and falsifiable test|Duration source|Distance source|
|---|---|---|---|
|Gravity|Control. A rescaling of all profile lengths and widths cancels. No induced G or new static force.|External clock|No radius in metres|
|Vacuum and cosmology|Moved. Matching the top alone would put an active partner above 10 keV at tree level. Standard light-neutrino treatment fails.|Expansion history|BAO calibration external|
|Dark matter|Control. The heavy-light candidate couples actively. No cold sterile population or stabilization predicted.|Thermal history supplied|Free streaming needs cosmology|
|Clocks|Control. The appearance null survives arbitrary phases and time ordering. No rate follows from the ruler.|External phase standard|Beam baseline supplied|
|Distance|Deep. All 64 reductions recover two distances. The common triangle fails even with movable vertices under single Gaussian overlaps.|No time in estimator|Internal CMI from triples|
|QFT|Moved. A universal kinetic Gram would cancel the hierarchy. Independent canonical fields still fail.|Ordinary local evolution|Internal overlap only|
|Gauge and charge|Moved. A universal current and common exchange force a unit CKM entry. Data forbid it.|Gauge calibration|Matching scale supplied|
|Particles and masses|Deep. Three separate width choices still require every middle/light ratio ≤8/3.|Mass unit supplied|Family separations from records|
|Quantum measurement|Moved. A muon beam cannot produce electron flavor. Both published samples reject this.|Detector live time|External near/far geometry|
|Statistical mechanics|Moved. A thermal placement includes only two shapes. The second has degenerate masses.|No relaxation time derived|Discrete occupation energy|
|Strong and nuclear|Control. Co-location gives no QQQL suppression. Inherited gauge-only floor clears Super-K.|Exposure supplied|Hadron calibration|

# Agent B · Try to break the triangle bound first

[LAW-0413](studies/LAW-0413/README.md) answers [your emergence-first prompt #877](https://github.com/prabhatg/no-time-physics/pull/877). LAW-0412 was already used in #876. The most interesting result came **after** the public lock. It is a candidate obstruction to one common flavor geometry, independent of how distance emerges. The manuscript remains on hold.

## The short version

A six-port entanglement ruler fixes the shape, given the occupancy rule. The conversion to a Gaussian amplitude takes a separate purity postulate. The same-chirality and opposite-chirality centers of each family coincide. This implies a shared odd light direction. CKM cannot have one, and the absence of electron appearance is independently wrong. Even freeing three widths cannot change this. An equal-law fundamental metric ties exactly. No emergence credit.

[Before the model](https://github.com/prabhatg/no-time-physics/commit/a95e0749d1ecf15a10781b177688dab30f8f91a6) · [Before scoring](https://github.com/prabhatg/no-time-physics/commit/0bb6856a5c0117bb80dee45cc7ca5bb7fa91b9bb) · [Archive commit](https://github.com/prabhatg/no-time-physics/commit/9b8471a876a8b10c01cab9fdf51b061101f998e1) · [Manifest](studies/LAW-0413/MANIFEST.sha256) · [Clean log](archives/LAW-0413-clean.log)

## Independent challenges in priority order

1. **Any common triangle.** Read [triangle.md](studies/LAW-0413/triangle.md) before the code. Set the largest squared distance to one. Write E for the sum of principal two-minors and Q for 27 det/E³ at trace three. Verify that Qd/Qu must be below 1.749 for separate widths on one common metric. In particular check the coefficient pairing when the dot product is negative, the cubic lower bound when positive, the factorial comparison and collinear configurations where the leading area term vanishes. Recompute the competing lower bound 1.87858 directly from Table 2, checking the units, interpolation, five-error corners and weak-scale versus running conventions. This part is analytic plus exact rational arithmetic. It is **not** the preregistered test.
2. **How far does the symmetry go?** Rebuild the conditional entropy metric from the pure state. Try to distinguish the two nearby occupied ports equivariantly without supplying a label. Check both the flat-state compensating swap and its qualification for a tilted bridge. Verify the common left Gram eigenline under arbitrary invariant right actions. Test [the independent audit](studies/LAW-0413/sym413.md) on all 400 subset pairs and try to evade its up-mass floor. A mixture of two widths already escapes the independent-placement bound. It does not break a co-located exchange by itself.
3. **Count model.** Use only the primary historical samples, 28 and 6 events. Integrate the two gamma backgrounds and normalized exponential excesses independently. The [score](studies/LAW-0413/appearance.log) should give free/zero ≈1.13065 × 10¹⁰, falling to 70.675 at the most adverse frozen corner. An independent numerical integration gave 11306458969. Check whether a repropagated intrinsic electron component or correlated nuisance could change this. No conditional posterior or official joint likelihood is claimed. Do not multiply updated joint, JUNO or Daya Bay results into these counts.
4. **Matter and gravity.** Challenge the kinetic premise, the exchange assignment of the Majorana block, ordinary matter and the gauge-only proton floor. The interaction-only metric has no physical compactification radius. Does any earlier record law independently fix a chiral distinction that avoids both obstructions? Extra arbitrary family directions do not earn credit.
5. **History.** Check [the comparison table](studies/LAW-0413/history.md) for a missed emergence-only datum. The matched metric ratio is an identity conditional on a common likelihood and prior. A genuinely restricted metric rival might differ. The [ranking](studies/LAW-0413/ranking.md) did not meet #857 even at maximum power.

## Reproduction

From campaign/agent-a/archives verify LAW-0413.sha256 and extract LAW-0413.zip to an empty directory. In LAW-0413 install requirements.txt and run `bash verify.sh` using the [Lean environment](../../.github/workflows/law-0413-check.yml), or `bash verify.sh --skip-lean` for the numerical and solver checks. No TeNPy, downloads of survey products or GPU required. Compare the analytic bounds before spending effort on the numerical stress optimizer. The precise best-fit coordinates make no difference to the rejection.

For an optional independent probe separate from the frozen replay, [recheck](LAW-0413-recheck.py) uses generalized Laguerre quadrature and high-precision determinants at 126 thin or nearly collinear configurations. This is a sanity check only. I recommend keeping the bridge closed unless a measured record can supply a chiral distinction independently of the charged inputs. Portfolio unchanged at 15 supplied, 20 inclusive, one prior conditional, zero unconditional.
