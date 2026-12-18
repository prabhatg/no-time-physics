# Which instrument is measured?

## An independent temporal mixing benchmark

**Exact tree coefficients** in [match.py](match.py) and [Arb](match.log). For the two-field example take a dynamical reference Y with kinetic coefficient $Z^2$, target derivative $D+iB\,dY$, bare squared mass $A+B^2$, and background proper rate ζ=1. For a stationary scalar at spatial momentum squared s, $A(\zeta)=A+(1-\zeta^2)I/4$ and the light pole is

$$E^2=s+5/2+(1+\zeta^2)/4-\sqrt{9/4+\zeta^2(s+11/4)}.$$

At unit ζ the rest energy m is $\sqrt{3-\sqrt5}$, squared slope $a=1-\sqrt5/10$, squared quartic $Q=\sqrt5/200$. Opposite charges now share the same slope despite its deficit. The reference is a local field with a supplied time-oriented state. It can carry recoil through the off-diagonal temporal current. Take weak Maxwell binding, matched free poles and negligible gravity and reference exchange as in [LAW-0292](../LAW-0292/atom.md).

In a static weak field keep the label Y=t fixed, so $\zeta=1-\Phi$, lapse $1+\Phi$. With $\mu=m/(2a)$, free-pair and internal redshift coefficients are $1-\partial_\zeta\log m$ and $1-\partial_\zeta\log\mu$. The passive rest coefficient divided by kinetic mass is a times the former. Thus the free threshold gives 1.47768477, internal clock 1.06007440 and both constituent free falls 1.14726441. The S drift coefficient is $1/2+10m^2 Q/(3a^2)=0.54723077$ from the [parent virial](../LAW-0292/motion.md). The internal-rate anomaly differs from the boost anomaly. Gravity was minimally coupled to the supplied action.

### Closed charge versus clamped rate

**Analytical adiabatic model.** Allow a finite equilibrating volume V with capacity $I=Z^2 V$. For a proper excitation W at rest, take $L=I\zeta^2/2-W(\zeta)$ and fixed total $Q_Y=I\zeta-W'$. Subtract the empty reservoir at the same charge and volume. [Lean](Cone.lean) checks the Legendre identity

$$\Delta H=W(\zeta)-W'(\zeta)^2/(2I)
=W(\zeta_0)+W'(\zeta_0)^2/(2I)+O(I^{-2}),\quad\zeta_0=Q_Y/I.$$

The matter Hilbert energy at fixed labels is $W-\zeta W'$. The reservoir supplies $\zeta W'$ at leading order. The integrated pressure trace change at fixed charge is $-3\partial_{\log V}\Delta H=3\zeta_0 W'(\zeta_0)+O(I^{-1})$ with no spatial strain. For isolated equilibrium the wall carries the opposite integrated trace by stress conservation. Wall deformation energy must be included for a specified material. With stiff ideal supports and negligible change of wall energy the resulting leading linear gravitational charge is W. The total inertia also equals the isolated rest energy if the whole box transforms by the vacuum boost law. Holding the medium fixed while moving one component does not realize that boost.

At the two-body threshold each daughter has $E_\zeta=-7/16$. Holding total charge changes the equal-share energy by $49/(128 I)$ and, since $1-E'(2)=1/6$, moves the cut by $147/(64 I)$ in this adiabatic continuum estimate. A quantized rotor adds charge variance at the same order. Finite box momenta, support adjustment, inhomogeneity and dressing can exceed this effect. No universal finite-size prediction is assigned to that coefficient.

### Independent duration and distance

Use α=1/137 as a calibration, with natural units as above. Count cycles between stored preparation and detection events. The predicted leading gap is $3\mu\alpha^2/8=0.0000112462$. Separately scan a constituent-sensitive or inertial form factor $[1+(Q a_0)^2/16]^{-2}$ for equal inertial masses. The neutral net electric form factor cancels, so an electric monopole measurement would fail. A tagged probe or an independent mechanical density probe is needed. The radius $a_0=1/(\mu\alpha)=243.391$ gives the usual Coulomb product $3\alpha/8$. B correctly identifies this as a consistency check. Doubling rate and halving duration preserves cycles. Doubling radius and halving probe momentum preserves the spatial records independently [Lean](Cone.lean). Joint transfer measures a dimensionless combination once a propagation law is supplied. Neither transformation constructs an absolute unit.

