# Does varying one metric twice measure stress noise?

[Design before scoring](hessplan.md) · [Independent calculation](hessian.py) · [Results](hessian.log) · [Earlier edit test](../LAW-0356/curvature.md)

**A one-metric Hessian alone does not determine the symmetrized connected fluctuations.** On the selected ensemble one derivative is well defined after specifying the source, density and transported boundaries. At second order the contact term and the measure matter. Two local extensions below give identical first and second variations, yet their trace response fluctuations have different scaling exponents.

## Fixed order and variable occupancy

Take a local log four-volume change s, so a uniform Weyl rescaling in a four-cell multiplies each proper span by $\exp(s/4)$. Consider independent unit cells with fixed conformal shape, common transported marks and no action links across cells. The source is constant per cell, with its values sampled from a smooth profile. Equivalently the cells are separately prepared probes. This is not a calculation of smooth within-cell gradients, the action of a physical interface between cells, or the full ten components of a metric response.

Let $I=1$ only for two incomparable points. Use $g=\log(47/45)$ as the relative matter action on activation, $p=781/840-\pi/30$, and $P=p/(2e)$. At fixed order a conformal change preserves the gate and the action $S=gI$, so every pathwise derivative vanishes. At fixed proper intensity with resampling let $\nu=e^s$. The probability of activation is $a(s)=p\nu^2 e^{-\nu}/2$. The mean action Q and the negative log of the mean weight W are
$$
Q(s)=ga(s),\qquad W(s)=-\log[1-(1-e^{-g})a(s)] .
$$
At zero source $a'=P$, $a''=0$. Put $Z=1-P(1-e^{-g})$ and $h=1/Z-1$. Then $Q'=gP=.00659921$, $W'=h=.00649976$, $Q''=0$, $W''=h^2=.00004224691$. In contrast the variance of the action mark gI under the original ensemble is .000243418. A volume rather than log-volume derivative even changes the second derivative by minus the first at unit volume.

Generally write the sampled weight relative to a fixed measure as $e^{-K_s}$, where $K_s=S_s-\log(dP_s/dP_0)$. In this classical ensemble
$$
 W_{ij}=\langle K_{ij}\rangle_{\rm tilt}
 -\mathrm{Cov}_{\rm tilt}(K_i,K_j) .
$$
The first term is the direct second variation, often called a seagull or contact term. For this resampled cell $K'=1-n$ and $K''=1$ at zero, with n the count. Thus $W''=1-\mathrm{Var}_{\rm tilt}(n)$. Neither the variance of gI nor its presence as a count score makes it the pathwise metric response. For a quantum Hamiltonian the corresponding equilibrium derivative also involves imaginary-time correlations. A real-time symmetrized kernel requires the state, dynamics and operator definition.

## Rivals matching both Hessians

For each cell add an independent prepared Gaussian register $\epsilon_i$ with unit variance, common to both rivals. Let $D=1$ or the dimensionless second difference $\Delta_0-\Delta_1-\Delta_2-\Delta_3$ with full halo. Put $u_i=(Ds)_i$, $\widetilde P=P e^{-g}/Z$ and
$$
 S_i(s)=gI_i+g\epsilon_i u_i+
 \tfrac12 c (I_i-P)u_i^2,\qquad
 c=\frac{g^2}{\widetilde P-P}=-.34297617 .
$$
These are explicit *extra* couplings to a background source, including a tuned signed contact. The registers can be present but uncoupled for the bare control. No large-field stability or microscopic origin for that contact is assumed. The Gaussian integral is finite for each finite imposed source.

Under the original preparation, the added linear term averages to zero and the contact has zero expectation at zero source. Under the tilted preparation, integrating the register gives a factor $\exp(g^2 u_i^2/2)$. Its second derivative cancels the tilted contact expectation $c(\widetilde P-P)=g^2$. Consequently both Q and W match their bare values, first derivatives and Hessians for arbitrary profiles, even when $P_s$ varies. Terms involving derivatives of $a(s)$ in the added quadratic term begin at cubic order. Mixed scores with the linear term vanish by the zero register mean. Central difference tests at the two stated steps verify this scalar cancellation, and composition with D gives the full bilinear statement.

