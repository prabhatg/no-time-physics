# What elastic scattering changes

B #583 identified a real omission. **Number and energy conservation permit the entire pair of endpoint spectra with less than 44% gross energy in either direction.** This is a kinematic optimum in the closure of controlled collision sequences. No dynamics or rate fit is asserted.

[Design](design.md) · [Arb and numerical witness](transport.py) · [Results](transport.log) · [Z3 and symbolic controls](check.py) · [Controls](check.log). Run `bash replay.sh`. Input copies come from [LAW-0271](../../LAW-0271/inverse/inputs). Use its on-shell, zero-mode and density conventions. Each slice has unit energy. Measure momenta in m and number densities in ρ/m. Keep only σ↔aa, σσ↔aa and aa↔aa. No free redshift, sources, work or independent redistribution of massive particles between collisions.

| Fine 640→4800 | Min forward | Min reverse | Net elastic soft gain required at minimum, q=.20 |
|---|---:|---:|---:|
| Literal printed momenta | .40859132 | .43937609 | ≥.58833868 |
| Common initial grid | .26652690 | .29731167 | ≥.65050305 |

The second treatment is a sensitivity test added after finding that shell momenta drift by up to .000000969. It retains final shell energy fractions but uses the initial momenta for both count assignments. At literal infinite resolution only the zero mode overlaps. Treating small drift as wholesale removal makes the first bound unusually brittle. The distinction matters much more than arithmetic errors. The records are numerical. The [log](transport.log) includes both shorter windows as well.

## Proof and population construction

Write D,I for decay and inverse, P,B for forward and reverse pair conversion. As in [the previous calculation](../../LAW-0271/transfer.md), the drop W of twice radial plus angular count is 2(P−B). Let Lₑ be the positive part of initial minus final radial number at each distinct energy e, L its sum and K=Σ(e−1)Lₑ. Every one of these losses requires a forward consumption. Gross forward energy therefore equals

    F = D + 2P + K + R ≥ max(W,L) + K,

with R≥0 kinetic energy consumed beyond mandatory losses. Reverse energy is F plus the radial energy increase. Keep all overlap untouched. Set B=0, P=W/2.

* For L≥W, decay the fraction (L−W)/L of every loss shell and annihilate the rest in equal-energy opposite pairs.
* For W>L, first use elastic collisions to set aside 2Q angular quanta at energy 1/2 with Q=W−L. Give the remainder its positive mean energy. Inverse decay these pairs into Q resting σ. Annihilate those and the mandatory losses in opposite pairs within each energy.

Each annihilation emits two angular quanta of energy e. A decay can emit two of energy e/2 with opening cosine 1−2/e². To reconstruct radial deficits use this latter assignment backwards. The available angular spectrum and target angular spectrum augmented by these precursors have identical total energy and count by the two budgets. Reshuffle elastically before inverse decays. Thus R=0 and the lower bound is sharp. Every chemical angular input and output here is at least 1/2, so elastic transport accounts for all four measured soft changes. Rotate ensembles uniformly to retain isotropy.

### Why elastic reshuffling works

Transform each positive spectrum to its mean μ, then reverse the target transformation. Match below-mean deficits with above-mean surpluses in equal amounts z of energy, splitting populations. A matched pair has masses z/u and z/v at μ−u and μ+v. For u≥v, let each low particle absorb v from a high particle, which reaches μ. Repeat floor(u/v) times with fresh high particles. Remaining gaps are u mod v and v. Exchange roles for the opposite inequality. This Euclidean algorithm either terminates or drives both gaps to zero. Each collision settles at least one particle at μ, so integrated elastic event count per leg is bounded by its population. The limit is weak convergence. Decimal replay truncates residual energy errors below 10⁻⁵⁵ per leg. Arb independently checks aggregate arithmetic.

For any such positive a+b→c+d in [α,β], choose invariant s=min(1/2,2α²). Both opening cosines 1−s/(2ab) and 1−s/(2cd) lie strictly between −1 and 1. Align the total momenta, which have equal length. The [same potential](../../LAW-0271/inverse/pair.py) gives elastic tree amplitude Σ x²/(1−x) over s,t,u in m²/f² units. It is positive here, away from the radial pole, and zero in the collinear limit. Pair conversion at right angles in the center of mass gives −7−9/(s−1)+4/(s−2)<0 for s≥4.

## Falsifiers and limits

Let X be net soft gain through elastic collisions, S total soft gain and c=q+1/(4q). LAW-0271 still gives F≥W+c(S−X). At .20 this requires X≥.13354763 on literal inputs to keep both flows ≤1. Each elastic event contributes at most one net soft particle by energy conservation. At the minimum R=0. Each soft-producing pair needs total energy ≥q+1/q, hence one radial with e≥(q+1/q)/2. If H counts mandatory losses that high, then S−X≤D+H at the minimum. On the fixed grid H=D=0 for both .20 and .25. Away from the minimum at .20, additional hard parents cost ≥1.6 each from R, so S−X≤D+H+R/1.6.

These statements require channel-resolved flux. Simultaneous hard occupancy alone does not identify a paired reaction. Over Δ(mt)=4160 even the literal unit-budget test requires mean elastic event density per mt above .0000321, and net pair conversion above .0000263. The [empty-final-state threshold estimate](../../LAW-0271/inverse/pair.log) is tiny. Stimulated forward and inverse terms, correlations, finite angular acceptance, phase coherence and lattice dispersion remain unmodeled. Choosing collision directions and ordering at will can violate detailed balance. Neither a finite-time solution nor physical equilibration follows. Durations and lengths here still use supplied mass and box scales. A fundamental metric with identical records survives.
