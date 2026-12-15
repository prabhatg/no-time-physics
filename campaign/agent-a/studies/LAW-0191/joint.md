# One set of events, ten tests

Use the four replicate-zero 3+1 spin histories, with 128, 256, 512 and 1024 events. The [witnesses](weyl/joint.log) and [independent checker](weyl/jointcheck.py) replay the same interval on each order for all ten gates. The [other comparisons](README.md) on the face lattice and with an effective atom are separate. The open determinant already fails a necessary condition, so several entries here are impossibility tests or instrument controls. None adds the missing microscopic dynamics.

## One closed path and a missing loop

Pick the first interval i≺j with exactly two incomparable internal events a,b. Use the two saturated paths as an interferometer. The phase on each cover is 13/20 times its oriented t,x area product on the rounded embedding. Use the same saturated-path average as in [the layered matrix](lorentz/README.md). Inspect an imposed unitary calibration with relative phase z=(3+4i)/5 separately from the actual background. The [Lean support proof](lorentz/Causal.lean) applies also at 1024. Changing any strict-past entry by any source keeps the open determinant fixed. For two flavors with normalized diagonal one, a point mixing still gives the local factor 1−|s|².

For a gravity control change the diagonal of each flavor to 1+ε(f+ξΔf), where Δ is the undirected cover-graph Laplacian. The lapse f is a unit perturbation at i. The second variation of the two-flavor log determinant is −2Σ(f+ξΔf)². For constant f every ξ agrees. For the point lapse the sum is one at ξ=0 and (1+degree)²+degree at ξ=1. This is a discrete second-difference probe of an imposed lapse. It is neither a covariant scalar curvature nor a derivation of an Einstein term. Varying only the causal layer weights or transports gives exactly zero curvature response. These two possibilities isolate the contact ambiguity.

| Events | i, a, b, j | Weak components | Degree of i | −½ log determinant second derivative, ξ=1 |
|---:|---|---:|---:|---:|
|128|0,8,25,87|12|28|869|
|256|0,5,11,61|7|46|2255|
|512|0,7,18,61|8|79|6479|
|1024|0,19,40,128|14|123|15499|

## Decisions on each of the four samples

| Sector | Gate and result with status | Duration | Length |
|---|---|---|---|
| Gravity | **Certified** no unique response. Identical uniform calibration and unequal point responses above. | supplied lapse | order adjacency, no length norm |
| Vacuum and cosmology | **Certified conditional** on imposing zero difference of Λ along covers, one free integration constant per weak component. A global common value is allowed. No trace-free field equation derived. | counts only | none supplied |
| Clocks | **Certified** both chains have two links. A common positive rescaling preserves counts. Duration scale fails identification. | order counts | none |
| Distance | **Certified** a,b are incomparable. Uniform coordinate dilation preserves the order and lengths change. Reproducing link phases then needs the inverse square field rescaling. | order only | embedding or field calibration |
| Quantum fields | **Proved** reversed support kills the offsite bubble even along the two paths. No mobile pole in this determinant. | causal precedence | no spatial metric needed |
| Gauge and charge | **Certified** four nonzero relative phases with magnitude below six radians, yet zero closed determinant response. A phase gradient telescopes at fixed endpoints. No induced photon. | phase requires embedded t | embedded x |
| Particles and masses | **Proved** triangular unit-contact Weyl determinant cannot supply the missing loops. **Certified** cancellation for one family replicates for three. No mass or family selection. | past count and imposed derivative step | supplied spin frame |
| Measurement | **Certified calibration** balanced input and recombiner give bright probability (1+z)(1+z*)/4 = 4/5, vs 1 without flux, 1/2 after path dephasing. This assumes the Born rule and an ideal receiver. | prepared coincidence | two paths in order |
| Statistical mechanics | **Certified** bright/dark record collision probability 17/25, vs 1 or 1/2 for the controls. Dephasing changes the record without changing the open determinant. No thermal arrow. | stored records | none |
| Strong and nuclear | **Certified calibration** embed the same phase as diag(z,z*,1) in SU(3). Normalized real trace 11/15 differs from 1, while strict-past color transport gives zero determinant stiffness. No confinement or nuclear force. | same coincidence | paths, no metric scale |

Every sector permits a fundamental metric with identical records. The order construction starts with a chosen orientation and embedded sprinkles. The clock and length scale tests allow changes of calibration, without holding an external standard fixed. An ideal preparation has a normalized two-output distribution. A lost trial at unknown efficiency cannot be silently assigned to the dark output. The separate [receiver experiment](receiver/README.md) tests that failure.
