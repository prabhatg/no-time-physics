# Does the count length set gravity, expansion and dispersion?

[Forecast](scale-plan.md) · [posterior](alpha.md) · [count response](response.md) · [arithmetic](order.log)

## Fix the normalization before scoring

Use units $c=\hbar=1$ and denote the ordinary Newton constant by G. Write a cell's four-volume as $\ell^4$, so a Poisson count in physical volume $\mathcal V$ has mean $\mathcal V/\ell^4$. Let the rms action increment per event be s in units ℏ, with independent centered increments. Then the rms action in that volume is $s\sqrt{\mathcal V}/\ell^2$. A centered count itself gives this same second moment under deterministic weighting by s. These prescriptions need not agree on higher moments.

Identify the fluctuating action density with an effective vacuum density. This is a new dynamical assumption. Multiplication by $8\pi G$ gives the geometric Λ fluctuation. The Friedmann equation uses Λ/3. With $V=H_{100}^4\mathcal V$ the result is

$$
{\rm rms}(\delta\Lambda)=\frac{8\pi Gs}{\ell^2\sqrt{\mathcal V}},\qquad
{\rm rms}(\delta F^2)=\frac{\alpha}{\sqrt V},\qquad
\boxed{\alpha=\frac{8\pi}{3}\,\frac{G}{\ell^2}s}.
$$

For comparison [Das, Nasiri and Yazdi, Eqs. 2.1–2.4](https://arxiv.org/pdf/2307.13743#page=4) put $8\pi\alpha_{\rm DNY}$ in the **Λ** update. In the same dimensionless volume convention our $\alpha=(8\pi/3)\alpha_{\rm DNY}$. This relates normalizations. Our two late, delayed density responses with imposed baseline are a separate model. They use effective pressure for conservation and no perturbation evolution. The amplitude comes from a variance. Identifying an individual innovation with a measured count, as in the [proposed discriminator](response.md), further specifies the underlying joint law.

**Three simultaneous constraints.** The strict proposal fixes $G=\ell^2,\ a=\ell,\ s=1$. G in conventional units corresponds to $\ell^2=\hbar G_{\rm SI}/c^3$. In the parent pure D4 gauge calculation, a is the coordinate spacing. The root link length is $\sqrt2a$. The leading off-axis squared-energy coefficient in the [root continuation](../LAW-0297/directions.md) is then
$$E_\gamma^2=p^2-\frac{1-\sum_i n_i^6}{240}\,G^2p^6+O(\ell^6p^8).$$
This fixes the predicted coefficient conditional on that regulator. The on-axis coefficient vanishes. Changing the reflection normal can reverse the sign. The projected fermion model failed a positivity test, so its pair threshold cannot supply observational calibration. Even identifying the length requires care. A D4 site occupies $2a^4$ in the Euclidean coordinate cell convention. Identifying one such site literally with one counted event would instead give $a=\ell/2^{1/4}$, halving the displayed correction. A Lorentzian Poisson order has no preferred D4 skeleton by itself.

## Data decision

| Imposed relation | α in squared expansion | Integrated likelihood relative to constant Λ |
|---|---:|---:|
| Ordinary Planck cell and s = 1 | 8.37758 | $(1.498\pm0.001)\times10^{-6}$ |
| Reduced Planck cell $8\pi G=\ell^2$, s = 1 | 1/3 | $0.00094365\pm0.00000035$ |
| Direct benchmark α = 1 | 1 | $0.00010509\pm0.00000004$ |
| Control α = .001 | .001 | $1.0535\pm.0008$ |

These are numerical conditional scores on the eight compressed observations with the same calibration. Errors are integration errors only. **Neither unit-action identification passes this particular expansion test.** A lattice length inferred separately would add an independent check. None was measured. The baseline uniform [0,1] amplitude prior gives a 95% upper bound .14162, so $sG/\ell^2$ has upper bound .01690. With log-uniform amplitude on $[10^{-5},1]$ it becomes .000958. These are transformations of the specified priors. The fixed point 8.37758 lies outside those two priors and was scored separately. See [wider prior and convergence tests](alpha.md). The loss applies to the common normalization in the specified coarse cosmology. It cannot exclude counted spacetime, a different action law or emergent time in general.

## Clock and ruler transfer

The coefficient does not supply an update period. Converting a Lorentzian four-volume to a linear tick assumes a shape and a signal speed. A lattice with hopping energy J has limiting speed $Ja/\hbar$ in the unit-slope convention. Imposing $J=\hbar c/\ell$ and $a=\ell$ would set the microscopic time unit $\hbar/J=\ell/c$. This is an added matching rule. Neither Poisson counting nor the gravity normalization fixes J, the refresh factor two or the instrument's dimensionless beat period. A period measured in cycles needs the $2\pi$ conversion from phase in radians.

At the same speed calibration the [parent control](../LAW-0298/records.md) still varies the spatial envelope at fixed period and the period at fixed envelope. This LAW additionally probes proper-time rate and transverse angular distance separately in the conditional feedback experiment. Both need calibrated redshift or rulers. An independently evolving metric can fail the cross-response test. A fundamental theory can also impose a single scale or use the same count response. There is no theorem requiring it to pay three independent parameters. Equal joint laws give equal observations in either description.
