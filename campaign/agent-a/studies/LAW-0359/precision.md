# Precision cost of the extra spacelike point and of a proper clock

[Review extension](extension.md) · [Numerical checks](precision.py) · [Upper triangle, endpoints and tails](precision.log)

This is a separate audit of [0358's affine repair](../LAW-0358/subtractions.md) prompted by Agent B. I used the previous source prescription, algebra and scores, then implemented the scalar projection with a fresh root search. The synthetic third matrix uses the same twelve mediators. These results apply to irreducible gapped exchange, with the clamped source convention held fixed. They do not apply to the new open-channel return experiment. No experimental susceptibility was supplied.

## How accurate must the third point be?

Use $B=C(0),F=C(-4),G=C(-2)$ for the nominal measurements, with a full real symmetric six-channel matrix at every setting. Each costs six individual drives and fifteen coherent pair drives. The measured response may include an unknown symmetric affine contact. The spectral support has $16\le m^2\le64$. With $D=(B-2G+F)/8$, its spectral weights are $1/[(m^2+2)(m^2+4)]$ and the contact drops out. The target $Y=C(4)$ satisfies

$$
L=2B-F+35.2D\preceq Y\preceq U=2B-F+48D .
$$

A small improvement in the error propagation matters here. Expand the coefficients of each measurement **before** taking absolute values. In the order B,F,G the lower row is $(6.4,3.4,-8.8)$ and the upper row is $(8,5,-12)$. The previous propagation allowed independent errors in the same F when it appeared twice. For a common deterministic spectral norm error ε on each matrix, subtract $18.6\epsilon I$ from L and add $25\epsilon I$ to U. These bounds admit arbitrary correlations. If only the third point is uncertain use 8.8 and 12 instead. For intermediate budgets simply dot the absolute coefficient rows with the three errors.

Take P and H as midpoint and half-difference of the widened endpoints. For $w=e_2-r e_1$, the interval for $e_0^tYw$ has center $e_0^tPw$ and radius $\sqrt{H_{00}w^tHw}$ by the contraction bound of [0358](../LAW-0358/exchange.md). Find the two slopes where an edge reaches zero. The light and mixed entries stay positive here. Transform each slope to $t r^2/(1+t r^2)$ with $t=2p_{LH}/p_{LL}$ at the reference masses .0656413936337 and 1.25114250128. Only these mass values and the three nominal matrices enter this projection.

|Error model|ε at width .05|Tested ε|Mixed fraction interval|Width|
|---|---:|---:|---:|---:|
|Exact| |0|.446281–.461767|.015486|
|Previous common propagation|.0006991145|.00075|.427780–.480273|.052493|
|Combined coefficients, common|.0007632534|.00075|.429324–.478729|.049405|
|Combined coefficients, common|.0007632534|.001|.423718–.484335|.060618|
|Third point only|.0015998966|.0015|.430096–.477956|.047861|

The widths are numerical **sufficient** budgets at these data. They need not be optimal once the correlation of both endpoints with physical spectra is imposed. An arbitrary cubic $s(s+2)(s+4)P_3$ preserves every calibration and adds $192P_3$ at the target. An unmeasured light cut also voids the weight interval.

**Phase and readout.** Assume real in-phase interference in each pair sum. If a raw squared-drive reading is wrong by at most d, a reconstructed diagonal entry has error at most d and a crossed entry at most $3d/2$. A relative phase offset of at most φ radians attenuates a real crossed entry by at most $1-\cos\phi$ for $0\le\phi\le\pi$. For these generated matrices the largest sum of absolute off-diagonal entries in any row is $R=3.58298342$. A sufficient joint condition is $8.5d+R(1-\cos\phi)\le.00075$ by the symmetric row norm. Splitting the budget equally requires $d\le.00004411$ and $\phi/(2\pi)\le.002302$ cycles. With exact raw gains the phase allowance alone is .003256 cycles. Use an independently justified upper bound on R for other spectra. An absorptive phase can introduce first-order error. Unknown momentum error also needs a separate budget, since an unrestricted contact slope precludes a uniform conversion of setting drift into susceptibility drift. The [pulse readers](records.md) do not supply that budget.

## Two normalized loop probes

For the [preceding cost convention](../LAW-0358/probes.md), numerical phase differentiation at π/2 in U(1) and $2\pi/3$ with eigenangles $(0,a,-a)$ in SU(3) gives gains $2/47$ and $\sqrt3/24$. Divide the cost change by the appropriate gain. Using the same common ε=.00075, the two corresponding $Y_{0j}$ predictions are [1.16425,1.22003] and [1.15191,1.21156]. The generator gives 1.19993 and 1.18932. At $s=-4$ the normalized parent responses are .869895 and .876533. For the generator with no contact, static strain at fixed coordinate wavevector gives signed derivatives +.216967 and +.206345 along the stretched axis, opposite values on the compressed axis and zero with no deformation. This checks $8C'(-4)$ by symmetric differences. Additional slope contacts would contribute. A static metric perturbation relative to fixed sources does not compute radiative gravity.

The SU(3) probe is a singlet loop. There is no derived pion spectrum. Repeating the [earlier pion benchmark and source comparison](../LAW-0358/probes.md#hadronic-benchmark), a .775 GeV phase step yields $6(.1973269804/.775)^2=.388974$ fm², 9.33% below the referenced dispersive .429 fm². A physical pion form factor has a two-pion cut, phase and inelastic channels. Transferring the gapped affine error bar to it has no justification.

## Fixed proper span versus fixed laboratory span

For an inertial chord of proper span τ in flat 3+1 and invariant Poisson density ρ per unit four-volume, the diamond contains $K\sim\mathrm{Pois}(\mu)$ with $\mu=\pi\rho\tau^4/24$. Integrate two cones with spatial sections of volume $4\pi t^3/3$ up to $\tau/2$. Lorentz transformations preserve volume, so the **entire** law of $\widehat\tau/\tau=(K/\mu)^{1/4}$ is independent of rapidity at fixed τ. This also holds jointly for any finite arrangement of marks boosted together, since the disjoint intersection cells have unchanged volumes. A fixed laboratory boundary clipping the diamond can spoil the premise. At fixed coordinate span D, instead, $\tau=D/\cosh\eta$. A given proper count budget then costs density proportional to $\cosh^4\eta$.

For relative tolerance e put $a=(1-e)^4,b=(1+e)^4$. Sum the Poisson masses from $\lceil a\mu\rceil$ through $\lfloor b\mu\rfloor$. With $f(x)=x\log x-x+1$, the Chernoff guarantee $\mu\ge\log(40)/\min(f(a),f(b))$ suffices for ≥95% coverage.

|Tolerance|Pass at μ=10|Pass at μ=100|Pass at μ=1,000|Sufficient μ|
|---|---:|---:|---:|---:|
|15%|.91864|.99999991|> .99999999|26.606|
|5%|.45874|.95286|> .99999999|200.713|
|1%|.12511|.30970|.79402|4,688.817|

At density corresponding to an expected $2^{20}$ events in a unit host and τ=.425, μ=34,210.2016. The 1% failure probability is $1.54\times10^{-13}$ at rest and also at rapidity 26. The latter requires a coordinate span of $4.159\times10^{10}$ host units and access beyond the original unit host. Holding D=.425 instead at rapidity 26 gives μ=$3.73\times10^{-40}$. The finite probability calculations use floating point, with some tails below machine range. The clock assumes a known proper density or external calibration for its units. Neither the boost law nor this duration measurement determines an independent spatial length or rules out a fundamental metric.