For the physical reading hold the record fixed in the two branches of one trial. The extra trace response is $T=gD^\top\epsilon$ at zero source. Its symmetrized connected kernel is exactly $N=g^2D^\top D$. For commuting records this is also the mixed derivative of $\log E\exp(i S[s_+]-i S[s_-])$ at zero. A direct quadratic contact has no mixed derivative between the two histories. No identification of N with a one-metric free energy is needed. A reader with access to the registers or to these two-branch records can distinguish the models.

This only shows non-identification given the one-metric data. A specified microscopic operator and known contact can eliminate some rivals. The white scalar is not a conserved relativistic vacuum stress. The wave-operator trace can be realized in a linear flat-space conserved improvement proportional to $(\partial_\mu\partial_\nu-\eta_{\mu\nu}\Box)\epsilon$, whose trace is $-3\Box\epsilon$. An uncoupled register has zero noise and also admits conservation. This does not supply a positive-spectrum Lorentzian quantum theory of the fluctuating apparatus. The cells have a preferred frame. No inference of a scalar cosmological amplitude follows.

## Nested smooth readings

In unit cell coordinates let $w_L$ be a normalized product of four Gaussians of width L, truncated at ten widths. Use $L=4,8,16,32$ with common center and one realization across widths. The exact covariance is $g^2\langle Dw_L,Dw_{L'}\rangle$. If G denotes the inner product of the two one-dimensional profiles and K that of their second differences, the two covariances are $g^2G^4$ and $4g^2KG^3$. The distinct-axis cross terms cancel because the four signs sum to −2 and their squares sum to four. The script samples this joint normal law rather than generating a four-dimensional register array.

|Extra response|Deterministic RMS exponent, 4 to 32|Fitted exponent and simultaneous 95% range|RMS at width 4|Relative visibility example|
|---|---:|---:|---:|---:|
|White|2.000000|1.9931 [1.9666,2.0196]|.00021628|.976883|
|Wave derivative|3.993857|3.9996 [3.9731,4.0262]|.00002311|.999733|

For 4,096 preparations per rival with known zero means, each endpoint sum of squares divided by its true variance is chi-square with 4,096 degrees. Allocate .05/8 to each tail of four marginal checks. The log slope radius is $\log(q_{\rm high}/q_{\rm low})/(2\log 8)=.026546$. Simultaneous coverage is at least 95% even for correlated endpoints. Since the two expected exponents differ by more than twice the radius, rejecting a wrong specified exponent outside the interval has power at least .95 in this Gaussian design. Arb encloses the deterministic lattice exponents to radius below $10^{-30}$ before display rounding. The generated data and quantiles use floating point.

At physical width R much larger than cell length ℓ, identify the trace reading in action-density units as $T/\ell^4$. For normalized four-dimensional Gaussian averaging the leading RMS is $g/(4\pi\ell^2 R^2)$ for white noise, and $\sqrt{3}\,g/(4\pi R^4)$ for the wave derivative. The latter follows from Gaussian wave-vector weighting with mean square of $(k_0^2-\mathbf k^2)$ equal to $3/R^4$. The white coefficient diverges as ℓ shrinks at fixed R and fixed dimensionless coupling. The derivative term remains finite. The assigned normalization controls that limit. No empirical UV scale was measured.

For the visibility example assign a detector phase difference of 1,000 radians per unit dimensionless window reading. The Gaussian characteristic function gives $\mathcal V/\mathcal V_0=\exp[-10^6\mathrm{Var}(T[w_L])/2]$. This is a direct phase probe, without gravitational transfer, with an imposed coupling and no other decoherence. Its gates and spatial profiles are supplied inputs. A metric giving the same records remains compatible.
