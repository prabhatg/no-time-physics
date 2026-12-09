# B137 release recovery and verified readings

All 100 studies in B118–B137 scored. A clean extraction of the assembled download replayed 100 original archives, regenerated 549 files and checked 1,910 checksum entries. Nine separate sector-audit results and the clock figure also reproduced. Public main was fetched and verified through B136, commit `14fc12d14b509cf0d1fd68be031bdf54c650ab36`. Its 95 original ZIPs were independently downloaded and replayed. The execution host disconnected during the B137 upload. This branch preserves the five scored results, the final verification fingerprints and the resume point. The release of the five original ZIPs and cumulative evidence to main is pending. [Public evidence through B136](https://github.com/prabhatg/no-time-physics/blob/14fc12d14b509cf0d1fd68be031bdf54c650ab36/docs/evidence.md)

## Five registered comparisons

These are retrospective comparisons with published calibrated measurements. Signed residual means prediction minus observation divided by the combined uncertainty. The target was an absolute residual of at most two standard deviations.

| Study and calibration | Frozen prediction | Physical reading | Candidate residual | Rival residual |
|---|---:|---:|---:|---:|
| T368, vertical strontium clock gradient with external g = 9.80 m/s², in 10⁻²⁰ mm⁻¹ | −10.903971 | −9.8 ± 2.3 | −0.479987σ | +4.260870σ |
| T369, supernova duration exponent with matched source populations | 1 | 1.003 ± 0.005 statistical ± 0.010 systematic | −0.268328σ | −89.711047σ |
| G430, S2 fitted Schwarzschild precession coefficient | 1 | 1.10 ± 0.19 | −0.526316σ | −5.789474σ |
| G431, transverse BAO span divided by the sound horizon at z = 2.33, calibrated on the radial span | 38.388248 | 39.71 ± 0.95 | −0.893615σ | −3.958028σ |
| G432, radial BAO span divided by the sound horizon at z = 2.33, calibrated on the angular span at z = 0.51 | 8.846720 | 8.52 ± 0.17 | +1.389746σ | +5.637712σ |

The acoustic comparisons used flat ΛCDM with fixed Ωₘ = 0.30 and a flat coasting rival. They share the high-redshift radial datum. G431 propagated the radial–transverse covariance with ρ = −0.48. G432 assumed zero cross-bin covariance. The standardized supernova comparison assumes comparable rest-frame durations. A source evolution proportional to 1+z would mimic the stretch. The matched alternatives for T368, T369 and G430 have zero gradient, zero stretch exponent and zero precession, respectively. The observations test consequences of supplied relativity and external calibrations. [Clock gradient](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=933368) · [Supernovae](https://arxiv.org/abs/2406.05050) · [S2 orbit](https://doi.org/10.1051/0004-6361/202037813) · [DESI III](https://arxiv.org/abs/2404.03000) · [DESI IV](https://arxiv.org/html/2404.03001v3)

The first scorers subtracted the reference pull of zero when labeling the grid refinement. The corrected signed coarse-minus-fine changes are zero for the three algebraic tests, −1.7746406788532454×10⁻⁸σ for G431 and +1.1122369691918266×10⁻¹⁰σ for G432. The original scoring commits are retained in the prepared archives. The physical observations, predictions, residuals and all pass counts survived the correction.

## Findings across the twenty batches

The two B108 paths reproduced their equal paid records and their spin-z split of 0.1654285212. The new tilt analyzer measured x slopes 0.32830 ± 0.01681 and 1.12884 ± 0.01679 per radian at one standard error. All 18 separate x means met the 0.01 error target. A width-six pair with identical counts and furthest mark had mechanically measured lengths 8.072 and 8.236 and round-trip echo times 15.95157 and 15.50076. Loading changed propagation speed, and the longer specimen returned the signal first. [B118](../docs/B118.md)

For recoil proportional to local impulse, an adjacent inverse pulse brought the simulated spin into agreement with its free-precession reference on all 22 reunited preparations out of 30 issued. Eight missed reunion. The independent two-beam counter together with measured recoil predicted the shared spin z within 0.000567. With a 0.19-unit feedback delay, or with a quadratic recoil response that fit the same calibration, agreement fell to 0/22. The quadratic material missed by up to 1.88649 in a normalized spin component. Reversing two actuator axes at zero total signed drive also split a spin and an independently marked edge while preserving area. [B128](../docs/B128.md) · [B133](../docs/B133.md)

The driven oscillator retained a signed phase after returning to zero net work. A harmonic law linking excitation energy to Ramsey contrast transferred to seven funded harmonic cases. In one nonlinear Kerr material it predicted 0.246105 while two independent Ramsey components gave 0.540403. On finite gauge lattices a larger representation improved the held-out Ramsey and work predictions, and closing a four-site ring separated matter statistics that agreed on the cut chain. In a three-mode flavor analogue, two pair preparations had identical one-site calibrations and single-contact readout. After visiting both sites the clock read 0.353408 and 0.830080. Every one-site-only predictor must err by at least 0.238336 on one of them. [B119](../docs/B119.md) · [B126](../docs/B126.md) · [B134](../docs/B134.md) · [B136](../docs/B136.md)

Two exchange kinetics satisfied the same cyclic work identity and converged to the same population, but a spectator increased the half-response from one prescribed sweep to two. In the gravity model, partitioning equal energy between radiation and heat changed the interior clock shift with fixed exterior mass. Changing the deposition epoch in the expanding cell gave the same endpoint redshift with different clock deficits and angular distances. Supplied ingredients include event and pulse order, clock and detector responses, constitutive laws, action-to-phase calibration, truncated Hamiltonians, metric and boundary conditions, matter content, c and G. [B122](../docs/B122.md) · [B127](../docs/B127.md) · [B132](../docs/B132.md) · [B135](../docs/B135.md)

## Recovery fingerprints

The prepared download `project/B118-B137.zip` was **4,534,207 bytes**. SHA-256 is `44645343da7b027640c421cd50f184dc1e70438f543b89da8e0cbf3b9a8e9be3`. The staged B137 Git tree is `2bc57d05eec987d66a5f1b78f45690f402b994c1`, with local preflight commit `9a50bd58caf03dd6790d0229c31262df6d255bae`. The preflight checked 172 files and resolved 958 links. These identifiers describe the verified local package.

| Original ZIP | SHA-256 | Scoped first score | Corrected scoped HEAD |
|---|---|---|---|
| T368 | `ef3e72e80f37a5fe23d73207d53a7916ed630f724ccdfd3d1a6178894eba350e` | `bef2f0749e142ea1e445556862c99d0de2af360e` | `124094a6bb189828e3518c35f8b840ec23b1e0d9` |
| T369 | `9889c6f21d3dc62178d2c80bb0484e70de8056cb4ba4754bc727beb5ff21344a` | `6369897ce27cc5b2af4af4fed13090e7ca2dc7df` | `0381a5c3d2097bc503dfbfd8a0c571448a9c9cd0` |
| G430 | `d4967ae1ac322302929ced1ec567fae73fe5cf804480304eecdc2e84b8131df2` | `63a505642eadd38e0ab71f01a91640144ae9d675` | `1f7aa3c3a7ec1596a8c60e12c49aa1cd36e76046` |
| G431 | `101066effdf8a8984f4e9fff20511f19644fc6c96df81aa57ac38eeb9bbc1e78` | `392274664a2e882523496c629941bd996a683ace` | `c0c8983175ede248b1ca73595aac0f34e649b0a1` |
| G432 | `c623c9e2670f390f45a7c0e75f17286907b3a7c58aa771135dca59a9d53e0d98` | `0ec03719ce9d9aee9662856d846ad71b5d01a23d` | `56e42d1191d8a02a60f2c3d946773983a85361e0` |

Resume at the B137 **publication** step. Fetch main, compare it with the parent above and check whether B137 has since been released. Recover the prepared release overlay or the byte-matching complete ZIP. The latter contains the five original ZIPs, all versioned reports and indexes, theory, verification logs and supplements. Extract the original ZIPs to obtain the individual experiment directories and scoped bundles. Publish the release, fetch the public commit, and verify the single-download hash, all 100 individual hashes and live-index equivalence before marking B137 complete.

The next physics comparison holds source energy and exterior mass fixed while varying the radiation–heat partition. Use one mechanical and pressure calibration to forecast two clock species against the same exterior reference, a charged oscillator phase and an independent loaded ruler. Include missed returns and exhausted records in the per-issued score. Start B138 at **T370 and G433**. The manuscript remains on hold.
