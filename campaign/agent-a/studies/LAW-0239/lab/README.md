# Can the scalar be seen?

[Source](fit.py) · [Data](runs.csv) · [Output](fit.log) · [Parent reconstruction](../../LAW-0238/range/README.md)

## Measured inputs, conditional response model

Use the same [95 Lee runs](https://digital.lib.washington.edu/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download#page=3), Appendix A.1, as [LAW-0238](../../LAW-0238/range/README.md). The [PRL](https://arxiv.org/abs/2002.11761) describes the same experiment. Retain all 285 in-phase amplitudes including the nine gaps below the abstract's 52 μm. The copied mask calculation integrates the vertical Yukawa kernel at √(k²+μ²) with the 120, 18 and 54 annular Fourier components. We retain a diagonal Gaussian error model and independent multiplicative gains per harmonic. The printed gaps, plate dimensions, torque calibration and time standards are external. Missing tilt, offsets, interpolation grids and correlations limit any comparison to the experiment's published analysis.

Let N denote the Newton template and Y(m) the same integrated response for inverse length m/197.32698 in μm⁻¹ with m in meV. For the repair X=N, u=1/3. For leaf p=.1 take X=N+2[Y(20)+rY(20/√r)]/(3p), r=1−2p. Add uY(m_s), u=2β². For hub p=10⁻⁵ use X=N+8pY(20/√r)/(3r), no direct scalar. The fit projects each measured vector onto its template in inverse error units. The profiled Fisher information for u at zero is the squared norm of the fitted-gain-weighted derivative projected off the three gain directions.

| Template at u=1/3 | Δχ² vs Newton at printed gaps | I_uu at zero | ln evidence ratio |
|---|---:|---:|---:|
| Repair 6.3 | −1.602 | 2.496 | .797 |
| Repair 13.4 | −.0358 | .00104 | .0179 |
| Repair 20 | −.00180 | .00000262 | .000897 |
| Leaf 20 plus 6.3 | −1.635 | 2.496 | .813 |
| Leaf 20 plus 20 | −.0483 | .00000262 | .0241 |
| Hub 20 | −1.44×10⁻⁷ | 0 | 7.17×10⁻⁸ |

The comparison χ² is 282.47. At 6.3 the repaired shift ranges from −1.619 to −1.584 under common ±1 μm shifts. None is a compelling detection. For each fixed mass and coupling the table integrates gains independently with a normalized N(1,.1²) prior truncated at zero. For f=template/error and t=data/error set a=f·f+w⁻², v=(f·t+w⁻²)/a, Q=|t−vf|²+(v−1)²/w². Up to common constants each log evidence is −Q/2−ln(w√a)+ln Φ(v√a)−ln Φ(1/w). The log also varies w to 1 and separately averages u uniformly over [0,1] by 64 and 128 node quadrature. For the 6.3 single-force family w=.1 this gives ln BF=1.083. This last family relaxes the repaired action's fixed residue. No mass scan prior or joint model odds are implied.

## Solar control

For [Cassini](https://www.nature.com/articles/nature01997) take γ−1=(2.1±2.3)×10⁻⁵ as a Gaussian comparison under a common source, photon and clock metric. In the hypothetical long, unscreened limit of both spin-2 strengths summing to a and direct scalar u, γ=(1+a/2−u)/(1+a+u). The information at u=0 is [(2+1.5a)/(1+a)²/(2.3×10⁻⁵)]² for the leaf. This gives γ=.53846 and I=2.65×10⁷ for p=.1. The hub gives γ=.99998667 and zero direct scalar information. The repair alone would approach γ=1/2 in the long limit. All tested meV ranges are short on this path, giving γ≈1, negligible direct information and no measurement of the switched cubic amplitude at linear order. Do not add the hypothetical long-limit information to the short-range experiment.

## Three gaps

[Calculated signals](../switch.log) use the [prior planar geometry](../../LAW-0238/range/README.md), 20 μm thickness, 50 μm backing depth, densities 19000 and contrast 15000 kg/m³. At 20,40,60 μm the repaired contrast is 3.83×10⁻¹³, 5.04×10⁻¹⁴, 6.64×10⁻¹⁵ Pa. For a single range, AC/B²−1 vanishes identically. The leaf with m_s=m=20 and u=1/3 gives +.011785. The hub control also gives zero, with A=3.06×10⁻¹⁷ Pa. This discriminant assumes effectively infinite plates, equal gap increments and removal of additive backgrounds. It does not apply directly to the torsion masks.
