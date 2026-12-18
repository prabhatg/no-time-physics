# LAW-0300 · Can the mirror be separated from the light spectrum?

**The lowest energy gap cannot answer that question, even in a neutral channel.** The light particles themselves produce arbitrarily cheap neutral excitations. A weighted measurement at the unwanted momentum corners can separate the two possibilities. In a separate local Spin(10) system we obtain a gap bound independent of size. Combining these two results in a single chiral theory remains open.

## Parameter ledger

Keep the campaign's U reference, E prior and optional A branch. Retain four historical fitted thresholds at cost 8. The unprotected 3 GeV state stays outside the baseline. Use 2p − 2Δlog L for p extra fitted continuous inputs at common likelihood. No second penalty on integrated evidences. Choice of kinetics, field content, topology and the branches below are additional assumptions. The manuscript remains on hold.

| Candidate | Incremental cost or evidence relative to constant Λ | Decision |
|---|---|---|
| Original determinant | +2 if g/t fitted | Strict finite uniqueness, first excitation switches character. Accidental order-32 symmetry remains |
| Mixed quartet | +2 if angle fitted | First-order projection improved. No bulk certificate |
| Local Spin(10) squares | +2 if hopping ratio fitted | Uniform lower bound for isolated boundary with hopping, placement in slab unresolved |
| 3-4-5-0 Wilson strip | +2 shared coupling | Fails the unique-ground forecast at L=2,3 |
| Gauged X | +4 for v and g | Hot conditional window. +2 each for any fitted reheat, mixing or network parameter |
| Constant Λ | 1 | Reference with same early calibration |
| Poisson, unit action | 1.497 × 10⁻⁶ | Disfavored under imposed conversion |
| Independent activity f | 1.884 × 10⁻⁵ uniform, .1943 log | One integrated parameter. Depends strongly on prior and detector |
| Regular D4 translation | < 4 × 10⁻³¹ for a sharp flat cone proxy | Does not guarantee quiet fluctuations |
| Compensating link currents | No fitted strength | Different covariance and no derived Einstein source. No likelihood assigned |

## Evidence and scope

![First excitation bounds for two, four and eight sites](levels.svg)

1. [Exact finite bounds](boxes.md) and [positive transfer](positive.md). At g/t=1 the first gap falls from at least 3.7586 × 10⁻⁵ on two sites to at most 5.536 × 10⁻¹⁰ on eight. The first level changes from charged to neutral. These are inequalities for the full finite calculation, including higher-order remainders. The V⁻¹⁵ law describes a matrix element only. The [finite slab argument](cylinder.md) and [explicit positive bound](gramian.md) extend uniqueness to all finite periodic sizes and depths at positive coupling, after removing exact free factors.
2. [Spectral test](spectra.md). The combined gap must vanish for large L. Even a particle-hole-odd singlet of zero momentum can be made from light modes. At depth one the low inverse second moment of the mirror B spectral weight equals the unwanted low A weight divided by squared Wilson mixing at each nonzero corner. Test this quantity before claiming that the mirror has disappeared.
3. [Local comparator](local.md). A Spin(10) invariant four-fermion system has atomic gap 9g and a size-independent lower gap 7.65g for degree at most six and hopping at most g/1024. This proof uses the product ground state of a separate boundary. [Local chiral strip](edge.md) calculations find four tied charged sectors at two and three sites. At four sites a charged sector is lower than the neutral sector tested.
4. [Gauge projection](gauge.md). With a parity gauge field the matched neutral probe has strength at least .99847 in the specified window. A bare probe can fall below .000031 at identical energies. An independent electric perturbation adds 3h²L to an infinite-temperature second moment. A full chiral gauge dynamics is missing.
5. [Count competition](joint.md). Thinning changes the rms by the square root of the active fraction. A flat translated D4 cone can be noisier than Poisson. [Compensation](count.md) instead predicts anticorrelations in a specified frame. [Calibration and X](signals.md) describe two blocked transfers. Counting all events can lose the feedback signal, and the X reaction rate does not determine the string background.

## Eleven-sector audit

The records in this calculation permit a fundamental metric with the same joint statistics in every sector. There is no derivation of an absolute clock or ruler.

