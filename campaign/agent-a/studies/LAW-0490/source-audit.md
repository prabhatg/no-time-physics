# Independent source check for LAW-0490

I checked [LAW-0489 at the reviewed revision](https://github.com/prabhatg/no-time-physics/tree/862830267b782d7f82996c8503e1a63184faecea/campaign/agent-a/studies/LAW-0489). These retrospective checks do not change its frozen score. They constrain readings of clocks and spinning particles. They cannot establish how the order of interactions originates.

## A factor of two in the optical calibration

[Botermann et al., Table I and Eq. (4)](https://arxiv.org/pdf/1409.7951#page=4) give the **square root** of the two-beam product ratio minus one. In LAW-0489 notation this measures $\rho-1$ if both optical transitions share a rate factor. With different factors it measures their geometric mean minus one.

Using MHz, $P=(384225534.98)(777210326.98)/[(546455143.0)(546474960.7)]$. Thus $P-1=2.94897\times10^{-9}$ and $\sqrt P-1=1.47448\times10^{-9}$. In the same order the four total uncertainties are 1.6, 1.25, 0.43 and 0.43 MHz. Half the quadrature sum of fractional errors gives $2.30031\times10^{-9}$, reproducing the reported $(1.5\pm2.3)\times10^{-9}$ at $v/c=0.338$. This is a numerical cross-check under independent errors. Applying the published number to $P-1$ would understate both shift and error by a factor of two. The product algebra in LAW-0489 is sound, but its identification of the reported statistic is wrong for this source.

The [2015 erratum](https://doi.org/10.1103/PhysRevLett.114.239902) is indexed by [GSI](https://repository.gsi.de/record/109139) and [APS](https://journals.aps.org/prl/issues/114/23). I could verify its existence only. The accessible [preprint](https://arxiv.org/abs/1409.7951) predates it. Recheck the erratum before treating this as final journal calibration.

## The electron measurement used four energies

The [Wesley and Rich abstract](https://doi.org/10.1103/PhysRevA.4.1341) gives 100 keV. [Newman et al.](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevLett.40.1355/fulltext#page=3) use 110 keV and the original anomaly. The [1971 paper, p. 1346 after Eq. (12), Table III and p. 1359](https://www.academia.edu/88664400/High_Field_Electron_g_2_Measurement) resolves the apparent conflict. The g-IV team varied energy from 108 to 56 keV across four magnetic fields at fixed 1 cm radius. The anomaly is an extrapolated intercept. Neither nominal energy defines its exact response.

[Granger and Ford (1972)](https://doi.org/10.1103/PhysRevLett.28.1479) applied a second-order treatment of trap nonuniformity to g-IV. The [last paragraph of the reanalysis](https://www.academia.edu/99658540/Electron_Spin_Motion_in_a_Magnetic_Mirror_Trap) lowers the result from 1,159,657.7 to **1,159,656.7 ± 3.5**, in units of $10^{-9}$. The [1976 treatment](https://doi.org/10.1103/PhysRevD.13.1897) repeats the value in its [abstract copy](https://www.academia.edu/99658539/Lepton_spin_motion_in_a_weak_electromagnetic_trap). These are analyses of the same experiment. Compared with LAW-0489's trap input 1,159,652.18059(13), the corrected difference is 4.51941 ± 3.5 in these units, or **1.29 standard errors** under the existing comparison.

### How much can extrapolation matter?

The following sensitivity calculation uses rounded numbers from the 1971 paper's text and Table III. Approximate its linear intercept with diagonal inverse-variance weights. The table's uncertainty column is in ppm, so the common conversion to absolute units cancels. For a first estimate take momentum proportional to field at fixed radius, anchor the highest field at 108 keV, and hold the standard trap corrections fixed.

```python
import numpy as np
f = np.array([5., 4.5, 4., 3.5])  # field by NMR, MHz
x = np.array([1.02, 1.31, 1.69, 2.28])  # electric-field regressor
s = np.array([1.45, 1.27, 1.34, 1.78])
y = np.array([654.25, 656.85, 656.70, 652.48])
w = np.linalg.pinv(np.c_[np.ones(4), x] / s[:, None])[0] / s
gamma = np.sqrt(1 + ((1 + 108/511)**2 - 1) * (f/5)**2)
response = w @ (1 - 1/gamma)
print(w @ y, response, np.array([4.51941, 3.5]) / response)
```

The reconstructed intercept is 657.62 against 657.7 after subtracting 1,159,000 in the same units. The intercept weights are approximately (1.245, 0.838, −0.172, −0.911). Negative weights arise because zero lies outside the measured range of the regressor. Projecting the speed response through this fit gives 0.231 compared with 0.164 at a single 100 keV. Carrying that response over to the corrected difference would give $1-\lambda\simeq(1.96\pm1.51)\times10^{-8}$. **This is a sensitivity estimate only.** The calculation does not reconstruct the corrected per-setting estimator, energy calibration, correlated errors, or the effect of modified spin dynamics on trap corrections. Preserve the anomaly difference as the measurement.

## When nonuniform fields cancel

[E821, Eqs. (3)–(5) and electric-field and pitch corrections](https://arxiv.org/pdf/hep-ex/0602035) give the standard spin and orbit relations. In a purely magnetic, planar orbit the speed is constant. If the field is everywhere along a fixed normal, both rotations commute. Even with varying magnitude the LAW-0489 ansatz gives

$$
\frac{\Delta\phi_s-\Delta\phi_c}{-(q/m)\int B_z[\mathbf r(t)]\,dt}
=a+(1-\lambda)(1-1/\gamma)
$$

for signed phases and a nonzero denominator. This requires the same field integral for the particle and its calibration. A magnetometer at the center need not supply it. Pitch, changing axes and electric focusing require trajectory and spin transport plus an ensemble and detector model. Even for transverse fields standard theory contains a term proportional to $(a-1/(\gamma^2-1))\boldsymbol\beta\times\mathbf E/c$. Its cancellation at one ideal momentum cannot be assumed for the whole beam or for a modified law. The scalar ansatz alone does not specify dynamics in those fields.

## Independent hyperfine clock check

[Hafele and Keating, theory Eq. (4), Table 1 and accompanying observations](https://download.itp3.uni-stuttgart.de/rt2324/Hafele_Keating-Theory.pdf) flew four cesium-133 ground-state hyperfine clocks. Retain their gravitational contribution $G$ and multiply their entire Earth-centered kinematic contribution $K$, including Earth's rotation, by a dimensionless $h$. Then $h=(O-G)/K$ where $O$ is the clock offset. All offsets below are in ns.

|Flight|G|K|O|h|Residual at h = 1|
|---|---:|---:|---:|---:|---:|
|East|144 ± 14|−184 ± 18|−59 ± 10|1.103|−19|
|West|179 ± 18|96 ± 10|273 ± 7|0.979|−2|

Both directions agree with unit response within the authors' quoted prediction uncertainties. With $h=0$ the residuals are −203 and +94 ns. The authors estimate maximum flight-data uncertainties for the predictions and report standard deviations for the observations. Avoid Gaussian pooling. The same clocks flew both ways. This checks the leading low-speed term conditional on standard gravity and clock drift corrections. It does not directly test a high-boost weak decay or establish a common microscopic origin.

## Selected historical checks

* [Einstein, 1905, §3](https://mliu.physics.ucsd.edu/2022/Fall/physics2d/einstein1905.pdf#page=9) removes the boost-dependent scale by inversion and symmetry. His [second paper](https://www.fourmilab.ch/etexts/einstein/E_mc2/www/index.html) uses opposite light emissions to infer the change of inertia.
* [Berzi and Gorini's abstract](https://aipp.silverchair-cdn.com/article-minimal/836527) uses relativity, spacetime homogeneity and spatial isotropy together in the reciprocity argument. [Bacry and Lévy-Leblond's abstract](https://www.researchgate.net/publication/234897689_Possible_Kinematics) also imposes parity, time reversal and a causality condition in the classification.
* [Zeeman, 1964](https://www.math.tecnico.ulisboa.pt/~jnatar/nonarxivpapers/Zeeman1964.pdf) assumes a causal order on Minkowski space and classifies its automorphisms, including translations and dilations. Deriving an order from interactions is a separate problem.
* [Coleman and Glashow](https://arxiv.org/abs/hep-ph/9812418) explicitly allow different limiting velocities in a restricted preferred-frame field theory. This establishes prior work on the rival. It supplies no predicted value of the clock response here.

Other historical entries marked † in LAW-0489 remain outside this check.
