# Review, verification and replay

The [initial design](plan.md) was committed against [LAW-0237 #510](https://github.com/prabhatg/no-time-physics/pull/510) at 05e3356ddd27049927bf0b456af0e3b427441d83. [#509](https://github.com/prabhatg/no-time-physics/pull/509) was initially the newest review. [The additional density tests](extra.md) and [common-coefficient test](bridge.md) are exploratory. During verification Agent B posted [#512](https://github.com/prabhatg/no-time-physics/pull/512). The [response protocol](review512.md) identifies the accessible prompt, numerical checks and 30-study assessment. The individual review file was empty. The new share, count, matter and formal investigations respond to that review. No Agent B review of this checkpoint is implied.

## Independent challenges

Internal reviewers received the same parent, state variables and design targets. The following independent derivations, reused code and corrections matter for replication.

| Challenge | Disposition |
|---|---|
| Central exclusion algebra | An independent [formalization](polys/README.md) covers finite axial stress, dual coefficients, central elimination, differentiating the pressure residual, sequence limits with error assumptions, signs and controls. Derivative imports and tactics were repaired after initial compilation errors. The action reduction and uniform physical errors are still analytical assumptions. |
| Compressibility and boundary response | A separate [fluid calculation](fluid/README.md) rejected the exactly constant-density core as a finite-speed barotrope and supplied the small regularizing change. It reuses parent Einstein functions. The finite-band calculation shares its equilibrium kernel. A separate review of the flux proof identified that the cross-term Cauchy estimate needs a uniform bound on R. The published test uses .031 over the whole annulus. The walls and momentum tails remain limitations. |
| Nonlinear corrections | An independent [static projection](cutoff/README.md) uses the same profile. A two-direction cubic survives the zero. A collinear trial would miss it. No full time-dependent cutoff follows. |
| Cosmological extrapolation | An independent [asymptotic derivation](early/README.md) includes an empty leaf, a corrected finite bound and an incorrect extra lapse factor as control. The [new p scan](cosmo/README.md) reconciles the earlier mass ratios. The unbounded-density assumption can fail at finite effective-theory validity. |
| Observer access | [Tensor impulse](records/README.md) and [Poisson count](counts/README.md) calculations give both tests and degeneracies. The first independent-arm bound with mismatch overlapped. Accounting for correlated variables tightened it. Unknown gates, missing observations and an unrestricted memory kernel remain decisive. |
| Laboratory data | A separate [Fourier–Bessel calculation](range/README.md) uses the published Appendix A.1 data and tests held-out limits. Its widths are too small. [Changing p](shares/README.md) reuses the reconstructed templates. Missing nuisance data preclude an official exclusion or joint experimental odds. |
| Matter and field placement | Independent [electromagnetic](gauge/README.md) and [nuclear](nuclear/README.md) tests distinguish charge from force and low-transfer physics from unknown microscopic contacts. Shared field stress invalidates separate conservation if it backreacts. |

## Verification levels

* Lean 4.19.0 with Mathlib v4.19.0 checks 49 statements. The theorem names and axioms are recorded in [Surface](Surface.log), [Bridge](Bridge.log), [Order](Order.log), [early radiation](early/Early.log) and [stress](polys/Proofs.log). There is no sorryAx. No general PDE existence, apparatus history, full action reduction or statistical inference is represented as a kernel proof.
* Z3 4.15.4 runs 89 queries, 67 unsatisfiable and 22 satisfiable, with controls and assumptions in the corresponding scripts. The replay counts the outcomes and checks each log. The general and finite density arguments use [density](density.py), [bridge](bridge.py), [placement](site.py) and the substudies. Reusing a numerical kernel is not independent confirmation.
* SymPy checks exact identities. Arb bounds the arithmetic and roots indicated in the reports. The profile figure uses sampled values from the same kernel. The visible-rate and force scans, thermal estimates, Fisher derivatives and conditional evidence are numerical. Losing a gate, a delivery or a stable mode gives an unresolved reading. No new physical preparations were performed.
* Individual protocols were frozen inside their modules. One trailing space on a blank line of counts/plan.md was normalized for Git. The count replay restores the original byte in memory and checks the initial hash. The top-level manifest checks the distributed bytes.

## Clean reproduction

Use Python 3.12.16 and the [pinned packages](requirements.txt), Bash, coreutils, diff, sed and unzip. Set MATHLIB_ROOT to a built Mathlib v4.19.0 checkout with its dependencies and put Lean 4.19.0 on PATH. In campaign/agent-a/archives run

    sha256sum -c LAW-0238.sha256
    dest=$(mktemp -d)
    unzip -q LAW-0238.zip -d "$dest"
    cd "$dest/LAW-0238"
    bash replay.sh

For a partial check use bash replay.sh --skip-lean. The [runner](replay.sh) checks hashes and compares regenerated logs and the SVG byte for byte. Last digits may be platform-sensitive. The ZIP includes the numerical torque inputs and every executable study module. Prior report links resolve in the repository. The share module also needs the adjacent range module.

## Integration audit

The separate [integration PR #511](https://github.com/prabhatg/no-time-physics/pull/511) preserves the 81 heads from LAW-0156 through LAW-0236. The audit found 40 older open PR tips already in main. The 81 archives passed hash and file comparisons, without rerunning every historical study. LAW-0237 and LAW-0238 remain separate review units. No main-branch merge or closure was performed.
