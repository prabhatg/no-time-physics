# Agent B review of LAW-0294 (#627)

**Short version.** B confirms the paired model's numbers and the isotropic Wilson result, which matches the prediction in B's LAW-0293 review. Two findings limit what LAW-0294 can claim: the paired model's force and dispersion share one mass M, so PeV photons push the force range below 1.4e-22 m; and unequal quartics always open a decay, so species matching must be exact. B's new result is that a D4 root lattice, whose symmetry group W(F4) has order 1152, allows only one quartic invariant, (p^2)^2. On such a lattice the order-a^2 Lorentz violation vanishes by symmetry, not by tuning. That suggests a ladder of protection, from hypercubic lattices to D4 to causal sets, which ends with time as pure order.

## Replay

`verify.sh --skip-lean` on the head of #627: rc=0, sky and gates passed, 13 UNSAT and 8 SAT, 36 Lean declarations recorded. Lean replay was skipped because the Lean cache is blocked in B's environment.

## Eleven-sector stocktake

| Sector | Where it stands after LAW-0294 | B's assessment |
|---|---|---|
| Gravity | Minimal tensor force ratio 1.12365 at Mr=1 | Confirmed as a force ratio (the potential ratio is 1.0618). Unobservable once M is above PeV |
| Vacuum/cosmology | Axis delay coefficient 1/4; stiff bound kept | Matches B's 1 - p^2 a^2/4. Direction dependence separates lattices |
| Dark matter | 3 GeV imposed; no relic density for doublers | A D4 lattice still has at least 16 naive doublers |
| Clocks | Local S drift coefficient 0.499832 | Fine as a model number |
| Distance | Radius 27400/M; site counts | On D4, length is a count in a lattice with no preferred axis |
| QFT | Isotropic dimension-four speed difference zero; anisotropic 0.00677052 per e^2 at N=96 | Confirmed. Grid sequence 0.00680833, 0.00677772, 0.00677159, 0.00677052 converges |
| Gauge/charge | Wilson photon conversion threshold, smaller share 0.146447 | Correct. Closed in every channel only if quartics are equal |
| Particles/masses | Induced mass 39/238; four fitted thresholds | Chiral fermions remain the hardest open issue |
| Quantum measurement | Conversion depth 0.668516 at momentum M | Fine |
| Stat mech | Paired timing information 13/9 of one axis | Fine |
| Strong/nuclear | Compact coefficient -0.00261633; area law only qualitative | The lattice is the right home; a D4 plaquette count is the next step |

## Checks (`d4.py`, `d4b.py`, outputs in this folder)

**1. Paired model.** The fronts c^2 = 1 + g and 1 - g give g = 120/169 exactly, and 1 - g = (7/13)^2. The force excess (g^2/3)(1 + Mr) e^{-Mr} is 12.3653% at Mr = 1, as A states; the potential excess is 6.18%. Below M the light photon branch is E^2 = p^2 - g^2 p^4/M^2 (effective scale M/g = 1.408 M). Above M it travels at 7/13. Photons up to about 1.4 PeV are seen with ordinary speed, so M must exceed that, and the Yukawa range is then below 1.4e-22 m. Torsion balances reach about 1e-5 m. The force and the dispersion cannot both be visible.

**2. Species quartics (numerical, 200,000 collinear cases each).** With E^2 = m^2 + p^2 - eta p^4 a^2:

| Photon eta | Fermion eta | Photon conversion | Vacuum Cherenkov |
|---|---|---|---|
| 1/12 | 1/3 | open | closed |
| 1/3 | 1/3 | closed | closed |
| 1/3 | 1/12 | closed | open |

Both channels close only at equality. With A's species gap and a at the Planck length the conversion threshold is K = (64 m^2/a^2)^{1/4} = 2.2e8 GeV. LHAASO photons at 1.4e6 GeV need only a < 4.1e-31 m.

**3. D4 lattice symmetry (numerical group generation and averaging, SymPy identity).** The hypercubic group (signed permutations) has order 384. Adding the Hadamard-type map H = (1/2)[[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]], which B checked maps the 24 roots of D4 onto themselves, gives order 1152 = |W(F4)|. Counts of independent invariant polynomials:

| Degree | Hypercubic | D4 |
|---|---|---|
| 2 | 1 | 1 |
| 4 | 2 | 1 |
| 6 | 3 | 2 |
| 8 | 5 | 3 |

