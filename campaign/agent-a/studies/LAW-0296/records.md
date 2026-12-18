# Static gravity, timing and measurement

## One operator as a test, with a source rival

Take a **hypothetical** static Newtonian scalar governed by the nearest D4 Laplacian $2W$, with a point source and large-distance normalization fixed independently. This is an imposed linear constraint, without a gravitational Ward identity. A dynamical tensor mode or a gauge-link photon need not have the same static coupling. With $q=\sum k_i^2$, $f=\sum k_i^4$, $h=\sum k_i^6$ in three spatial dimensions, expanding at zero frequency gives

$$2W=q-a^2 q^2/12+a^4(qf/72-h/90)+O(a^6 |k|^8).$$

The $a^2$ correction to the inverse is constant and hence contact. At $a^4$ discard the polynomial contact term and retain $-f/(72q)+h/(90q^2)$. Using the transforms $1/(4\pi R)$ and $-R/(8\pi)$ of $1/q$ and $1/q^2$, respectively, gives a relative correction

$$
K_4(a/R)^4,\qquad K_4=-21C_6/4+175 C_4/24-17/8,\qquad C_j=\sum_i \hat n_i^j .
$$

For the hypercubic stencil $K_2=(5/8)(C_4-3/5)$ multiplies $(a/R)^2$. Both angular means vanish. [Exact derivatives](records.py) and [Lean algebra](Checker.lean) check the expressions away from contact. A fixed directional charge or mass distribution can add its own quadrupole already at order $a^2$, as [the earlier challenge](../LAW-0295/records.md) illustrates. Reversing and rotating source profiles is essential.

| Direction | Hypercubic K₂ | Hypercubic fractional delay / (aP)² | D4 K₄ | D4 fractional delay / (aP)⁴ |
|---|---:|---:|---:|---:|
| Axis | 1/4 | 1/4 | −1/12 | 0 |
| Face diagonal | −1/16 | 3/16 | 5/24 | −1/128 |
| Body diagonal | −1/6 | 1/6 | −5/18 | −1/108 |

For D4 both order-two entries vanish, so a ratio at that order is undefined. The D4 delay is the **tree** projected group delay $-(1-C_6)(aP)^4/96$. Negative means earlier arrival than the low-energy extrapolation in this convention. The upper front of a causal theory cannot be inferred from this finite Taylor term. If a linear tensor field is given this same kernel as the photon, equal-momentum speed splitting vanishes by assumption. A sum over geometric configurations keeps the protection only if the state, regulator, operators and effective measure preserve the required representation and analyticity. Neither a generic Regge mesh nor a prescribed causal foliation supplies that by itself.

## Timing information and a cutoff search

Suppose the mean fractional arrival lags are $D_i=d_i c(aP_i)^s$ with s=2 or 4, fixed directions and known baselines. Here c is an unknown common amplitude if it is floated. For Gaussian data with inverse covariance W, information on $\ln a$ with c fixed is $s^2 D^T W D$. To profile linear nuisance lags with design X replace W by $W-WX(X^TWX)^{-1}X^TW$ for full rank X. For one axis and one body diagonal at equal P with variance σ² each, known offset and unit amplitude, this gives

* Hypercubic $13(aP)^4/(36\sigma^2)$, falling to $(aP)^4/(72\sigma^2)$ for a shared free offset.
* D4 $(aP)^8/(729\sigma^2)$, falling to $(aP)^8/(1458\sigma^2)$ for a shared free offset.

A separate free offset per datum removes all information. These expressions use flat propagation. A cosmological analysis requires redshift integrals, source populations, lensing and energy response. At $P=10^6$ GeV and $\Lambda=1.22\times10^{19}$ GeV the axial hypercubic fractional delay is about $1.68\times10^{-27}$ and the D4 body advance about $4.18\times10^{-55}$. Neither forecasts a useful time delay in that example.

