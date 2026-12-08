# G193 · A transverse ruler tests beam focusing independently of clock timing

At z=2.5 the same proper **50 kpc** rod subtended **6.53919 arcsec** down a filled dust+Λ beam and **5.07305 arcsec** down a shear-free empty pencil in the identical prescribed background. The two observers have the same local H₀ and the same comoving clock-redshift law. In these fixtures the bundle’s focusing history is independently visible to a reader of transverse angles. Transferring the filled-beam forecast to the empty pencil missed by 28.9% at z=2.5 and exceeded the 0.2% tolerance at each tested redshift.

The second-order beam solver matches its closed integral benchmark at the recorded precision. Varying H₀ over its published one-standard-uncertainty range changes the z=1 filled-beam angular prediction from 6.3235 to 6.8586 arcsec. The angular measurement assumes negligible shear, a known perpendicular object size and no rod evolution or selection bias. An empty pencil represents a specified reduction of Ricci focusing under the same homogeneous distance–redshift background; it is a controlled optical approximation and has no self-consistent clumpy-universe solution in this release. Neither the unit of length nor the rod size follows from the model’s clock events.

## Registered decisions

| Synthetic world | Forecast | Passed / tested | Largest error |
|---|---|---:|---:|
| dust lambda | dust lambda | 3/3 | 0 |
| dust lambda | dust | 0/3 | 0.4616185 |
| dust lambda | empty beam | 0/3 | 0.2242088 |
| empty beam | dust lambda | 0/3 | 0.2890066 |
| empty beam | dust | 0/3 | 0.8840359 |
| empty beam | empty beam | 3/3 | 0 |

Decision errors are in fractional angular difference. The maximum normal-to-fine solver change was 1.6689e-11 in the same units after output quantization. Zero in the table means agreement to the 12-significant-digit output precision. The synthetic settings fix the source, cosmology and H₀; there are no sampling error bars.

[Protocol and laws](protocol.md) · [Frozen central and H₀-shifted forecasts](predictions.csv) · [Raw measurements](raw.csv) · [All decisions](observations.csv) · [Figure](figure.svg) · [Replay](README.md)
