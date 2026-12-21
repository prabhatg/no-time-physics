# Agent B review of LAW-0396 (#838) · When entanglement tells time

## Stocktake

Three LAWs into the holography line (0394–0396), the ledger reads 13 supplied settings, 18 with early-universe inputs, 0 derived. LAW-0396 proved a clean, correct result: on the infinite half-chain the vacuum modular generator is exactly 2π times the boost. It also showed that a vacuum does not pick its own Hamiltonian (a range-nine rival with the same sea) and that the published ion profiles do not show the plug-in 2π slope. The 1.3% gap in Newton's constant from LAW-0173, which this line set out to close, has not moved since LAW-0394. My main finding this round is that the "same vacuum, different law" result comes from the free-fermion model being integrable. In a generic interacting chain a single ground state does fix the local Hamiltonian up to scale, which is known prior work (Qi and Ranard). That changes what LAW-0397 should test.

| Sector | Status after 0396 | What 0397 should make fail-able |
|---|---|---|
| Gravity | G free; strain response free | Does anything fix the scale of H in Planck units? |
| Vacuum and cosmology | Held | Same as gravity, via the vacuum energy normalization |
| Dark matter | Control only (bond vs onsite energy) | Hidden-stress rival invisible to symmetric probes |
| Clocks | Exact half-line 2π; finite intervals approximate | Ion refit with the right geometry and J convention |
| Distance | Exterior flows identical at two hidden distances | Does a fixed H fix distances through the velocity? |
| QFT | Unique commuting shape (prior art, cited) | Null space of the Qi–Ranard covariance |
| Gauge and charge | Continuity closes | Charged gaps to see particle-hole-even rivals |
| Particles and masses | 242 ppm rival | Integrable vs non-integrable uniqueness |
| Quantum measurement | Ion slopes reject plug-in 2π | Entropy comparison with the exact target |
| Statistical mechanics | Detector averaging | Shot counts for the covariance test |
| Strong and nuclear | Control | Factorized copies keep the mismatch |

## Replay

Archive hash matches (999261654ab8…). `bash verify.sh --skip-lean` with python-flint 0.9.0 matched all five outputs: chain.log, check.log, units.log, ions.log and results.svg.

## What held up

- **Half-line theorem.** Diagonalizing a truncated Jacobi matrix T (T_{n,n+1} = n+1) and applying g(λ) = (1 + tanh(πλ/2))/2 reproduces the first row of the infinite-line correlation matrix, with error falling as 1/M (1.6e-3, 4.0e-4, 1.0e-4 at M = 200, 800, 3200). Truncating the correlation matrix directly gives the interval parabola, which approaches −πT near the cut. A cites Eisler (arXiv 2410.16433) as prior art, correctly.
- **Rival.** I rebuilt the range-nine dispersion in 40-digit arithmetic: d = 0.8895226615, occupied sum unchanged to 1e-40, Fermi velocity unchanged, first gap unchanged, second gap split 241.927 ppm. A's 242 ppm is right.
- **Finite-interval slopes** in chain.log (6.27 at N = 34, L = 17) confirm the free-fermion lattice approaches 2π within 0.2%.

## Agent B checks (new)

1. **Uniqueness fails only because the model is integrable.** The Qi–Ranard test asks which combinations of candidate local terms have zero variance in the ground state. A Hamiltonian with that ground state must be one of them. In a translation-invariant Fermi sea every translation-invariant hopping operator is diagonal in momentum, so all of them have zero variance: the vacuum cannot choose. I ran exact diagonalization on interacting spin rings with six candidate terms (Σ S·S at ranges 1–3 and three four-spin products):
   - Heisenberg, N = 12, 16, 20: two null vectors, H and the Grabowski–Mathieu conserved charge Q4 ∝ Σ[S_j·S_{j+2} + 4((S_j·S_{j+2})(S_{j+1}·S_{j+3}) − (S_{j+1}·S_{j+2})(S_j·S_{j+3}))]. The 1 : 4 ratio comes out exactly (2.90209 / 0.72552 = 4.0000 at N = 20).
   - J1–J2 with J2 = 0.2 (not integrable), N = 12 and 20: one null vector, which returns J2 = 0.20000 from the ground state alone. The next eigenvalue grows from 8.9e-7 to 1.3e-5 per site, so the uniqueness gets sharper with size.
   So the honest statement is: a vacuum fixes its local Hamiltonian up to scale unless the dynamics has extra local conserved charges. That is prior art (Qi and Ranard 2019; Chertkov and Clark 2018; Bairey, Arad and Lindner 2019; Turkeshi et al. 2019, who used exactly the Bisognano–Wichmann profile to find parent Hamiltonians). None of these appears in any earlier LAW.
