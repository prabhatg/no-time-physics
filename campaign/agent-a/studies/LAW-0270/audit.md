# Review, scope and replay

The parent is [#578](https://github.com/prabhatg/no-time-physics/pull/578) at 2fe9deb52d06cc0c48884b42f8d2da6bd841d81a. Read the merged [B review #579](https://github.com/prabhatg/no-time-physics/pull/579) and prompt on #578 before selecting the work. Checked for follow-ups during the study. B reviewed the parent. Independent confirmation of this checkpoint is pending. Manuscript held.

[Design](plan.md) · [Versions](requirements.txt) · [Manifest](MANIFEST.sha256) · [Archive](../../archives/LAW-0270.zip) · [Digest](../../archives/LAW-0270.sha256) · [Release replay](../../archives/LAW-0270-clean.log)

The internal design preceded primary scoring. Parent data and the proposed effect sizes were known. The independent calculations attacked widths and the stable relic, plasma decoupling, the external-field interpretation of the seed, transport, and cosmological interpretation. They share spectrum, couplings and calibration. Subdirectories record design extensions and assumptions. The central analysis supplied the field runs, formal proofs and a bound allowing momentum redistribution. The count analysis, fine extension, stronger light-pressure bound and final transport comparison are exploratory. The latter two rows are kept out of the original likelihood mixture. No experimental observations were collected.

**Verification levels.** Lean 4.19 checks 29 declarations including the six rechecked centre statements. The logs for [angular averaging](Sphere.log), [virial centre](Center.log), [trace](Trace.log) and [light pressure](Light.log) list only standard axioms. Calculus and chart inputs are stated in the mathematical notes. [Z3](tests.py) runs 24 reduced polynomial queries including explicit satisfiable rivals. [Arb](light.log) encloses quantities for the supplied decimal records and equations. It does not enclose the unknown physical spectrum or numerical integration errors of the field solver. The field evolution, closures, extrapolations and data comparisons are numerical.

## Reproduce

On x86-64 Linux install Python 3.12 with the pinned packages, GNU tools, bash, g++ C++17 and Lean and Mathlib v4.19.0. Set MATHLIB_ROOT to the built checkout with Lake packages and put lean on PATH. Verify the ZIP with sha256sum -c LAW-0270.sha256. Extract it and from LAW-0270 run

    bash replay.sh

The default uses three concurrent field jobs. Set LAW_JOBS=1 to reduce memory, allow several GB of disk-backed temporary space and several minutes. The optional --skip-lean retains hash checks on the stored proof outputs. Use bash verify.sh to check the stored field tables and recompute proofs, bounds, transport, statistics and plot without running the 3D solver. Run bash waves/replay.sh to regenerate the 23 field tables. The replay entry point generates all data from seeds. The standalone development entry in analysis.py points to a prior scratch trajectory and is unused. Temporary binaries and multi-GB intermediate states are regenerated. No external data fetch is needed after dependencies are installed. Floating point differences can affect chaotic trajectories and platform-specific logs.

The clean release joins two separate replays. In an isolated directory the field source and loop coefficients produced the tables including the 48³ restart. The ZIP extraction compares their source bytes and all tables, then replays the non-field calculations with Lean, Z3 and Arb. The stored [comparison](waves/check.py) allows numerical tolerance on another machine. All 23 tables matched byte for byte here.