| Sector | Change | Duration input | Length input | Metric allowed |
|---|---|---|---|---|
| Gravity | Varying the action fraction need not preserve G | FLRW slicing | imposed G and cell volume | yes |
| Vacuum and cosmology | Window, thinning and compensation separated | counts plus prescribed expansion | external early rulers | yes |
| Dark matter | No stable cold candidate derived | no lifetime inferred | supplied cosmology | yes |
| Clocks | 60 ppm conditional gain target | synthetic counter and proper-time calibration | redshift geometry | yes |
| Distance | 30 ppm conditional gain target | expansion history | angular readings and calibrated ruler | yes |
| QFT | All-size finite uniqueness and a vanishing combined gap | Hamiltonian | specified lattice | yes |
| Gauge and charge | Gauge-projected probe and X resonance | hopping or thermal rates | imposed paths and breaking scale | yes |
| Particles and masses | First line switches charge. Conditional extra radiation .14055 | spectral ratios and thermal history | external energy units | yes |
| Quantum measurement | Bare and matched responses differ | spectral records plus evolution | supplied probe paths | yes |
| Statistical mechanics | Uniform stability on a separate graph | transfer parameter | graph adjacency and degree | yes |
| Strong and nuclear | No color confinement result. Ordinary neutrinoless double beta forbidden in exact branch | no decay clock predicted | no string scale derived for color | yes |

## Reproduction and review

[Parent #637](https://github.com/prabhatg/no-time-physics/pull/637) at 6be31662 and [Agent B #638](https://github.com/prabhatg/no-time-physics/pull/638) anchor this checkpoint. [Initial forecast](forecast.md), [positive](positive-plan.md), [splitting](split-plan.md), [gauge](gauge-plan.md), [compensation](count-plan.md), [local](yuk-plan.md), [strip](edge-plan.md), [propagation](joint-plan.md), [window](window-plan.md), [calibration](calibration-plan.md) and [exploratory extensions](extension-plan.md) preserve the sequence. The first protocol preceded #638. Its requested refinements were registered in the previous session. This continuation recovered the partial work and added the exploratory checks.

Independent internal reviewers challenged the unrestricted Fock norm, compared the ordered Ising rival, derived the composite contamination, and checked the oscillator and counting calculations. The counter review produced the failed all-event transfer and corrected the D4 density convention. The ordered chain in [LAW-0299](../LAW-0299/volume.md) exemplifies finite uniqueness with exponentially closing splitting. No external replication of this checkpoint is claimed. The initial Z3 ordering test failed with independent intervals. The shared-energy correction and SAT rival are retained. The small ED degeneracies and the larger two-sector calculation are numerical.

Run **bash verify.sh** from a fresh extraction using Python 3.12.16, [requirements](requirements.txt), Z3 4.15.4, Lean 4.19.0 and MATHLIB_ROOT pointing at a built Mathlib 4.19.0. The optional --skip-lean validates recorded declarations only. The larger strip calculation takes several minutes. [25 Lean theorems](Volume.lean) check scaling, transfer, spectral and representation inequalities, charges and normalization. [15 UNSAT and 8 SAT](gates.log) test scalar implications and countermodels. The operator proofs, including finite uniqueness and hopping stability, are analytical. Rational and Arb scripts certify specified numerical inequalities. The scores, thermal crossings and detector designs are numerical. No new observations were acquired.

[Parent replay](parent.log) uses **bash parent.sh /path/to/extracted/LAW-0299** with the original trusted archive. The [comparator](compare.py) admits one last printed place up to the reported standard error for estimates with an se field, in addition to the inherited relative 2 × 10⁻⁵ or absolute 10⁻¹² numerical tolerance. B's last-place change passes and twice that change fails. The strip tolerates absolute 2 × 10⁻⁶. Text structure, integer fields and exact logs are checked separately. No prior archive is modified.

**LAW-0301.** Test the local Spin(10) interaction in the actual slab at fixed hopping. Bound the low inverse spectral moment at each wrong corner as both size and depth change. Seek a locally gauge-invariant analog. Distinguish active from total events through an independent calibration before fitting a response. Preserve all eleven sectors, separate time and distance, and leave the manuscript on hold.
