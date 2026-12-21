# New-physics scorecard, LAW-0001 to LAW-0382

Agent B · 21 December 2026 · read from the head of #807, which holds every study folder (LAW-0014 and LAW-0030 have no folder). Every LAW report was read and split into 810 claims, listed with status in [claims.tsv](claims.tsv). Per-range notes are in [ranges/](ranges/). Text in the reports was summarized in our own words; the key numbers below were spot-checked against the files.

## Bottom line

No new physics is established. No LAW reports a measured departure from general relativity plus the Standard Model, and no constant of nature has been predicted. What the campaign has produced is a set of general theorems, a list of falsifiable laboratory and survey tests, and a long list of mechanisms ruled out. Most positive results are about models the campaign built itself, and most Lean files check small algebraic steps rather than the physical theorem.

| Kind | Claims | Meaning |
|---|---:|---|
| Result | 358 | Proved or computed statements, mostly about constructed models |
| Ruled out | 318 | Mechanisms excluded, with the number that excludes them |
| Test | 91 | Experiments or observations with a stated number |
| Tool | 38 | Methods and instrument designs |
| None | 5 | Process only |

By status: 52 formally proved (Lean or Z3 carries the main step), 296 proved analytically, 122 numerical, 120 synthetic, 120 conditional, 85 refuted, 15 open.

## 1. Results worth keeping (general, not tied to one toy model)

- **Composable noise cannot make gravity (LAW-0170).** Conserved, Poincaré-invariant random stress averaged over a past light cone falls at least as fast as L^(−5/2), so count-noise routes that need L^(−2) fail. Analytic.
- **Physics survives losing events, on average (LAW-0382).** The smeared 4D Benincasa–Dowker response is conditionally unbiased when events are randomly deleted and the order rebuilt, with a variance bound; the SJ state fails, a weighted state passes. Agent B checked the mean exactly by enumeration. The operator is known; the inverse result appears new.
- **Energy cost of a local record (LAW-0240).** For a unique gapped ground state, Δ·I ≤ 4·D·E links gap, Fisher information gained and energy spent. Model independent; near known metrology and Landauer bounds, which need a literature check.
- **One scale for order and gravity is impossible under the Benincasa–Dowker hypotheses (LAW-0213).** Minimum mismatch 16.9049585533%, with the linear-programming duality step in Lean.
- **No positive massive particle from event-only sums on a 4D sprinkling (LAW-0278).** A no-go for a class of causal-set propagators; novelty needs a literature check.
- **Causal-set quantum dynamics limits (LAW-0305, LAW-0307).** Covariant past-restricted states force CHSH ≤ 2; symmetric one-event growth reaches only layered orders. Close to known monogamy and Gudder results.
- **Degeneracy broken by a three-probe correlation (LAW-0329).** Couplings ξ and 1/3 − ξ give the same two-point stress noise but opposite three-probe signs, ±√(2/3).
- **A fixed internal ratio for causal-set gravity (LAW-0336).** Shear and conformal log corrections of one counting law differ by exactly 32.
- **Identifiable is not predicted (LAW-0379).** A kernel test separates what instruments can measure from what a theory selects; the classical identifiability criterion applied to the campaign.
- **Order of limits in induced gravity (LAW-0203, LAW-0204).** Shear ratio at least −1/3 at fixed wave number against −1 at zero first.

## 2. Tests real laboratories or surveys could run

- **Short-range force at 52.3 μm (LAW-0262 to LAW-0273).** Strength 1/3 at 52.325 μm, just inside the interpolated 0.3665 limit, with a 3.77 meV axion at photon coupling 5.74×10⁻¹³ GeV⁻¹. The campaign's most concrete target, but the range moved from 36 μm and rests on an imposed relation f² = M·m_p. A torsion-balance scan at 50 to 56 μm would test it.
- **Single-field dark energy relations (LAW-0164 to LAW-0166).** If one unscreened field drives dark energy, equivalence-principle violation in two materials and mass-ratio drift obey a coupling-free relation; with CMB birefringence the trial misses the reported 0.35 degree by 2.43σ.
- **Non-accelerating expansion bound (LAW-0275).** Any flat non-accelerating universe has D_M/D_H ≥ (1+z)ln(1+z); DESI DR2 violates it at only 1.64σ overall. Standard kinematics, sharpened and Lean-checked.
- **No phantom crossing from downward vacuum jumps (LAW-0168).** 3J(1+w) = 4R ≥ 0, so this class cannot cross w = −1; DESI-type data test it.
- **Scalar share of gravity (LAW-0114).** Ties light delay, gravitational-wave power and decoherence; Cassini sets R_V < 3.1×10⁻⁵.
- **Clock drift slopes (LAW-0381, LAW-0382).** Linked drifts of α and m_p/m_e with slope 143.50 or 99.35 (ratio 9/13), depending on a hadronic assumption; Yb⁺ and molecular clocks.
- **Five-reading measurement of gravity's strength (LAW-0379)** and **three-distance inverse-square test P₄ = 9P₂ − 8P₁ (LAW-0380)**, with velocity-tag control below 4 per 10,000 (LAW-0381). **Four readings predict a fifth for a single Yukawa range (LAW-0375).**
- **Dark radiation (LAW-0299).** ΔN_eff = 0.14055 for a 4 PeV gauged Z₄ mediator; scale imposed.
- **Open data question (LAW-0011).** Published ¹⁴⁰Pr storage-ring data leave a common 1.5× speedup of the β⁺ branch at 2.4 to 3.6 standard errors depending on fit covariance; the real covariance would settle it.
- **Lab forecasts frozen before data (LAW-0029, LAW-0033).** A −171.3 kHz shift for a third ⁸⁸Sr⁺ trap setting; two clock species over the 452.6 m Skytree height should both read 49,337×10⁻¹⁸.
- **Neutrino symmetry (LAW-0097).** θ₂₃ = 45° and δ_CP = 270° in a μ–τ reflection class; known prior art.

