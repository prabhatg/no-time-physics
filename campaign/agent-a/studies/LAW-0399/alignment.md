# Testing how the measured axes line up with the bits

**All three validation files favor the same relative reflection.** This is a reproducible way to interpret this release. It does not assign responsibility for the mismatch or imply that the original analysis used the literal convention.

[Second-stage prediction](https://github.com/prabhatg/no-time-physics/commit/9d385f29fb8ed8e968a40a63bb45a3dc9e135dcb) · [Test](orient.py) · [Sums](orient.txt) · [Scores](orient.log) · [12-site D9 reconstruction](ions.md)

The discovery sample was the isotropic ground-state file. In the release Readme, bit zero and the first column of the history both refer to ion one. Under that literal assignment the same-axis product has a much smaller magnitude than the reflected one. We therefore froze a second test before examining the other three samples' scores. Use adjacent-bit XOR for every original 51-bit string. A bit j with zero-based index j=0,…,50 is mapped to the history column (a j+b) mod 5 for a=±1, b=0,…,4. Reflection corresponds to 50−j, equivalent to (−1,0). On the extracted window starting at global j=17 this becomes (−1,1) **relative to the start of the extracted history**. A shared physical relabeling is undetectable here.

For each map correct the signs using the signed axes, and compute the all-bond mean product for assigned matching axes minus that for nonmatching axes. Expect the strongest negative contrast on these antiferromagnetic states at the correct alignment. A strongly anisotropic or different state could evade this diagnostic. Each file uses 243 settings × 200 strings. The 50 bonds in a single string are correlated.

|Sample|Literal contrast|Reflected contrast|Nearest competitor gap|Smallest simultaneous lower bound|
|---|---:|---:|---:|---:|
|Ground, Δ=1, exploratory|−.24067|−.52623|.27607|—|
|Ground, Δ=1.7|−.21554|−.46277|.23309|.20493|
|Excited, Δ=1|−.11703|−.25521|.13028|.10173|
|Excited, Δ=1.7|−.16900|−.36398|.18305|.15450|

The setting schedule has matching fraction 1/3. For each setting, group the ten bonds in each of five positions mod 5. For each group multiply the signed group-mean product by 3/5 if assigned matching and −1.5/5 otherwise. For gap against reflection let d be the five **differences** of these weights including axis signs. One string's gap lies in a range of width at most 2Σ|d|. Use the one-sided Hoeffding radius √[mean(width²) ln(27/.05)/(2×48,600)] per gap. Bonferroni covers all 27 held-out comparisons assuming independent acquisitions with the fixed schedule. This allows arbitrary dependence within strings. No blind inference on the first file. Postselection, a drifting common state or undocumented preprocessing can change the interpretation. This is a test of 10 named maps, with no odds assigned to all possible permutations. Uniform settings in 0398 are invariant.

**Additional calibration challenge.** [matched.py](matched.py) uses six new synthetic runs with the actual 25-up moment estimates (.055888,.020518) as generating rates and separate simulated calibration shots, seed 39903. The solver receives no generating parameters. [Results](matched.log) give maximum downward error .215531 nat and a median of −.039791. No trial reaches .493. Even so the one-sided binomial 95% upper probability after zero hits in six trials is .393 for this particular channel. Do not pool these runs with the original blinded channels. The real entropy estimate is particularly sensitive to noise removal.

**Credit and replay.** M. K. Joshi et al., [Zenodo 8279583, v1](https://doi.org/10.5281/zenodo.8279583), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We derived orient.txt from all four RawData MAT files. Headers list the source checksums. For each row retain five history labels and five sums of signed bit products **before axis correction**. To validate the extraction run python orient.py with the path to RawData as its single argument. The ordinary replay reads the compact sufficient sums directly.
