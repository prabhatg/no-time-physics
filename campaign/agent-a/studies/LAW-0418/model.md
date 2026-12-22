# What can an intervention decide?

The [locked rule](protocol.md) makes two nontrivial commitments. The same mark affects light and matter. A probe stores the past marks from its own preparation onward. Losing either commitment can eliminate the proposed cross signal.

## From contact counts to a residual

Use a synchronized layer index in a preferred laboratory frame. Each layer carries an independent sign σ with equal probabilities and an independent uniform direction n in three dimensions. The tensor M=σnnᵀ is common to the stations. For a clock let m=tr(M)/3, and for a ray of unit direction d let m=dᵀMd. A probe of age j adds

$$
 t_P\left(1+\frac{g}{j}\sum_{i=1}^{j}m_i\right)
$$

to its phase time. A fixed axis and its reversal have the same projection. For general paths project the running tensor at the current direction. At |g|≤1 the increments are nonnegative. Global correlations can be prepared in advance without transmitting settings. This requires shared information and a layer schedule. No relativistic law that generates either has been established.

A clock reports accumulated phase divided by angular frequency. Length is c times calibrated one-way phase time. Neither a photon proper time nor a mechanical displacement follows. For N contacts, T=NtP and A=g². Interchange the sums. Fluctuation weights are $w_i=H_N-H_{i-1}$, with H the harmonic numbers. Their sum is N. Increasing N by one adds 1/(N+1) to every old weight and introduces that weight once more, so the sum of squares is $2N-H_N$. At N large the weight approaches $w(u)=-\log u$ in mean square over fractional birth age. This follows by harmonic integral bounds away from zero and domination by $1-\log u$ near zero.

Prepare one long probe and two fresh probes in succession. Use identical physical endpoints and identical propagation for the two alternatives. Subtract both short records from the long one. The integer version uses separate harmonic weights in each segment. In the continuum the difference is $D_p=w-R_pw$, where R rescales w to each of the two pieces as in [the bound](gap418.md). The mean cancels. For a fractional split p the remaining squared norm is

$$
 V_p=p[\log^2 p+2\operatorname{Li}_2(1-p)].
$$

The log singularity is integrable in power. No observation requires sampling at Planck frequencies. The extrapolation from fractional age to very many layers is an assumption about dynamics.

## Joint prediction in seconds

Rotational invariance and unit norm give the fourth moment of n as the sum of the three products of Kronecker deltas divided by 15. This fixes the matrix Q of one-layer covariances,

$$
 Q_{de}=(1+2(d\cdot e)^2)/15,\qquad Q_{dC}=Q_{CC}=1/9.
$$

For equal windows, multiply Q by $A t_P T V_p$ for the residual covariance. For any two different windows replace $T V_p$ by the integral of their product in laboratory seconds, including all offsets and instrument filters. Positivity of the cross signal only follows for positive overlap. Perpendicular optical differencing gives variance coefficient 4/15 and **zero** cross with a scalar. A standard differential-arm instrument alone cannot measure the clock-link correlation. A single link gives intrinsic correlation $\sqrt{5}/3$. With three mutually perpendicular matched links the four outputs have rank three and obey $D_x+D_y+D_z=3C$ sample by sample before noise. A height change must preserve that prediction after proper-rate correction under the synchronous approximation.

For continuously sliding preparations at frequencies well below the layer rate use the one-sided cross spectrum. With $x=2\pi fT$,

$$
 F(x)=\int_0^1 w(u)e^{-ixu}du
 =[\operatorname{Si}(x)-i(\gamma+\ln x-\operatorname{Ci}(x))]/x,\quad F(0)=1,
$$
$$
 B_p(x)=F(x)-pF(px)-(1-p)e^{-ipx}F((1-p)x),\qquad
 S_{ij}=2A t_P T^2 |B_p(x)|^2 Q_{ij}.
$$

The matched cross is real, vanishes at DC and is positive where the filter is nonzero. Integrating over positive frequency recovers the covariance. Unsplit probes use F. A stroboscopic record needs alias and dead-time treatment. [Exact sums and independent quadrature](c418.log) test these normalizations.

## What can match?

* **Additive geometry, independent instruments.** An arbitrary common additive phase a+b cancels for matched events even if the metric varies. End-point oscillators telescope. After this cancellation independent centered clock and ruler noises have zero cross under separate deterministic gains, offsets and linear filters. [Lean](Work.lean) reduces the finite-bin claim to diagonal mark covariance, nonzero weight energy and zero residual cross. The positive covariance thus refutes this *joint set of assumptions*. Unequal trajectories, unmatched sensitivity, channel mixing, adaptive gains, environmental couplings or residual common noise break the premise.
* **Shared disturbances.** A scalar of variance 1/9 plus an independent traceless tensor with covariance $Q_{de}-1/9$ reproduces all second moments after the same filtering. The latter kernel is positive because it is the covariance of the traceless projection of M. An instrument can also couple to one common field with different responses. Agreement with the trace rule alone is insufficient.
* **Fundamental spacetime with probe memory.** Prearrange the very same marks in ordinary spacetime and implement the register locally at each preparation. Couple a mode via $H_j=\hbar\omega g\bar m_j\hat N$ in addition to free evolution, or use an excited-state projector for a clock. The sign convention can be fixed with a phase injection. The interaction conserves occupation. The control and preparation may do work. Match all readout kernels, selection rules and random choices. Conditioned on any past transcript, the next update and response then have identical distributions, even for adaptive settings. Induction gives likelihood ratio **1** on every supported transcript and power equal to size. This is a counterexample to unique identification, with explicit physical costs. It supplies a preferred synchronization, information storage and local interactions. Its joint law is stronger than a Gaussian fit. An ordinary passive phase field without the register cancels.

The model supplies 1 new adjustable noise normalization A, fixed at 1 for the primary forecast, and 0 new fitted numbers for that forecast. Counting the supplied scale tP and conversion c gives **3 inclusive numerical inputs** under this convention. The dimension, equal-sign probabilities, spherical law, shared layers, aging kernel, projection, reset convention, speeds and reference frequency calibrations are exposed assumptions. Counting 3 does not price these structural choices or the separate instrument and cosmology inputs. One conditional joint response family, zero unconditional physical constants derived. In spectral fits the Fisher rank is one for A when the template survives projection. In (g,tP) only the product g²tP is identified in this limit, with zero derivative in g at zero. The sign is unidentifiable. Free common power with identical shape or arbitrary shared readout leaves rank zero for the attribution. A relative gain times A also has rank one absent calibration. Independent shape columns add rank only when linearly independent. The two ontological labels have no statistical separation.