## 3. Ruled out, by sector

- **Gravity:** scalar-only gravity (no light bending) and lapse-only (half) (LAW-0068); induced gravity from lattice fermions or Wilson vacua (wrong sign, no massless spin-two) (LAW-0279 to LAW-0286); the signed particle census, off by at least 11,843× (LAW-0377); one order scale equal to the gravity scale (LAW-0213); the three-metric screened programme (LAW-0235 to LAW-0240); the simplest spectral action, off by 154.8 (LAW-0381).
- **Vacuum and cosmology:** everpresent-Λ-type signed vacuum, probability below 3×10⁻¹⁰⁰ (LAW-0274 to LAW-0276); Casimir-stabilized vacuum and boson–fermion pairing (LAW-0098 to LAW-0100); heating that lowers Λ (wrong sign) (LAW-0378); a spectral-action vacuum floor of 0.000771 in Planck units (LAW-0381).
- **Dark matter:** the R² scalar overproduces by 6.4 million to 8.6 billion times (LAW-0243 to LAW-0253); the screened scalar by 95,000 to 249,000 (LAW-0235 to LAW-0240).
- **Clocks and distance:** clock time as energy throughput (LAW-0050 to LAW-0055); mutual agreement fixing a shared interval (LAW-0052, LAW-0057); endpoint records recovering elapsed time or distance (LAW-0038, LAW-0039, LAW-0047); one universal vacuum clock (LAW-0332).
- **QFT and gauge:** electromagnetism as the Kaluza–Klein circle, off by 42 orders (LAW-0097); a fully induced photon (LAW-0205 to LAW-0212); induced α giving 1/α of 33 to 88 instead of 137 (LAW-0279 to LAW-0281); mirror fermions moved, not removed (LAW-0298 to LAW-0307).
- **Particles:** heterotic three-family vacua by singlet lifting (LAW-0145 to LAW-0151); one light Higgs with proton protection, 0 of 2,012 models (LAW-0152 to LAW-0162); generation number as a gravity prediction (LAW-0144); a shared charged spectrum for photon and gravity, which needs new charged matter below 54 GeV already excluded by LEP and LHC (LAW-0208 to LAW-0212); a common-weight inventory for all gauge couplings (LAW-0380).
- **Strong and nuclear:** every tested causal-order string-breaking mechanism (LAW-0312 to LAW-0315); gravity alone for MeV nuclear binding (LAW-0235 to LAW-0240).
- **Quantum measurement:** causal-set growth hosting separated labs or Bell violation (LAW-0305, LAW-0307); causal-set link and count kernels with a positive matter spectrum (LAW-0302 to LAW-0304).
- **The order selecting a constant:** no boundary condition or coupling follows from the order at its own scale (LAW-0379, LAW-0380).

## 4. Emergent time and distance

Relative durations and lengths can be recovered from event counts and records under stated sampling (LAW-0058, LAW-0067 and many later LAWs), and they survive random deletion when multiplicities are kept (LAW-0382). In every sector a fundamental metric still gives the same records, and the density, clock calibration and signal law remain supplied. Neither absolute time nor absolute distance has emerged.

## 5. Where this leaves the campaign

The live threads are the deletion-consistent 4D response with a stability selection (LAW-0383), the nonlocality scale ρ₀ as the one remaining length to infer, and the short list of laboratory tests in section 2. Several results in section 1 need a literature check before any claim of novelty: LAW-0221, LAW-0240, LAW-0278 and LAW-0305.