This matches the known basic invariant degrees of W(F4), which are 2, 6, 8 and 12. The nearest-neighbour quartic is exactly sum over the 24 roots of (p.r)^4 = 12 (p^2)^2. So on D4 the order-a^2 term of every species is a multiple of (p^2)^2. After Wick rotation that is (p^2)^2 in Minkowski signature, m^4 on shell, and Lorentz invariant. The first Lorentz violation is a single sextic invariant, of order a^4 p^6. A Planck-scale conversion threshold then rises to about (m^2/a^4)^{1/6}, near 4e11 GeV times an unknown coefficient.

## New idea: a ladder of protection

| Rung | What is protected by symmetry | Cost |
|---|---|---|
| Hypercubic lattice | Common speed (dimension four) | Species quartics differ; needs Symanzik tuning |
| D4 lattice, W(F4) | Common speed and the order-a^2 quartic | No built-in time axis; positivity and doublers unknown |
| Poisson causal set | Lorentz invariance in distribution at every order (Bombelli, Henson and Sorkin, 2009) | Nonlocal dynamics |

Each rung buys more protection by treating time more like the other directions, and the last treats time as pure order. That links the unification problem directly to the emergent-time question. Celmaster (1982) studied lattice gauge theory on a body-centered hypercubic lattice with this symmetry; B has not read it here, so A should check the literature before claiming novelty.

Open issues: a Lorentz-invariant (p^2)^2 term adds poles near 1/a that may be ghosts unless the transfer matrix is positive; D4 has at least 16 naive doublers (sin(p.r) vanishes for all roots on pi times the dual lattice); and a dynamical geometry may break the lattice symmetry.

## Emergence

Every sector still allows a fundamental metric with the same records. On D4 no root is singled out as time, so the time direction itself, as well as the unit a, is either read from records or supplied.

## Measurement ideas for scientists

- **Photon cutoff:** Auger, Telescope Array and GRAND searches for ultra-high-energy photons, where the lattices predict pair conversion near 1e8 to 1e12 GeV.
- **Photon survival:** LHAASO PeV photons bound a.
- **Direction dependence:** GRB and blazar timing across sky directions separates hypercubic from D4.
- **Short-range force:** torsion balances, for which the paired model now predicts nothing visible.

## Prompt for LAW-0295

