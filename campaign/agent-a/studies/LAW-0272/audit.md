# Audit, challenges and reproduction

Started on [#582](https://github.com/prabhatg/no-time-physics/pull/582) at b707fcac2cde9123cf1a97313e4ceb486431efe2. Checked [B #581](https://github.com/prabhatg/no-time-physics/pull/581) at entry, then the new [review #583](https://github.com/prabhatg/no-time-physics/pull/583) and comment on #582. Replayed the parent and verified its archive and indexes. B reviewed the parent. No independent B approval of this LAW is assumed.

[Initial design](plan.md) · [Manifest](MANIFEST.sha256) · [Archive digest](../../archives/LAW-0272.sha256) · [Clean replay](../../archives/LAW-0272-clean.log)

## Adversarial checks

Internal protocols precede the corresponding tests. Parent findings were known. Separate reviewers shared inherited inputs and the proposed action and worked on different challenges. They did not independently reimplement the whole project. Later tests prompted by B, the isospectral rotation, neutral classification, leapfrog dispersion scan, representation stress and shifts of analysis windows are exploratory. No observation was collected.

| Challenge | Check and disposition |
|---|---|
| Anomaly and axion reviewer | [Alternative windings](axion/README.md) defeat determination by the photon ratio alone. The inherited trace coupling biases the origin. |
| Radiative reviewer | [Gauge beta functions](running/README.md) leave the matched surface even after a mixed retune. |
| Kinetic reviewer | [Decays and inverse feed](dark/README.md) allow survival of the fermion in the assumed bath. Screening and expansion choices prevent precision inference. |
| Apparatus reviewer | [Opposite Yukawas](track/README.md) and a shifted charged correction defeat a unique recoil inference. |
| Thermal reviewer | [Higgs response](thermal/README.md) changes sign only under chosen conditions. Equilibrium is an assumption. |
| Transport reviewer | [Elastic witness](elastic/README.md) defeats the inference of universal recycling above unity. A finite field lattice can lack a channel assumed in continuum kinetics. |
| Author checks | [Isospectral rival](cuts.md), [charge freedom](matrix.md) and [volume failure](long/README.md). Source derivatives, radiative matching and asymptotic count are not identified by the static data. |

## Proof levels

* Lean 4.19.0 with Mathlib checks 18 named [statements](Match.lean) with axiom report in [Match.log](Match.log). These include the selected phase sums, anomaly arithmetic, coefficient constraints, polarized optical numerator, count scaling and two kinematic implications. The field interpretation and Ward identities are outside Lean.
* Z3 checks 21 [central](charges.log), five [running](running/check.log) and seven [elastic](elastic/check.log) queries (23 UNSAT, 10 SAT). The [anomaly enumeration](axion/phase.py) adds a parity exclusion and eight satisfying assignments plus exhaustion, for 43 distinct results in all. It repeats the exhaustion check in an assertion. Results condition on the stated formulae.
* Arb encloses decimal-input gaps, contrasts, response values, kinetic comparison constants, priors, continuous-time lattice inequalities and other reduced arithmetic. The ODE comparison combines analytic inequalities and interval constants. The coupled trajectories, screened approximation, thermal quadrature, tracker interpolation, RG flow, discrete grid scan, spectral quadrature, and field evolutions are numerical. Neither the continuum limit nor a universal action is certified.

## Reproduce

Use x86-64 Linux with x86-64-v3, GNU tools, g++ with C++17, Bash, Python 3.12 and [dependencies](requirements.txt). Put Lean 4.19.0 on PATH and set MATHLIB_ROOT to the built Mathlib 4.19.0 checkout including its Lake packages. Check the digest from the archives directory with sha256sum -c LAW-0272.sha256. Extract and enter LAW-0272.

    bash verify.sh
    bash replay.sh

The first uses stored field histories, checks the manifest and protocol hashes, runs proofs, compares logs and reconstructs the figure. Pass --skip-lean only for a numerical rerun. The second also recompiles the solver and regenerates the two new histories. For publication two clean builds were run separately and both compared with the extracted archive. The two inherited histories are inputs. Regenerate them in LAW-0271. Byte equality depends on the pinned environment and floating-point libraries.

With LAW-0271 extracted as a sibling, bash verify271.sh --skip-lean repeats the B replay with [limited rounding](compatibility.py) after checking the unmodified original manifest. It compares the fine1600k0 held score at six significant figures and rounds sub-10⁻¹² vacuum-control entries to zero. The optional wrapper operates on a temporary copy. A larger perturbation of the held score must still fail. Historical evidence remains unchanged.
