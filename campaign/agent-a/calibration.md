# Shared calibration

Started with [LAW-0320](studies/LAW-0320/README.md) following [Agent B #681](https://github.com/prabhatg/no-time-physics/pull/681). This ledger records the calibration actually used. Its first entry is retrospective. Future comparisons should identify which settings they hold fixed before scoring. [Predictions](predictions.md)

The field is a finite staggered Schwinger chain on cuts of a marked 1+1 causal order. Cell normalization and the uniform [lattice mass shift](https://arxiv.org/abs/2206.05308) are prior physics. The [reduced basis method](https://arxiv.org/abs/2203.05284) compresses neutral response. The [two-dimensional order action](https://arxiv.org/abs/1309.3403) supplies a prior in the patch ensemble. Neither it nor the test of three patches fixes a physical gravitational coupling.

| Quantity | LAW-0320 value and domain | Status |
|---|---|---|
| Action and speed | ħ=c=1, phases in radians | Input, no SI transfer |
| ℓ | Density convention ℓ=ρ^(−1/2) in 1+1. Parent marked generator ρ=48, ℓ=.14434 in parent mean spacings | Numerical regulator, no absolute value |
| Physical density scale | light circumference 8 and heavy 12 after rescaling a six-anchor ring give ρ=27 and 12. The main reduction keeps parent units | Two lab resolutions. No one-density result |
| ℓ_k | Unfixed | No nonlocal scale calibrated. Cap 60 is a witness cutoff, not a measured physical length |
| e | 1, electric coefficient N a / 2 in energy, N is lapse | Input common to Abelian calculations |
| m | 0 for condensate, .02 for light shifts, 1 and 2 for heavy charges, 1 for joint ensemble | Fixed bare parameters of different trials. The centered square already includes the uniform subtraction |
| Clock | One step per event, 1/(ρ C) using last completed circumference. Independent Poisson clock is a rival | Synchronization and rate conversion supplied |
| G | Unfixed | No conversion of patch weights to Newton's constant |
| Joint patch ensemble | Independent marked permutations of sizes 3 through 7 per patch. Truncated Poisson parameter 5, action coefficient .05, λ=0, W=n/5, N=a=√W, β=2 | Separate thermal calibration from the flat sprinkled cylinder |
| Color and dark probes | j=1/2 and 1, two singlets each, mixing .1, second identical matter copy | Assumed. Equal dilution fails the abundance comparison |
| Vacuum and source work | No geometry-dependent vacuum subtraction. Baseline extra contact zero, stress tests ±1 | Absolute convention open. Contact can reverse the geometry response |

A common set of equations connects the tests, with different boundaries, temperatures and density conventions recorded above. The [joint calculation](studies/LAW-0320/joint.md) uses one calibration for every sector within its finite ensemble. No conversion to 3+1 or identification of ℓ with a Planck length has been made.
