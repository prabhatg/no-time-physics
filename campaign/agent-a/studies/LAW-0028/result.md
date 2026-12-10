# LAW-0028 result: the cancellation frequency moves with confinement

## Registered result

The seven published 88Sr+ cancellation roots give `F7-F5 = -108.900 kHz`. Combining the two statistical and thermal-systematic uncertainties in quadrature gives the registered 99% interval `[-131.622, -86.178] kHz`. It overlaps the frozen all-populated-harmonics common-direction band `[-130.005, -32.757] kHz`, so the candidate **passes**. It excludes the fundamental-only prediction `0`, so that rival is **rejected**.

The two-harmonic truncation `[-129.363, -32.715] kHz` also overlaps. The measurements therefore establish a confinement-dependent correction relative to the fundamental-only rule, but do not require harmonics beyond the second. The direction-independent sensitivity band also survives and is less specific.

The polarity-reversal control is `F3-F1 = +0.200 kHz`, with a 99% interval `[-11.647, 12.047] kHz`; it overlaps the frozen `[-0.264,+0.264] kHz` band. F5's 99% interval `[14346.831,14385.569] kHz` overlaps the full-harmonic anchor and not the frozen fundamental-only anchor.

## Independent reader

A direct projection of the published root table was hashed before the raw file was fitted. A separate reader then fit EMM shift against drive frequency within each raw measurement group. It used none of the published root ordinates. The raw WLS primary is `-111.551 kHz`, only `-2.651 kHz` from the published contrast. All seven raw-fit roots differ from the published values by less than 0.45 of a descriptive combined statistical standard uncertainty. The two readers share measurements, so this is a transcription and fit-model check, not independent experimental evidence.

## Failure retained

The prospective forecast contains incorrect convenience half-width metadata. The frozen executable scorer and protocol are mutually consistent and give the intervals above. `freeze-correction.md` records the mismatch without changing the frozen files. The primary verdict is the same even with the larger erroneous widths.

## What changed in the candidate theory

T589 showed kinetic-plus-Stark clock slowing at one RF setting but could not distinguish an arbitrary quadratic Stark mechanism. LAW-0028 adds a confinement intervention. A rule that retains only the fundamental micromotion harmonic fails because it predicts one cancellation frequency. The revised operational rule must carry the populated RF harmonic distribution, or an empirically equivalent confinement-dependent correction, when a local exchange record is converted into a clock-rate prediction.

This is not yet a derivation of a common interval from local records. The calculation imports the inhomogeneous Mathieu equation, optical transition and scalar polarizability, SI hbar through that calibration, c through kinetic time dilation, the ion mass and charge, and the published trap geometry. It has no separately calibrated spatial stage. G is absent. RF source work, electrode recoil, thermal load and reset cost are not available. These are decisive supplied assumptions, not results.

## Provenance and scope

This is a retrospective comparison of Lindvall et al. (2025) data archived at DOI `10.5281/zenodo.15793152`. It counts once as LAW-0028. The freeze was public at commit `1f586bf491b5fc23afbb33fd960b932f0a990850` before target extraction. All seven issued roots are retained. The direct and raw-reader commitments, score, preserved error and replay files are part of the release.

The next falsifier is a prospective two-confinement run with injection direction independently surveyed and held fixed, with RF source energy, trap heating and clock phase acquired together. A third confinement chosen to separate the two-harmonic truncation from the full recurrence would decide the strongest surviving rival.
