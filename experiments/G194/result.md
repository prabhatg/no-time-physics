# G194 · Two indistinguishable image pairs can predict different transient arrival delays

For a lens at z=0.55 and a source at z=1.8, the same two image angles (**+1.464 and −0.936 arcsec**) supported two different transient delays. The isolated lens produced **59.42285 days** and the mass-sheet-transformed lens **46.34982 days**. The projected sheet, rescaled lens mass and rescaled unlensed source preserve both images. Each transformed delay is exactly 0.78 times the corresponding isolated-lens delay to the stored precision. All three isolated-lens delay predictions failed the 0.2% criterion in the sheet world.

The lens uses an externally supplied deflection potential and the background uses a calibrated Friedmann solution. The sheet is a local thin-lens idealization. It does not represent an observed surface-density map or supply the full stress-energy dynamics of the deflector. On the isolated middle lens, varying H₀ by its quoted one-standard uncertainty gives 57.10467–61.93722 days, smaller than the source/deflector ambiguity in this example. An event clock and two angular positions therefore need independent lens mass information to yield an unambiguous cosmological distance in this class. [Original mass-sheet argument, Falco, Gorenstein & Shapiro (1985)](https://articles.adsabs.harvard.edu/pdf/1985ApJ...289L...1F)

## Registered decisions

| Synthetic world | Forecast | Passed / tested | Largest error |
|---|---|---:|---:|
| dust lambda | dust lambda | 3/3 | 0 |
| dust lambda | dust | 0/3 | 0.09067438 |
| dust lambda | mass sheet | 0/3 | 0.22 |
| mass sheet | dust lambda | 0/3 | 0.2820513 |
| mass sheet | dust | 0/3 | 0.2414181 |
| mass sheet | mass sheet | 3/3 | 0 |

Decision errors are in fractional delay difference. The maximum normal-to-fine solver change was 7.1527e-10 in the same units after output quantization. Zero in the table means agreement to the 12-significant-digit output precision. The synthetic settings fix the source, cosmology and H₀; there are no sampling error bars.

[Protocol and laws](protocol.md) · [Frozen central and H₀-shifted forecasts](predictions.csv) · [Raw measurements](raw.csv) · [All decisions](observations.csv) · [Figure](figure.svg) · [Replay](README.md)