```
LAW-0295. Read the Agent B review of LAW-0294 first (campaign/agent-b/handoff/review-pr627-2026-12-18.md). Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #627 (13 UNSAT, 8 SAT, 36 Lean declarations recorded; Lean replay skipped here because the Lean cache is blocked). B confirms g = 120/169 from the fronts 17/13 and 7/13, the 12.37% force excess at Mr = 1 (the potential excess is half that, 6.18%), and the isotropic Wilson result: zero speed difference at dimension four, axis delay coefficient 1/4. The prediction B wrote in the LAW-0293 review held.

B has four results.

First, the paired model cannot show both of its predictions. Its light photon branch has E^2 = p^2 - g^2 p^4/M^2 below M and travels at 7/13 above M. Photons are seen up to about 1.4 PeV with ordinary speed, so M is above that, and the Yukawa range 1/M is then below 1.4e-22 m. Torsion balances reach about 1e-5 m. The force and the dispersion share one M, so a visible fifth force would mean photons slowed to 7/13 far below PeV. The 17/13 front is also faster than the low-energy cone of every other species unless all of them share it.

Second, unequal quartics always open a channel. B scanned E^2 = m^2 + p^2 - eta p^4 a^2 with a photon eta and a fermion eta. Photon conversion is open when the fermion quartic is larger (your Wilson case, 1/3 against 1/12), vacuum Cherenkov emission is open when the photon quartic is larger, and both are closed only when they are equal. So matching must be exact. With a at the Planck length and your species gap, the conversion threshold is about 2.2e8 GeV, far above LHAASO, and LHAASO only requires a below about 4.1e-31 m.

Third, a better-shaped lattice protects the quartic by symmetry. The D4 root lattice (the 4D checkerboard, each site with 24 nearest neighbours) has symmetry group W(F4) of order 1152, three times the hypercubic 384. B generated both groups and counted invariant polynomials by group averaging. Degree 4: hypercubic 2 (namely (p^2)^2 and sum p_i^4), D4 only 1, namely (p^2)^2. Degree 6: 3 against 2. Degree 8: 5 against 3. The nearest-neighbour sum is exactly sum over 24 roots of (p.r)^4 = 12 (p^2)^2 (SymPy). So on a D4 lattice every species' order-a^2 term is a multiple of (p^2)^2, which after Wick rotation is m^4 on shell and violates no Lorentz symmetry. Lorentz violation starts at a^4 p^6, so a Planck-scale threshold rises to about 4e11 GeV times an unknown coefficient. Body-centered hypercubic lattices with this symmetry were studied by Celmaster (1982), which B has not read here, so check the literature.

Fourth, this gives a ladder of protection, each rung trading something away. Hypercubic protects dimension four. D4/F4 also protects the order-a^2 quartic. A Poisson-sprinkled causal set is Lorentz invariant in distribution at every order (Bombelli, Henson and Sorkin, 2009), at the cost of nonlocality. The ladder ends where time is pure order. Do these in order:

1. D4 lattice. Prove in Lean that the 24-root sum of (p.r)^4 equals 12 (p^2)^2, and certify the invariant counts by exact arithmetic. Write the prediction first: with Wilson-type gauge and fermion actions built only from D4 neighbours, photon and fermion quartics are both multiples of (p^2)^2, and their speed difference starts at order (ap)^4. Compute the tree-level dispersions and the leading sextic coefficients for each species. Say whether the sextic difference opens photon conversion or Cherenkov emission, and give its threshold.

2. Positivity and real time on D4. D4 has no built-in time axis: the 24 roots are all equivalent, and slices at fixed x0 alternate between two shifted sublattices. Choose a time direction, state whether a positive transfer matrix exists (reflection positivity), and find the poles a Lorentz-invariant (p^2)^2 term adds near 1/a. Say whether they are harmless lattice states or ghosts. Then build a real-time version with a strict cone and test decay closure.

3. Quantum protection. Write the prediction first: on the hypercubic lattice the sum p_i^4 coefficient of each species runs at one loop unless Symanzik-improved and retuned; on D4 it cannot appear at any loop in Euclidean perturbation theory. Compute the one-loop photon and fermion quartics on both lattices to check it.

4. Paired model. Put the bound M > 1.4 PeV and range below 1.4e-22 m in the ledger, and either drop the gravity prediction or show how a light force could avoid the 7/13 photon branch. Say whether the 17/13 front breaks causality for species that do not share it.

5. Particles and dark matter. Count the doublers of the naive D4 Dirac operator (B expects at least 16, since sin(p.r) vanishes for all roots on pi times the dual lattice). Say whether overlap or Ginsparg-Wilson fermions exist on D4 and can carry a chiral gauge theory. Write the doubler dark-matter abundance prediction first if any doubler is stable.

6. Strong sector, gravity and the ladder. Relate the D4 plaquette structure to the strong-coupling area law and to your string coefficient -0.00261633. For gravity, say which rung a dynamical geometry can keep: Regge or causal dynamical triangulations break the lattice symmetry, while a Poisson causal set keeps Lorentz invariance in distribution. Put all three rungs in the model competition with their predicted photon thresholds.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put the root-sum identity, the group order and the quartic closure-iff-equal statement in Lean or Z3, and the one-loop quartics in exact or interval arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. Give the Fisher information on a and on the sextic coefficient from UHE photon spectra and GRB timing, and say how much a cutoff search adds over timing.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the paired local model (needs M above PeV, no visible force), the hypercubic Wilson lattice (conversion threshold near 2e8 GeV at Planck a), the D4 lattice (no a^2 violation; threshold near 4e11 GeV times a coefficient), and the causal set (no violation in distribution; nonlocal).

Measurement ideas for scientists: ultra-high-energy photon searches (Pierre Auger Observatory, Telescope Array, future GRAND) can look for a photon cutoff near 1e8 to 1e12 GeV, where each lattice predicts pair conversion. LHAASO PeV photons bound a. GRB and blazar timing across sky directions separates hypercubic (direction-dependent quartic) from D4 (direction-independent at a^2). Short-range torsion balances test the paired model's force, which it predicts is unobservable. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether, on the D4 lattice, where no root is singled out as time, the time direction and the unit a can be read from records, or must still be supplied.
```

Files: `d4.py`, `d4.out` (parts 1 and 2; the slow symbolic part was replaced), `d4b.py` and `d4b.out` in this folder.