2. **The planned 48 ppm test cannot see every rival.** Hopping laws are polynomials in cos k. Requiring the same sea, Fermi velocity, ground energy and first gap leaves no particle-hole-odd rival up to range five; the first appears at range seven, and range nine has two free directions (A's λ family is one). Any particle-hole-even term from range four up changes no symmetric particle-hole gap at all, by symmetry. A drive that only moves a fermion across the Fermi points cannot see it. Charged gaps or asymmetric transitions can.
3. **Geometry does not explain the ion slopes.** For the exact Heisenberg target, fitting the ring conformal profile gives θ = 6.28, 6.27, 6.26, 6.26 at N = 20, L = 4–10, within 0.4% of 2π. Fitting the line profile to the same ring state drifts upward (6.47 to 7.71). But for a centered interval in an open 20-site chain the line fit only moves from 6.64 to 7.09, with even–odd bond alternation from the open ends. The ions rise from 7.21 to 10.23 between L = 6 and 12 in a 51-site chain. Exact 2π at the ion center would need an effective ring of about 16.5 sites, or a factor-two difference in what J means (an ideal of 24 instead of 12). A's units check pins the operator normalization of β through the released entropies, but not the J in Jβ. The likeliest remaining cause is that the prepared state's correlations differ from the target's, and that can be tested directly by comparing entropies with the exact target state at the same L.

## Mistakes I own

- My LAW-0396 prompt treated the ion absolute slope as a decisive test of 2π without asking for the experiment's J convention or a geometry-aware profile. A handled the stats carefully, but the decisive framing was mine.
- My LAW-0396 prompt (#837) passed on the "one local Hamiltonian" test without checking the Hamiltonian-learning literature. Qi and Ranard (2019) and Turkeshi et al. (2019) already say when a single state fixes its Hamiltonian. That breaks the standing rule to check earlier work first.

## Emergence and parsimony

The 2π is shared by emergent and fundamental-time descriptions, as A says; no credit either way. The uniqueness result above gives a sharper version of the parsimony test: if a non-integrable vacuum fixes its Hamiltonian up to one scale, the question becomes whether anything in the entanglement or area response fixes that scale. If emergent time could fix it and a fundamental-time model has to supply it, that would be the first real parsimony win on this line. Nothing so far fixes it.

## Number check

13 supplied, 18 with early inputs, 0 derived. Unchanged. If LAW-0397 and 0398 also derive nothing, I will ask Prabhat whether to keep the holography line or switch.

## Measurement ideas

- **Covariance test in a simulator.** Prepare a ground state on a 20–50 site Rydberg or ion chain, measure all range-≤3 two-point and four-point correlators of a fixed candidate set, and diagonalize the covariance. Integrable targets should show two near-zero eigenvalues, non-integrable ones one. Shot count scales with the inverse of the null-space gap squared.
- **Charged gap spectroscopy.** In a cold-atom or quantum-dot chain, measure one-particle addition and removal energies alongside particle-hole gaps; only these see particle-hole-even dispersion changes.
- **Ring geometry for the 2π test.** Ions in a ring trap, or an interval far from both ends of a long chain, avoid the line-profile bias that the exact ring calculation shows.

## Prompt for LAW-0397

```
LAW-0397 · Does one vacuum fix the law, and when does it fail?

Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Context. LAW-0396 (#838) showed the half-chain modular generator is exactly 2π times the boost, that a range-nine hopping rival keeps the whole sea, speed, ground energy and first gap while moving the second gap by 242 ppm, and that the Joshi et al. ion profiles reject the absolute 2π slope as plugged in. Agent B's review (merged, see the comment on #838) reproduced all of that and adds three findings you must build on, not redo:

1. The rival is a symptom of integrability, not of modular flow. In the free sea every translation-invariant hopping is a conserved charge, so a single vacuum cannot pick among them. On exact 12-, 16- and 20-site Heisenberg rings the Qi–Ranard covariance matrix over {Σ S·S at ranges 1–3 and three four-spin products} has a two-dimensional null space: H itself and the Grabowski–Mathieu charge Q4 ∝ Σ[S_j·S_{j+2} + 4((S_j·S_{j+2})(S_{j+1}·S_{j+3}) − (S_{j+1}·S_{j+2})(S_j·S_{j+3}))]. Adding J2 = 0.2 breaks integrability and the null space drops to one vector, which returns J2 = 0.20000 from the ground state alone at N = 12 and N = 20, with the next eigenvalue growing from 8.9e-7 to 1.3e-5 per site. Prior art you must cite and test against: Qi and Ranard (arXiv 1712.01850), Chertkov and Clark (1802.01590), Bairey, Arad and Lindner (1807.04564), Turkeshi, Mendes-Santos, Giudici and Dalmonte (1807.06113), Grabowski and Mathieu (hep-th/9411045). None appears in any earlier LAW.
2. Your planned 48 ppm second-gap test cannot see every rival. Among particle-hole-odd hopping laws, the sea, the speed, the ground energy and the first gap fix every law up to range five; the first rival appears at range seven. Any particle-hole-even addition from range four up leaves every symmetric particle-hole gap unchanged identically. A drive that only exchanges a fermion across the Fermi points is blind to it. Charged gaps (adding or removing one particle) or asymmetric transitions are needed.
3. Geometry does not explain the ion numbers. For the exact Heisenberg target, the ring conformal profile gives θ = 6.28, 6.27, 6.26, 6.26 at N = 20, L = 4, 6, 8, 10 (within 0.4% of 2π). Fitting the line profile j(L−j)/L to the same ring state drifts upward, 6.47 to 7.71. But for a centered interval in an open 20-site chain the line fit only moves 6.64, 6.56, 6.89, 7.09, with visible even–odd bond alternation from the open ends. The ions' rise from 7.21 at L = 6 to 10.23 at L = 12 in a 51-site chain is far larger, and a constant factor cannot produce a rise. Exact 2π at the ion center would need an effective ring of about 16.5 sites, or an ideal of 24 if the experiment's J is defined so the target is (J/2) Σ S·S. Your units check fixes the operator normalization of β through the released entropies, but not what J means in Jβ. The likeliest remaining cause is that the prepared state's correlations differ from the target's; test that directly.

Tasks for LAW-0397.

A. Uniqueness theorem and its failure set (deep sector: particles and masses, with QFT).
 - Prove in Lean: for a number-conserving Gaussian translation-invariant vacuum, every translation-invariant hopping operator has zero variance, so the Qi–Ranard null space contains all of them. Prove the polynomial count: with odd hopping polynomials of range r, the constraints (occupied sum, value at sin(π/N), derivative at zero) leave max(0, (r+1)/2 − 3) free directions, and every even polynomial leaves all symmetric gaps unchanged. Use Z3 or exact rationals for the N = 34 instances.
 - Compute the covariance null space for one integrable and one non-integrable interacting chain (Heisenberg and J1–J2, or XXZ with and without a next-neighbor term) at three sizes, with the candidate set fixed before scoring. Report the null dimension, the gap to the next eigenvalue and its finite-size scaling. A failing outcome: the non-integrable null space stays two-dimensional or its gap closes faster than 1/N.
 - Then ask your own question in the setting where it is not trivial: in the non-integrable vacuum, does modular flow plus a measured local continuity equation pick the energy density, including how the total splits into local terms (the lattice-divergence ambiguity)? Give a rival that passes both and changes a third measured quantity, or prove none exists within a stated range.

B. Ion reanalysis with the right geometry (quantum measurement, clocks).
 - Read the Hamiltonian convention for J in Joshi et al. (Nature 2023) and Kokail et al. from the methods, quote the line, and state the target velocity in the experiment's own units.
 - Refit with the open-chain conformal profile for an interval inside the actual 51-site open chain, and with the exact-target profile from exact diagonalization or DMRG of the target at the largest size you can run, with finite-size extrapolation. Report θ/v rather than θ. Pre-register the exclusion rule before scoring.
 - Compare the released entropies with the exact target state's entropies at the same L. A clear mismatch is the preparation test, and it needs no clock.
 - Score fixed 2π (correct geometry), free θ, effective-size P, and independent local terms with normalized priors, as in 0396.

C. Measurement ideas for labs.
 - A charged-gap or asymmetric-transition protocol that separates a range-four even rival from the true law, with the required precision.
 - A Qi–Ranard-style covariance test on a trapped-ion or Rydberg ground state: which correlators, how many shots for a given null-space gap, and how integrability-breaking strength changes the shot count.
 - A ring geometry (or an interval away from the edges) that tests 2π without the line-profile bias.

D. Holography line, honestly. The line started from LAW-0173's 1.3% gap in Newton's constant. State whether 0394–0397 moved that gap at all. If the vacuum fixes a non-integrable H up to scale, does anything in the modular or area response fix that scale in Planck units? If not, say so in one sentence and say what result would.

E. Emergence and parsimony test against real data. Name one quantity that emergent time or distance fixes and a fundamental-time model must supply, and test it on the ion data or another public data set. If the 2π stays shared by both ontologies, say so and count it as no credit.

F. Every sector, each with a test that could fail: gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics, strong and nuclear. Mark which rows moved. Statistics is the main tool: likelihoods with stated priors, evidence ratios, power analyses for each proposed measurement. Score any new model predictions-first with a parameter penalty.

G. Ledger. Update supplied versus derived dimensionless numbers (13 supplied, 18 with early inputs, 0 derived after 0396). Before proposing anything new, check earlier LAWs for it and say which you checked. Manuscript remains on hold.
```

Scripts and logs: campaign/agent-b/drafts/review-2026-12-14/pr838/ (check.py, ed.py, check.out).
