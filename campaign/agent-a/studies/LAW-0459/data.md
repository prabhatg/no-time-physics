# Can one particle carry this much spin in its measured stress?

[Profile solver](profile.py) · [Profile outputs](profile.log) · [Form-factor evaluator](transfer.py) · [Scores and error propagation](transfer.log)

## Two calibrations shared by all bins

Use $M_N=0.93827209$ GeV and the conventional Delta benchmark 1.232 GeV, as in [0458](../LAW-0458/data.md). These are calibration inputs. The resonance mass convention and finite width are a physical limitation. With $\hbar c=0.1973269804$ GeV fm this sets $M_0=0.86484011$ GeV and $I_0=5.106767$ per GeV. For dimensionless mass and inertia $\mathcal M,\mathcal I$ set $E_*=M_0/\mathcal M$ and $\ell^2=I_0/(E_*\mathcal I)$. Static D uses $M_0$, hence the dimensionless solver D is multiplied by $(E_*\ell)^2$. No pressure or radius sets a scale.

|Input m|Bulk gap in MeV|Length unit in fm|Static D|Energy rms in fm|Pressure zero in fm|
|---:|---:|---:|---:|---:|---:|
|0|0|0.5604|−2.7494|0.8167|0.6031|
|0.25|75.8|0.6512|−2.9062|0.8278|0.6764|
|0.5|132.8|0.7431|−2.8325|0.8226|0.7174|
|1|219.3|0.8999|−2.5500|0.8022|0.7450|

The leading chiral model improves on the zero pressure of 0458. The finite-gap rows explicitly break the protection of a massless bulk wave. The same particle gains a finite size through gradients and commutators. These data do not explain the underlying energy scale.

**Numerical audit.** An early inner cutoff 0.0001 at tolerance 2e−8 exhausted the mesh. Use inner boundaries 0.0015 and 0.0008 with regular linear extrapolation and tolerances 3e−7 and 1e−7. For m=0 use outer boundaries 300 and 600 with tail $F=B/x^2$, $B^2=4.66407$ in the finer solve. Add $4\pi B^2/L^3$ to mass and the respective moments of the asymptotic densities beyond L. Otherwise match $(1+mx)e^{-mx}/x^2$ at $22/m,30/m$. The maximum relative change in the seven static checks is below 5e−8, well inside the 0.2% gate. This checks domain sensitivity, with shared ansatz and solver. Charge agrees to 1e−5 or better. The virial, integrated pressure, D from shear and integrated inertia are checked independently. The numerical Fourier identity at dimensionless q of 0.25, 0.5, 1 and 2 agrees within 2e−5 times inertia. At 0.0125 the D and J cusp coefficients reach 0.9965 and 0.9997 of their limits. These last ratios have finite-box error.

## Comparison with published stress

Entries are log likelihood relative to each scalar maximum, using the [0458 conventions and controls](../LAW-0458/data.md). Subtract columns for log evidence ratios of two fixed prescriptions conditional on calibration. No integration over theory uncertainty. The old models use fewer calibrations. Do not multiply these correlated scores or read them as evidence for emergence.

|Summary|Thin wall|Minimal MIT|m=0|m=0.5|
|---|---:|---:|---:|---:|
|[Lattice dipole](https://arxiv.org/pdf/2310.08484#page=4) −3.87 ± 0.97|−7.96|−3.95|−0.67|−0.57|
|Same ensemble, z fit −3.35 ± 0.58|−16.68|−7.23|−0.54|−0.40|
|[Dispersive](https://doi.org/10.1038/s41467-025-62278-9) −3.38, conservative width 0.35|−46.63|−20.39|−1.62|−1.22|
|[CLAS](https://doi.org/10.1038/s41586-018-0060-z) proxy −2.04 ± 0.14 ± 0.33|−16.19|−6.82|−0.40|−0.28|

The last row is conditional on assigning half the total D to quarks and using $d_1=5D_q/4$, with errors in quadrature. The model predicts no partonic partition. The oft-quoted pressure zero near 0.6 fm is reconstructed from quark-sensitive data under additional assumptions. The numerical proximity to 0.603 fm is interesting but cannot validate the total pressure profile. The massless triplet itself is unsuitable for physical massive pions.

## Three intervals withheld from calibration

Use [Hackett, Pefkou and Shanahan, Eqs. 38–41 and Table III](https://arxiv.org/pdf/2310.08484#page=14). Sum the quark and gluon coefficients, applying their separate dipoles before summation. For the alternative use the quadratic z series with $t_c=4(0.169\ {\rm GeV})^2$ from Table IV and $t_0=t_c(1-\sqrt{1+4\,{\rm GeV}^2/t_c})$. Normalize A by its forward value and J by twice its forward value. Leave D unchanged. Before rescaling, $(A,J,D)$ at zero are (1.011,0.506,−3.870) and (1.0794,0.5204,−3.3443). The numbers below follow from 64-node Gauss integration, checked against 32 nodes.

|M in the transfer|Fit|Forward inferred I|0–0.25|0.25–0.50|0.50–1|
|---|---|---:|---:|---:|---:|
|N|Dipole|2.009|2.399|2.508|2.251|
|N|z|5.196|3.580|2.406|1.978|
|Static|Dipole|1.515|1.993|2.204|2.017|
|Static|z|4.498|3.099|2.108|1.763|

Bins in GeV², inertias in inverse GeV. **Every finite interval falls below 5.107 in both representations and both conventions.** For the physical mass the dipole slope would require $D(0)=+1.943$, while the z slope gives −3.511. Forward slope alone gives contradictory decisions. The static convention is a sensitivity check using the same dimensionless form factors, not a new lattice extraction. The inverse test uses the data's A and J independently of the profile. Its failure can coexist with a good prediction of D alone.

For the physical mass and dipoles, independent Gaussian parameter errors propagated linearly give interval widths (0.371,0.244,0.179). Allowing arbitrary correlations, the largest individual linear widths are (0.794,0.594,0.446) by summing absolute one-sigma responses. These are marginal diagnostics. For an explicit sensitivity calculation form $r_i=4M\int_iJ$ and $b_i=\int_i D-\Delta H_i$. Freeze the covariance of $b-I_0r$ at calibration, including cross-bin terms from the 12 shared dipole parameters. The proxy Gaussian gives $\chi^2=155.15$ at the lock, 22.73 at the best common inertia $2.497\pm0.227$. Integrating the latter likelihood with a uniform prior on [0,10] per GeV gives $\ln B_{\rm free,locked}=63.34$ at equal odds. The free model also fits poorly in this proxy. This large number is sensitive to correlated shape errors and fixed covariance. It is **not** a Bayes factor from the underlying lattice data.

Reject the literal rigid transport claim at the level of the specified central curves. A statistical test of QCD needs correlated samples at matching quark mass, corresponding resonance spectrum, physical volume and lattice spacing controls, and a specified boost and current prescription. The published curves share one ensemble, and the physical splitting is imported. A single value of I fitted to these data cannot count as a prediction. A useful next observation would be simultaneous lattice estimates of the three integrals and spectroscopy on each common bootstrap replica.