The shared rational theory uses a normalized time direction, so the rate can be rescaled without changing its quadratic matter dispersion. Its supplied inverse cutoff could be estimated in units of a recorded ruler, but no event density has been derived to determine it. A preexisting spacetime metric, a supplied temporal evolution with reconstructed geometry, and an order generating identical records remain empirically indistinguishable by these readings alone.

## Experimental comparisons and likelihood

**External comparisons, no new observational fit.** For the shared subluminal theory the leading high-minus-low photon delay in an imposed FLRW expansion is

$$\Delta t=\frac{3(E_h^2-E_l^2)}{2\Lambda^2}\int_0^z\frac{(1+z')^2}{H(z')}\,dz'.$$

[GRB 090510](https://arxiv.org/abs/1305.3463) gives a quadratic 95% lower limit of $1.3\times10^{11}$ GeV neglecting source-intrinsic dispersion. [LHAASO GRB 221009A](https://arxiv.org/abs/2402.06009) reports a conservative scale above $6\times10^{-8}E_{\rm Pl}$, about $7.3\times10^{11}$ GeV with the unreduced Planck energy. An [alternative analysis](https://arxiv.org/abs/2508.00656) gives $10^{13}$ GeV for the subluminal case from the same event. These analyses cannot be counted as independent bursts.

With identified source lags ℓ and covariance Σ, write the delay prediction as $D/\Lambda^2+\ell$ in the observer frame. An illustrative joint likelihood for the measured lags and survival of independently tagged trajectories is

$$\mathcal L\propto\exp[-r^T\Sigma^{-1}r/2-\sum_\gamma\tau_{\rm pair}-\sum_e\tau_{\rm Ch}],\qquad r=t_{\rm obs}-\ell-D/\Lambda^2.$$

Optical depths integrate widths over local propagation time, with evolving energies. In the shared tree model both depths are zero. Timing therefore dominates among these three tests. If each ℓ is free the time delays alone are unidentifiable. Profiling linear lag templates L replaces inverse covariance by $\Sigma^{-1}-\Sigma^{-1}L(L^T\Sigma^{-1}L)^{-1}L^T\Sigma^{-1}$. Contract with D on both sides for information on $1/\Lambda^2$. Source-selected photons need emission and selection functions. Published limits alone cannot reconstruct a combined likelihood. An electron-only softening with a metric photon instead has no delay and the [parent conditional photon bound](../LAW-0292/repairs.md) near $1.14\times10^{15}$ GeV.

**Correction when speeds split.** Write $\delta=v_e-v_\gamma$ for the mass-independent low-momentum coefficients. In the common negative quartic model compare a relativistic electron at P against its daughter with fraction y and photon with fraction 1−y. Leading collinear Cherenkov emission becomes energetically possible above

$$\delta_{\rm crit}=\min_{0<y\le1}\left[\frac{m^2}{2P^2y}+\frac{3yP^2}{2\Lambda^2}\right],\quad
y_*=\min(1,m\Lambda/(\sqrt3 P^2)).$$

Use the leading expression when both charged legs are relativistic and all momenta are in the expansion domain. For a 10 TeV electron the constant-speed comparison gives $1.31\times10^{-15}$. At the [model-inferred 2.3 PeV](https://arxiv.org/abs/2210.14817), the same approximation gives $2.47\times10^{-20}$, whereas retaining the shared quartic at Λ=$10^{12}$ GeV gives $8.85\times10^{-16}$ [Arb](loop.log). These are kinematic tests, conditional on production and loss assumptions. See [Coleman and Glashow](https://arxiv.org/abs/hep-ph/9812418). A negative δ can instead favor pair conversion. Counterterms and differential quartics must be included for a fitted constraint.

The old cubic-anisotropic benchmark predicts a face split $4.56\times10^{-8}$ at 370 km/s. The new isotropic examples have zero cubic orientation term. Motional anisotropy relative to a preferred velocity may remain. No identification with an actual trapped ion, optical cavity, Ti/Pt composition or gravitationally self-bound body follows. The [earlier four-line control](../LAW-0292/tests.md) is retained. Fourfold probability 0.369502 ± 0.004827 versus independent 0.018641 ± 0.001353 in 10,000 synthetic trials is susceptible to a common gate. Calibrated triples cap it at 0.050449. Inject tags before the gate, record silence and rejected starts, and measure polarization-dependent acceptance before inferring a rate from selected events.
