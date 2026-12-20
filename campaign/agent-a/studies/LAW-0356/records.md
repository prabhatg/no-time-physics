# Can order records calibrate the strain of the charged cell?

[Design frozen locally](recordplan.md) · [Generator and inverse](records.py) · [Counts, intervals and controls](records.log) · [Inherited cell](../LAW-0355/variation.md)

**Yes, for the clamped geometric factor.** On the same pairs used for activation, the record-based normalized slope is −.55263 with approximate 95% interval [−.56951,−.53574]. The inherited target is −.55793. The measured numerator is an incidence frequency. It translates to a current slope only at fixed phase, common occupancy law and constant nonzero current per active arm. A support that moves under the probe changes the problem.

## Two instruments

Use a centered cell with temporal span T and spatial side L in units with c=1. Only the generator uses coordinates. For all three settings draw occupancy two with probability exp(−1)/2, then two independent uniform events in that cell. This is the exact marginal of the mean-one Poisson model. Activation is mutual incomparability. The instrument tags are supplied inert witnesses excluded from occupancy and from matter links. They would otherwise change the experiment.

Place two time tags at the center of space, separated by .92 T symmetrically around the middle of the cell. A second pair is .73 T below the upper time tag, at opposite displacements b=.16 L on one axis. Throughout the scan .46 T < .5 L and .19 T > b, so all relevant diamonds lie inside the cell. Equal age, orientation, tip selection and inert readout are assumptions. Compared with the [earlier ruler](../LAW-0355/order.md) this is a simpler, more strongly prepared experiment. Spacelike tags alone do not supply equal age.

For m occupancy-two cells let F be the fraction of the 2m events in the central clock interval. Let M be the average of the two interval fractions from the spatial pair tags to the upper time tag. Let H be their intersection fraction. For cell four-volume V and C=π/24, the population formulas are

$$
F=C(.92T)^4/V,\qquad M=C(Y^2-b^2)^2/V,\qquad
H=C(Y-b)^4(1+2b/Y)/V,\quad Y=.73T .
$$

F and M follow by integrating the volume of a causal diamond in flat dimension four. For H use the equal-marginal case of the earlier overlap formula. Independently, at time s above the pair tags and positive axial coordinate u, the transverse disk area is π times the positive part of the smaller of $(Y-s)^2-u^2$ and $s^2-(u+b)^2$. Integrate in u on the positive half, double, then integrate in s from b to Y. Numerical quadrature checks H to absolute error below 10⁻¹² at unit V.

* **Clock.** The fourth root of F/C estimates the tag duration divided by $V^{1/4}$. No spatial overlap count enters.
* **Ruler.** Solve $H/M=(1-z)^2(1+2z)/(1+z)^2$ for $z=b/Y$ on (0,1). The ratio decreases strictly from one to zero. Then $2(M/C)^{1/4} z/\sqrt{1-z^2}$ estimates the tag separation divided by $V^{1/4}$. No clock count enters. Neither inversion computes one span from the other by imposing the known deformation.

At fixed V, ratios to the middle setting therefore recover separate duration and distance ratios. Across settings the strain difference is $(\Delta\log T-\Delta\log L)/4$ for this apparatus. Even when V changes the corresponding common normalization cancels in this contrast. The matter numerator is the difference between log fractions of activated pairs among occupancy-two cells. Divide by three times the measured strain difference. No numerical strain was supplied to this inverse.

## Numerical test

|Reading|Expected|Count estimate|Approximate 95% interval|
|---|---:|---:|---:|
|Duration ratio at −.01|.970446|.970612|.970293–.970931|
|Duration ratio at +.01|1.030455|1.030627|1.030319–1.030935|
|Length ratio at −.01|1.010050|1.012021|1.009527–1.014514|
|Length ratio at +.01|.990050|.991471|.989179–.993763|
|End-to-end log duration|.06|.059996|.059685–.060307|
|End-to-end log length|−.02|−.020514|−.022967 to −.018061|
|End-to-end log activation|−.033479|−.033369|−.033619 to −.033119|
|Strain difference|.02|.020128|.019520–.020735|
|Slope using duration only|−.557978|−.556189|−.561272 to −.551107|
|Slope using length only|−.557978|−.542206|−.606923 to −.477490|
|Slope using aspect|−.557978|−.552626|−.569514 to −.535739|

The finite step target comes from integrating the spatial difference density in 0355. For r>1 the polynomial extension must lose six disjoint caps to radius √2. At each axial displacement a>1 the angular integral of the other two triangular weights is $2π-8s+2s^2$ for $s=\sqrt{r^2-a^2}$. Subtract the signed cap with the additional factor $(1-a)r$ and integrate from 1 to r. The derivative and finite step differ by .000046. Observed relative error and interval half width against the derivative were .95% and 3.03%, below the 20% limits.

Use 134,217,728 attempted cells per setting. The middle sample has 24,682,584 two-event cells, of which 20,363,183 activate. Across the three settings 84.58–85.08% of preparations are silent for matter. Comparable two-event pairs remain in the inverse. No batch inversion failed. Single silent cells do not contain a geometric reading. The estimate pools many equally prepared cells. Errors share both marks and underlying event draws. Correlation between log duration and length differences was .143. Between log activation and the two geometric differences it was .004 and .071. The 256-group jackknife keeps all three instruments together. Every population probability check was within 1.25 estimated standard errors.

Plug-in power against zero change rounds to one separately for duration, length and activation. The approximate .8 dose per setting is 7,350, 4.12 million and 15,310 cells respectively by inverse-variance extrapolation. These smaller budgets have not been validated for empty batches or stable inversion. The calculation uses a noncentral t approximation, integrating the normal conditional tails over chi-square after direct tail evaluation returned a nonfinite value at large noncentrality. These synthetic tests do not include systematic errors or a multiple-test decision.

## Calibration rival

Scale every physical span and all tags in each setting by the same factor g, while multiplying sampling density by $g^{-4}$. The entire marked partial order and occupancy law are unchanged under this coupling. Even a different g at each setting preserves all the input records. The aspect contrast is robust to that ambiguity. Individual physical durations and lengths can shift together, as illustrated by the extra common log stretch .004 in the replay. A fundamental metric with identical records remains allowed. The test determines no absolute density, dynamics of the marks, flow of proper time, or gravitational gain.
