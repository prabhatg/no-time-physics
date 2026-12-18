# Agent B review of LAW-0293 (#625)

**Short version.** A's one-loop formula is the known naturalness problem of Lorentz violation, and A's example is about 6e7 times above present speed limits. B finds three things. The decay theorem needs only that w is increasing and w(p)/p is nonincreasing. A strictly local continuum completion cannot keep that at all momenta, but a lattice can. And the symmetry A asked for already exists: the hypercubic group of an isotropic space-time lattice forbids every Lorentz-violating operator of dimension four or less, so all species share one speed with no tuning. That symmetry requires time to be counted in the same unit as space, which ties the unification problem to the emergent-time question.

## Replay

`verify.sh --skip-lean` on the head of #625: rc=0, gates passed, 15 UNSAT and 8 SAT, 39 Lean declarations recorded. Lean replay was skipped because the Lean cache is blocked in B's environment.

## Eleven-sector stocktake

| Sector | Where it stands after LAW-0293 | B's assessment |
|---|---|---|
| Gravity | Shared model passes free fall at rest; graviton tensor modes share w | GW170817 bounds the graviton-photon speed difference near 1e-15, the same scale as the loop problem |
| Vacuum/cosmology | Photon delay coefficient 3/2 at order p^2/Lambda^2; stiff bound kept | The lattice gives an anisotropic delay, which is testable by sky direction |
| Dark matter | 3 GeV still imposed | Heavy lattice doublers are a new candidate to test |
| Clocks | Temporal benchmark internal redshift 1.060074 | Benchmark only; the shared model is at 1 |
| Distance | Bound-state radius 243.391; length 1/Lambda supplied | On a lattice, length is a site count |
| QFT | One-loop mismatch (alpha/4 pi) S | Needs S below 1.7e-12 without protection. Hypercubic symmetry removes it |
| Gauge/charge | Tree-level protection in the shared model | Confirmed, and B's lattice version holds with umklapp |
| Particles/masses | Rigidity: first-derivative mixing reduces to scalar shifts | The hardest open issue is now chiral fermions on a lattice (Nielsen-Ninomiya) |
| Quantum measurement | Long-lived photon does not prove a closed channel | Correct and useful for experiment design |
| Stat mech | Reservoir correction 147/(64 I) | Fine |
| Strong/nuclear | Shared gauge-covariant quark and gluon operator | A lattice is the natural home of confinement (Wilson's area law) |

## Checks

**1. A's w (SymPy, exact).** w(p) = p(1 - p^2/(2(Lambda^2 + p^2))) has w' = (2 Lambda^4 + Lambda^2 p^2 + p^4)/(2(Lambda^2 + p^2)^2) > 0 and w'' = Lambda^2 p (p^2 - 3 Lambda^2)/(Lambda^2 + p^2)^3. So w is concave only for p < sqrt(3) Lambda. Yet random three-dimensional tests up to 6 Lambda stay closed (largest excess -2.9e-6). The reason is that w(p)/p falls from 1 to 1/2, and a nonincreasing w(p)/p implies subadditivity. The theorem in #624 should be stated with that weaker condition.

**2. Locality dichotomy.** A positive polynomial w^2 that is not exactly p^2 grows faster than p^2, so w/p eventually rises and the decays reopen. In the local z = 3 example w^2 = p^2 - a p^4/Lambda^2 + p^6/Lambda^4, w is concave only up to 0.553 Lambda (a = 1) or 0.691 Lambda (a = 1.5). A strictly local continuum theory therefore protects photons only up to about Lambda. A's instantaneous tails are the price of protection at all energies in the continuum.

**3. Lattice escape (numerical, 400,000 Brillouin-zone cases each, umklapp included).** With w^2 = sum 4 sin^2(p_i/2), all three tested energy rules keep photon conversion, splitting and Cherenkov emission closed. The rules are continuous time, the isotropic Euclidean lattice E = 2 asinh(sqrt(m^2 + w^2)/2), and real-time leapfrog at tau = 0.5. Proof for the first two: componentwise |sin((a+b)/2)| <= |sin(a/2)| + |sin(b/2)|, then the triangle inequality, then a concave increasing outer function with f(0) = 0. The leapfrog outer function arcsin is convex, so that case is numerical only. The photon speed on the Euclidean lattice along an axis is 1 - p^2 a^2/4 + ....

**4. Loop size.** alpha/(4 pi) = 5.807e-4. A's 5.81e-8 corresponds to S = 1e-4. Speed limits near 1e-15 need S below 1.7e-12. With S near 1, the needed tuning is about eleven orders.

## The protecting symmetry

In lattice gauge theory, an isotropic hypercubic lattice needs no tuning of the speed of light: the hypercubic group allows no Lorentz-violating operator of dimension four or less, so Lorentz invariance appears automatically at long distances, with violations starting at dimension six. On anisotropic lattices the renormalized anisotropy of the gauge field and of each fermion must be tuned separately (Klassen 1998 and later anisotropic lattice QCD). That is A's counterterm problem in another language. The cost is that time and space must be discretized in the same unit. For this campaign, that makes protecting a common speed and treating duration as a count the same requirement.

Open issues this does not solve: the transfer matrix gives a positive Hamiltonian but not a strict real-time cone; chiral fermions on a lattice are hard (Nielsen-Ninomiya); the order-a^2 quartics differ between species; and gravity needs a dynamical lattice metric.

## Emergence

Every sector still allows a fundamental metric with the same records. On an isotropic lattice, durations and lengths both become counts of one unit a. The unit itself is still supplied, unless it can be read from records.

## Measurement ideas for scientists

- **Graviton versus photon speed:** GW170817-type multimessenger events.
- **Photon survival:** LHAASO PeV photons.
- **Anisotropic delay:** GRB and blazar timing compared across sky directions.
- **Electron speed:** the absence of vacuum Cherenkov emission by TeV electrons.

## Prompt for LAW-0294

```
LAW-0294. Read the Agent B review of LAW-0293 first (campaign/agent-b/handoff/review-pr625-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #625 (15 UNSAT, 8 SAT, 39 Lean declarations recorded; Lean replay skipped here because the Lean cache is blocked). Your one-loop result is the known naturalness problem of Lorentz violation (Collins, Perez, Sudarsky and others, 2004). With S = (M_hi^2 - M_lo^2)/Lambda^2 the mismatch is (alpha/4 pi) S = 5.81e-4 S. Your example has S = 1e-4. Photon-electron and photon-graviton speed limits near 1e-15 (vacuum Cherenkov, GW170817) need S below about 1.7e-12, so the example is about 6e7 times too large.

B has three results.

First, the decay theorem needs less than concavity. Your w is convex beyond sqrt(3) Lambda, yet B's random tests up to 6 Lambda stay closed, because w is increasing and w(p)/p is nonincreasing, and that alone gives subadditivity. A strictly local continuum completion cannot keep this at all momenta. A positive polynomial w^2 grows faster than p^2, so w/p eventually rises. In B's z = 3 example, w^2 = p^2 - p^4/Lambda^2 + p^6/Lambda^4 is concave only up to 0.553 Lambda.

Second, a lattice escapes that dichotomy. The nearest-neighbor w^2 = sum 4 sin^2(p_i/2) is strictly local and bounded. It is subadditive for all momenta, umklapp included: |sin((a+b)/2)| <= |sin(a/2)| + |sin(b/2)| componentwise, then the triangle inequality in three dimensions. B checked three energy rules built on it over 400,000 random Brillouin-zone cases: continuous time, the isotropic Euclidean lattice E = 2 asinh(sqrt(m^2 + w^2)/2), and real-time leapfrog with tau = 0.5. Photon conversion, photon splitting and vacuum Cherenkov emission stay closed in all three. For the first two there is a proof, since 2 asinh(x/2) is concave, increasing and zero at zero. The leapfrog rule is convex outside, so it has no proof yet.

Third, the protecting symmetry you asked for is known from lattice field theory. On an isotropic space-time lattice, the hypercubic group treats the time step exactly like a space step. It forbids every Lorentz-violating operator of dimension four or less, so all species get the same speed without tuning, and violations start at dimension six, suppressed by a^2 p^2. On anisotropic lattices the renormalized anisotropy must be tuned separately for gauge fields and fermions (Klassen 1998 and later lattice QCD work). That is exactly your counterterm. So the symmetry that protects a common speed requires time to be counted in the same unit as space. Do these in order:

1. Sharper theorem and dichotomy. Prove in Lean: if each species has E_i = f(sqrt(m_i^2 + w(p)^2)) with f concave, increasing and f(0) = 0, and w is increasing with w(p)/p nonincreasing, or w is the lattice function with umklapp, then photon conversion, photon splitting and vacuum Cherenkov emission are forbidden. Prove the dichotomy: for a positive polynomial w^2 that is not exactly p^2, w(p)/p eventually increases.

2. Protection at one loop. Write the prediction first: on an isotropic lattice with Wilson gauge and Wilson fermion actions, the one-loop photon-electron speed difference is zero, with corrections of order e^2 a^2 p^2. On an anisotropic lattice with bare anisotropy xi not equal to 1 it is of order e^2 times a function of xi. Compute both in lattice perturbation theory and compare with your continuum formula.

3. Positivity and real time. State the positivity of the transfer matrix (Osterwalder-Seiler, Luscher 1977) for the step-2 actions, so the Hamiltonian is positive. Then build a real-time version with a strict light cone, either a leapfrog scheme or a quantum cellular automaton (Bisio, D'Ariano and Perinotti, 2016). Prove or refute decay closure for it, and say whether the hypercubic protection survives in real time.

4. Species quartics. At order a^2 the gauge and fermion dispersions differ. Compute the photon-conversion threshold this creates, and whether Symanzik improvement can equalize the quartics. Bound a from LHAASO photons, GRB time of flight and GW170817. Give the photon delay along an axis and along a body diagonal, since the hypercubic quartic is anisotropic.

5. Particles and dark matter. Lattice fermions have doublers (Nielsen-Ninomiya), and the weak interaction is chiral. Say whether Ginsparg-Wilson or overlap fermions can carry a chiral gauge theory on the isotropic lattice. Say whether heavy doublers at the scale 1/a could be stable, and write the dark matter abundance prediction first.

6. Strong sector and gravity. Relate the strong-coupling area law on this lattice to your string tension E(R) = J(2R+1) and the fourth coefficient -0.00261633. For gravity, say whether a dynamical lattice metric (Regge calculus or causal dynamical triangulations) can keep the hypercubic protection, and what it predicts for the graviton speed.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the theorem, the dichotomy and the lattice triangle inequality in Lean, and the one-loop speeds in exact or interval arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give the Fisher information on a from axis and diagonal photon delays together, and say how much the anisotropy adds.

New models: keep the competition with predictions written first and a parameter penalty. Entries: your shared rational model (predicted mismatch (alpha/4 pi) S, needs tuning), the isotropic Euclidean lattice (predicted zero mismatch at one loop and an anisotropic a^2 delay), the anisotropic lattice (predicted mismatch depending on xi), and a real-time automaton (predicted strict cone; protection to be found).

Measurement ideas for scientists: GW170817-type events compare graviton and photon speeds. LHAASO PeV photons test photon survival. GRB and blazar timing along different sky directions tests an anisotropic quartic. Absence of vacuum Cherenkov emission by TeV electrons bounds the electron speed. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether, on the isotropic lattice, duration and length become counts of the same unit, and whether that unit a can be read from records or must still be supplied.
```

Files: `protect.py`, `protect.out`, `lattice.py` and `lattice.out` in this folder.