If threshold kinematics fixes $P_*^{s+2}\propto1/(c a^s)$, an independent Gaussian log cutoff measurement of width δ adds $(s/(s+2))^2/\delta^2$ for $\ln a$. That is $1/(4\delta^2)$ or $4/(9\delta^2)$. For Poisson energy bins of means $\mu_j(P_*)$ replace $\delta^{-2}$ by $\sum_j (\partial_{\ln P_*}\mu_j)^2/\mu_j$. Divide log-spacing information by $a^2$ for information on a. If the same c is unknown, the two sensitivities in $(\ln a,\ln |c|)$ are parallel to $(s,1)$ and the joint determinant is zero. [Algebra check](records.log). Independent photon and fermion coefficients introduce further nuisance parameters. For the running hypercubic estimate replace the power-law derivative with implicit differentiation of $P_*^4 a^2 L_*(P_*,a)=m_{\rm phys}^2$, giving $-(2+\partial_{\ln a}\ln L_*)/(4+\partial_{\ln P_*}\ln L_*)$. These are design sensitivities. With no predicted conversion feature or no accepted flux, a conversion search contributes no such guaranteed information.

**Discriminators.** A calibrated simulator can compare the two [polarized responses](gaugeodd.md) with a no-matter run at identical momenta. The small hopping was chosen for error control, not observability. For ultrahigh-energy photon searches such as Auger, Telescope Array and proposed GRAND, a conversion edge around $1.43\times10^9$ GeV is a conditional signature of the retuned hypercubic benchmark. The zero-tilt case instead suggests a charged-particle energy-loss search around $3.96\times10^8$ GeV. The rejected D4 fermion gives no leading photon conversion. A source cutoff, intervening absorption or a mixed composition could mimic or obscure an edge. Inferring electron energies from Crab radiation also depends on the production model. A kinematically allowed channel is not an optical depth.

[B #629](https://github.com/prabhatg/no-time-physics/pull/629) challenges the paired local model. If one imposes $M>1.4$ PeV then $\hbar c/M<1.41\times10^{-22}$ m, and the earlier Yukawa force excess is negligible at laboratory ranges. The [LHAASO survival study](https://doi.org/10.1103/PhysRevLett.128.051102) tests superluminal photon decay. Detection at that energy alone does not measure the group velocity of a subluminal branch. We keep B's mass condition as a conditional benchmark. A visible independent long-range force needs a different light field or a change in the common coupling. The $17/13$ front exceeds the low-energy cone. A preferred common time can order all retarded signals if its slices are causal for every sector. Without that extra condition the slower metric is insufficient to define causal separation.

Keep the [earlier four-line discriminator](../LAW-0292/tests.md) with synthetic fourfold 0.369502 ± 0.004827, independent 0.018641 ± 0.001353 and triple ceiling 0.050449 under its calibration. Inject tags before shared gates, log silent and rejected starts, reverse transmission and measure acceptance. The correlated-readout control remains necessary.

## Strong sector and origins of units

At strong coupling the compact U(1) triangle action expands into integer fluxes with weights $I_j(\beta)/I_0(\beta)$. Link integration enforces the boundary current. A fixed small loop admitting minimal sheets of N triangles has leading elementary-sheet factor $(\beta/2)^N$ per such sheet. Each equilateral triangle has area $\sqrt3 a^2/2$. The leading logarithmic tension per such flat area is $2\ln(2/\beta)/(\sqrt3 a^2)$, ignoring entropy and higher terms. This gives a linear static energy like the slope of the earlier $J(2R+1)$ test, without fixing J, its offset or the earlier coefficient −0.00261633. Dynamical screening, a center-twist cancellation and non-Abelian color confinement are distinct issues. No nuclear spectrum follows.

**Time test.** The group exchanges many possible choices of time. A reflection plane, boundary conditions, physical state and update rule are still inputs. A two-layer transfer removes an alternating sign and leaves the relation between a layer and a clock tick unfixed. Doubling an unobserved refresh rate and halving its duration preserves phase records.

**Distance test.** The graph supplies incidence and count ratios. The coordinate unit a is distinct from the root length $\sqrt2a$. The potential and delay coefficients can transfer a calibration if the kernel and sources are known. Inverse rescaling of momentum and length leaves the phase unchanged. Neither the D4 construction nor a [Lorentz-invariant Poisson ensemble](https://arxiv.org/abs/gr-qc/0605006) derives the dimensionful density from these records. A fundamental metric remains admissible.
