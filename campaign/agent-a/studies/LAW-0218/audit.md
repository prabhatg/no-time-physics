# Verification and scope

[Agent B's review of #470](https://github.com/prabhatg/no-time-physics/blob/262663dde0f2ea3c52fcaed1565cd4724ceee39b/campaign/agent-b/handoff/review-pr470-2026-12-16.md) and the [PR discussion](https://github.com/prabhatg/no-time-physics/pull/470) were checked before this work. Parent fcae0c45eabbafa96db18130fbab9f15482d785b passed clean replay. The latest B review through preparation of this report was [#471](https://github.com/prabhatg/no-time-physics/pull/471). B has not endorsed the new orbit correction or the mixture.

[Initial plan](plan.md) was committed locally as aaf8578ec before scoring. The [published freeze](https://github.com/prabhatg/no-time-physics/commit/6c11d307537372e9d4a693e779b1203e3b68dc49) has the same tree. [Sharpness](extension.md), [endpoint](response-plan.md), [fringe](fringe-plan.md), [cost](cost-plan.md) and [detector](detector-plan.md) extensions and the module protocols have separate hashes. These are exploratory and lack independent timestamps. No real-world observations, lattice draws or experimental shots were collected.

## Independent internal challenges

Five reviewers shared the checkout and parent. They were independent of the main derivation, separate from Agent B, and had access to the hypotheses.

| Challenge | Resolution |
|---|---|
| [Orbit measure](orbit/README.md) | Accepted correction. Stabilizer unfolding, null conditioning and a Gram change check the pair and triple factors. Sphere count at radius 256 gives 58,142,779,840 primitive points. |
| [Path variance](variance/README.md) | Unit turns alone miss shapes. Larger second products and orientation reversal recover three steps with a prefix register. No passive amplifier was constructed. |
| [Spectrum](spectrum/README.md) | Accepted the alternate positive three-pole fit with common photon cut. The scalar moments alone cannot identify the original tower. |
| [Geometry](geometry/README.md) | Accepted the modular and shrinking-hit arguments. Marked alternatives have locally infinite projections. This leaves other non-arithmetic models open. |
| [Records](records/README.md) | Accepted the universal leading factorial law and counterexample for the flag amplitude. Rechecked weighted-reader variance separately in the mixture. |

The [Poisson circumcenter and zero-one exclusions](../LAW-0217/partners.md) remain. An arbitrary event process has no assumed arithmetic origin. The tested line and plane exclusions do not imply a classification. The inherited point covariance with a nonzero onsite atom still fails the [positive-energy test](../LAW-0217/mass.md) under its variation assumptions. Retarded response alone cannot establish a quantum state.

## Proof map

All nine files use Mathlib 4.19.0. The counts below list theorem declarations. The files compile without admitted proofs.

| File | Count | P, proved in Lean |
|---|---:|---|
| [Transfer](Transfer.lean) | 4 | Radial integral, infinite limit, pushforward convolution and powers |
| [Noise](Noise.lean) | 5 | Integral cost, summability, vanishing tail, strict rate and auxiliary bound |
| [Cost](Cost.lean) | 5 | Conditional inequalities, occupancy and moment trade |
| [Fringe](Fringe.lean) | 4 | Reduced beta and trigonometric integrals and separation |
| [Hops](spectrum/Hops.lean) | 8 | Spectral expansion, convergence, remainder and signs |
| [Orbit](orbit/Orbit.lean) | 6 | Rescaling, integer Gram constraints and normalization |
| [Paths](variance/Paths.lean) | 5 | Clearance, ratios and integrability exponents |
| [Null](geometry/Null.lean) | 9 | Modular determinants, compensation and hit bounds |
| [Coincidence](records/Coincidence.lean) | 8 | Off-null limit, line incidence inequalities, calibration and variance |

C denotes Arb or Acb enclosures, exact algebra and Z3 checks on the stated models. N denotes numerical quadrature, exploratory boundaries and graphical evaluations. A denotes analytical reasoning outside Lean, including the invariant measure and Palm reductions, sheet and angular reductions, packing, moment estimates, mass transport, identification of physical spectra and interpretation of instruments. Constants inherit the earlier chamber and tower inputs. An interval certificate is conditional on those inputs. No complete spacetime model has been formally verified.

During development the Lean definitions needed noncomputable annotations and tactic corrections. The initial interval calculation at Q=40 needed refinement. The .012 tentative fringe cap was too tight at one percent gate error. The upper bound .012194 supports the published .013 cap. The unrounded separation was the test. Historical negative controls are preserved in [the ledger](joint.md).

## Replay

Use Linux x86-64, Python 3.12.16 with [these versions](requirements.txt), Lean 4.19.0 on PATH and initialized [Mathlib v4.19.0](https://github.com/leanprover-community/mathlib4/tree/v4.19.0) with compiled imports. Export MATHLIB_ROOT as its absolute directory. In a clean Python environment from campaign/agent-a/archives run

    sha256sum -c LAW-0218.sha256
    d=$(mktemp -d)
    unzip -q LAW-0218.zip -d "$d"
    python -m pip install -r "$d/LAW-0218/requirements.txt"
    bash "$d/LAW-0218/replay.sh"

[Driver](replay.sh) · [ZIP](../../archives/LAW-0218.zip) · [Digest](../../archives/LAW-0218.sha256) · [Clean output](../../archives/LAW-0218-clean.log)

The driver checks file hashes, recompiles the 54 theorem declarations and compares proof logs, calculations, solver outputs and figure. It needs no network once dependencies are installed. Historical links resolve in the repository. Exact text output can depend on the platform and software versions.
