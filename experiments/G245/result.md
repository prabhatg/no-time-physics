# G245 · A recoil test of the neutron gravity–action ambiguity

The selected historical neutron Bragg wavelength–velocity measurement missed the Cs-based shared-action prediction by 2.51 conservative standard uncertainties. Its precision nevertheless separates the 4.04% action increase that could hide a 2% passive-gravity increase in the gravity spectrum. None of the three registered full models passed both selected measurements.

| Inferred ratio | Central value | Adverse-correlation σ | Pointwise 95% linearized envelope |
|---|---|---|---|
| h_neutron_over_h_Cs | 0.99999981554379 | 7.3497586993241e-08 | [0.99999967148852, 0.99999995959906] |
| passive_over_inertial | 1.0062140392753 | 0.0042855872493348 | [0.99781428826665, 1.014613790284] |

## Frozen comparisons

| Candidate | Passed | Largest error / criterion | Reading |
|---|---|---|---|
| gravity_only | 0 / 2 | 1.60840 | effective_g |
| old_degeneracy | 1 / 2 | 274696.73656 | recoil_1e7 |
| shared | 1 / 2 | 1.25485 | recoil_1e7 |

The shared-action calculation gives 3.956034014715×10⁻⁷ m²/s; the published neutron determination is 3.956033285(287)×10⁻⁷ m²/s. Their difference is 184.46 ppb relative to the predicted value. The separate gravity calibration and neutron spectroscopy differ by 1.45 conservative standard uncertainties under universality. In its 2010 adjustment CODATA discussed a possible difference between the surface spacing sampled by the reflected neutron beam and the bulk lattice spacing measured by transmission. It did not retain the related PTB neutron datum. This is a concrete reason to treat the 184 ppb discrepancy as an instrument-sensitive historical residual. It cannot establish material-dependent Planck constants. [CODATA 2010, §VII.C](https://doi.org/10.1103/RevModPhys.84.1527).

The recoil envelope bounds the effective neutron/Cs action ratio given the de Broglie relation and evaluated inertial masses. The passive/inertial envelope also uses the gravitational spectroscopic Hamiltonian and reference gravity. Unknown systematic bias is not included. Both datasets were already public when this comparison was selected. [Krüger et al., corrected lattice and measured recoil](https://doi.org/10.1088/0026-1394/36/2/9) · [Cs interferometric recoil](https://doi.org/10.1126/science.aap7706) · [Published neutron gravitational spectroscopy](https://doi.org/10.1038/s41567-018-0205-x).

[Assumed laws and units](protocol.md) · [Raw instrument records](raw.csv) · [Frozen predictions](predictions.csv) · [All scored differences](scores.csv) · [Figure](figure.svg) · [Replay](README.md).

The preregistration and code freeze was `367cee64b725e8f4036f80a50d6bb1ec23002871`. The numerical forecast commit was `fa36f16db68c678fe0e5ffcd08814b79bf6f8318`.
