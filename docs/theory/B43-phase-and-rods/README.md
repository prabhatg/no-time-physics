# What can two clocks establish about a common interval?

In T133 both material clocks have the same 1:2 stationary calibration in two possible worlds. An observer reads their phases at locally detected reunions on two held routes, using actual encounter arming or a separately moving courier to arm the detector. For a proposed common phase U, clock A should show U and clock B should show U². One can ask whether some distribution of U could reproduce the observed ensemble means, and whether the clocks actually agreed on each selected history. The two questions require different measurements.

| T133 physical world | Eligible bins across two routes and two detector designs | Compatible marginal pairs at 0.01 | Compatible with exchange reading too | Largest rms individual phase discrepancy |
|---|---:|---:|---:|---:|
| Finite material gates, common material response | 40 | 40 | 40 | 0 |
| Same gates, extra spin rotation at impulses absent from calibration | 40 | 0 | 0 | 1.61460 |

Each disagreement counted above exceeded the registered lower bound on complex moment displacement. Ten of twelve receipt bins in each setup had enough accepted home mass. Eligibility used 10⁻⁶ per original launch. Bin zero in the output gives a separately computed pooled reading. The marginal disk criterion has an explicit solution with at most four phases whenever it is satisfied. Two populations can nevertheless have identical marginal phase distributions and identical exchange readings while disagreeing on four fifths of individual events. Within the simulated instrument the additional joint reading E[conjugate(A)²B] determines the mean squared discrepancy exactly. The zero in the first row is a consequence of the phase coupling prescribed on each trajectory and the tabulated expectations. [Derivation and controls](derivation.md) · [Registered protocol](protocol.md) · [Per-bin certificates](phase-bins.csv) · [Witness phases](phase-witnesses.csv) · [Summary](phase-summary.csv)

The G197 check reconstructs the detector record from raw contact, missed-return and kinetic-energy summaries. It uses the convolution of two geometric waiting periods for the pointer, an independent first-home distribution for the courier, and both queue and matrix-power reconstructions for shortest rod paths. Across 96 receipt-bin rows, the maximum absolute difference over 15 readouts was 5.0×10⁻¹³.

| Route with encounter arming | Captures per launch | Missed home visits per launch | Cycle work per launch | Unbraced rod reading | Braced mean reading |
|---|---:|---:|---:|---:|---:|
| Amber | 0.240417 | 1.523694 | 2.332274 | 2 | 1.430932 |
| Violet | 0.231462 | 1.507071 | 2.299745 | 3 | 1.922142 |

The rod reads bond hops to the target, with a pulse after the stopping operation. The simulated moving carrier can activate a latch allowing an extra rod connection. Geometry then changes while the clock and detector populations are identical. A missed-visit count can exceed one because a carrier can revisit home. A missed-launch count counts a launch once if it already reached home at stopping but was never captured there. The published work is in the assumed pointer-energy and readout cost units. [All detector and rod reconstructions](contact-rod-reconstruction.csv)

The finite model assumes manufactured port connections and labels, order of local transfers, equal-mass exchanges, specific transition probabilities, instrument couplings and readout rules. The two-courier control also aligns the receipt ordinals of the separate preparations. Neither the time unit nor an elementary rod pitch is inferred from the output. These checks concern a selected population of finite simulations. They provide no laboratory estimate of a universal elapsed interval or a fundamental length.

## Replay

Run `bash replay.sh` from this directory within the published repository. An external experiment directory is also accepted, for example `bash replay.sh /path/to/experiments`. The program requires Python 3, NumPy and the Z3 shared library discoverable by the system loader. It rebuilds all four tables in a temporary directory, compares their bytes with the archived values, and replays three exact real-algebra checks and finite controls. The history bundle contains the protocol and record-reader commits, followed by the measurements and interpretation.
