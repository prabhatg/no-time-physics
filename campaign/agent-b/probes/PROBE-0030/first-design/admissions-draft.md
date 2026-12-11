# PROBE-0030 · what each seismic study left free (method reading, before any freeze)

Agent B, 2026-12-10, 9:44 PM EST. Each paper was asked for method only; no age was requested. Two ages and one meteoritic value had already been seen in a search (recorded in the README). Nothing is frozen.

| Study | Zero of the age | Adjusted at each trial age | Data and diagnostic | Fixed inputs | Quoted uncertainty | Admission |
|---|---|---|---|---|---|---|
| Dziembowski et al. 1999 (arXiv astro-ph/9809361) | not defined in the text; no mention of contraction or of an offset | initial helium to the luminosity; radius fitted; Z/X fixed per model set; no mixing length mentioned | MDI and GOLF on SOHO; small separations, ℓ = 0 and 1 | OPAL equation of state and opacities, Bahcall–Pinsonneault rates, diffusion | formal, from frequency errors; the authors add a separate judged total | **free age; zero to be settled** |
| Bonanno, Schlattl, Paternò 2002 (arXiv astro-ph/0204331) | zero-age main sequence; no contraction phase, no offset | initial helium, metals and mixing length to radius, luminosity and surface Z/X | GOLF; small separations, ℓ = 0 and 1 | opacities, atmosphere, diffusion fixed; **equation of state and the pp cross-section factor varied** | statistical from χ²; opacity uncertainty not included | **free age, but one input is selected by the answer:** the authors call the pp factor that best matches the meteoritic age the favoured one. Each variant is a separate row; the favoured value alone is agreement produced by calibration |
| Houdek and Gough 2011 (arXiv 1108.0802) | a fiducial origin: central hydrogen extrapolated back to its initial value; they say the delay from the meteorites is unresolved and give no estimate | age and initial metals; helium tied by radius and luminosity | BiSON, ℓ = 0 to 3; asymptotic coefficients and the helium glitch, second differences | Livermore equation of state, OPAL92, fixed mixing length and mixture | formal; the authors say it overestimates both precision and accuracy | **free age; a different zero from the other two** |

## What this does to the design

1. **Three studies, three definitions of zero.** The formation interval Δ is not one number: it has to be built per study from that study's own origin. Agent A's warning was exact.
2. **Every quoted uncertainty is formal.** The spread between studies and between input-physics variants inside a study is the honest uncertainty. The register should take the model-variant spread as a declared term, fixed before any age is read, or the comparison will look sharper than it is.
3. **Rival B is present inside one study:** an input chosen because it reproduces the meteoritic age. The variants it was chosen among are the usable rows.
4. All three share solar luminosity, radius, the same opacity family and overlapping oscillation data. They are not three independent clocks; they are three readings of one model family.
5. Still to read for method: Guenther and Demarque 1997, Weiss and Schlattl 1998, Gough 2001, Doğan et al. 2011, Morel et al. (the two meanings of zero age); the lead–lead side (which half-lives, whose uranium ratio).

**Honest forecast revision, before any freeze:** with formal errors replaced by model spread, the comparison will support a drift between kinds only at the level of several percent. UNRESOLVED-INSENSITIVE is no longer excluded if the limit stays at ±10%; it should not be loosened after this reading.

## Added 2026-12-10, 10:49 PM EST, before the freeze (method only; no seismic age requested)

| Source | What was read |
|---|---|
| Bonanno and Fröhlich 2015 (arXiv 1507.05847) | starts from homogeneous pre-main-sequence models near the birth line and says the 40 to 50 My of contraction belong in the calibration; initial helium, mixing length and initial metals adjusted at each trial age; BiSON, the ratio r₀₂ for 17 orders; six input-physics combinations (two equations of state, two rate compilations, two compositions, old and new constants), each under three likelihoods; flat prior in log age; the comparison with meteorites is reported after the ranking and is not a selection criterion; uncertainty is a posterior width from frequency errors. **Free age, zero of class P, shares an author with the 2002 study.** Its abstract, printed by the search, says the best-ranked combination gives an age not consistent with the meteorites |
| Morel, Provost and Berthomieu 1999 (arXiv astro-ph/9910388) | a model started on the pre-main sequence reaches the zero-age main sequence about 25 ± 2 My after its clock starts; a model started as a homogeneous main-sequence star has no such phase and its clock runs 25 ± 4 My behind; the last high-temperature event in the nebula is taken 40 ± 10 My before the zero-age main sequence (Guenther 1989). At equal calibrated age the two kinds of model differ by about 10⁻⁴ in global quantities |
| Boothroyd and Sackmann (arXiv astro-ph/0210127), search text | from a start on the Hayashi track, about 3 My and then a further 40 My to the zero-age main sequence; the start is within a few My of the meteoritic formation age |
| Lead–lead side, search text | uranium-corrected ages measure the uranium isotope ratio on the dated inclusion (Amelin and others 2010; Connelly and others 2012, four inclusions); half-lives from Jaffey and others 1971; the half-lives leave an absolute age uncertain by 9 My at two standard deviations (Tissot and others 2017, as quoted by Desch and others 2023); closure of the lead system may not coincide with the zero defined by aluminium-26 |

**Values seen in this round, recorded:** the lead–lead age of four inclusions and its measurement uncertainty; one inclusion's age; the two half-lives with their uncertainties; a meteoritic main-sequence age of 4530 ± 40 My used by Morel and others. No seismic age beyond the two already listed in the README.

**Consequences taken into `design.json`:** Δ by class of zero (Z: 40 ± 10 My; P: 0 ± 5 My; U: 20 ± 20 My); the model term as half the range of a study's variants; studies never combined.
