# Three ways to test the response

## 1. Free fall with existing instruments

First choice for the proposed force, at zero incremental equipment cost. [The published-summary comparison](fall.md) already rejects its specified strength. A new balance at that strength has little scientific value. An independent analysis could fit the signed orbit modulation in the Ti/Pt channel with the Pt/Pt null channel, preserving the thermal and transient masks and calibration uncertainties. No raw-data claim here.

## 2. A physical clock and free-fall experiment

Exploratory proposal for an existing optical clock and atom-interferometry facility. Can two clocks drift while every body still falls the same way? Use the **same internal levels** in the clock and the fall test. For each transition $j$ from ground state $g$ to excited state $e$ let $r_j=(m_e-m_g)/m_e=h\nu_j/(m_e c^2)$. For a single local field $u$ and $q_i=\partial_u\ln m_i$ the gap charge is

$$
q_{\nu,j}=q_{g,j}+(q_{e,j}-q_{g,j})/r_j .
$$

In a slowly varying static field the signed vertical acceleration is $a_i=-\partial_z\Phi-c^2 q_i\partial_z u$. So a comparison of local frequency ratios at two heights obeys

$$
-c^2\Delta\ln(\nu_1/\nu_2)=\int_{z_1}^{z_2}
\left[a_{g,1}-a_{g,2}+\frac{a_{e,1}-a_{g,1}}{r_1}
-\frac{a_{e,2}-a_{g,2}}{r_2}\right]dz .
$$

The common metric redshift cancels. This consistency relation tests conservative mass and gap coupling at leading weak-field order, without fitting the scalar profile. It also works for a fundamental metric. Related precedents include [redshift and free fall](https://arxiv.org/abs/1009.2485), [miniature clock networks](https://doi.org/10.1038/s41467-023-40629-8) and [clock interferometry](https://doi.org/10.1007/s44214-024-00049-1).

Compare Sr and Yb clock transitions locally at two stations, exchange the clock ensembles or alternate heights, and determine the baseline independently by round-trip optical ranging. Alternate ground and excited free launches in the same region. Reverse the momentum kick, swap launch order and map gradients at intermediate heights. Bound wavefront error, initial velocity and position differences, light shifts, magnetic gradients, blackbody shifts and excited-state decay before unblinding. Compare the closure residual with a propagated covariance including shared ground samples. A reproducible failure after controlling these effects rejects this minimal conservative explanation. A null in both channels cannot select a metric origin.

**Feasibility limit.** Over 10 m a 1% difference in redshift response gives about $1.1\times10^{-17}$ in the clock ratio. If localized to one gap with $r\sim2\times10^{-11}$ and equal ground accelerations, it requires resolving roughly $2\times10^{-13}$ of Earth gravity between the two internal states. A one-sided .01 test at .99 power for that sign needs combined standard error below $4.3\times10^{-14}$ in the equivalent acceleration fraction. The inverse gap weighting makes this very demanding. No achieved precision or fixed amplitude follows from H9. Pursue as a facility collaboration after an error audit. A credible build cost requires an inventory and site quote.

## 3. An accessible test of reciprocal feedback

Budget estimate $100–500 incremental for boards, converters and components assuming a bench supply, computer and oscilloscope. This is a mechanical or electronic analogue. Its signals do not measure gravitational propagation.

![Model prediction for transit and reciprocal force](response.svg)

Use two periodic chains of coupled oscillators on a real-time processor with a physical slow oscillator or an instrumented analogue integrator for $x$. Use unit spacing and Hamiltonian per fast chain $\sum_n[p_n^2/A+B(y_{n+1}-y_n)^2]/2$. Set $(A,B)=(T,K)$ or $(K,S)$ from the [two-channel solution](theory.md). The mode frequency is $2|\sin(k/2)|\sqrt{B/A}$. A common narrow band on the same lattice cancels its dispersion factor in the ratio. Verify this by doubling chain resolution at fixed physical wavelength and reversing propagation. Measure the slow-port force from $-\partial_x H$ at fixed canonical coordinates, including both inertia and stiffness terms. Monitor actuator power independently.

1. Use zero pump and small known pump increments to calibrate the slope of squared speed, $2d^2$. Lock gains before revealing the test settings. The benchmark slope is .5. Use a second acquisition path to measure travel time between taps by pulse correlation and a phase sweep. Reject clipping, phase-wrap ambiguity or sideband overlap under fixed rules.
2. At fixed slow coordinate .25, the predicted transit ratios are **.932630** and **.939792**. The unsplit control gives unity. Randomize paired control and test order in 24 independent reset blocks. Use only the first mode for the primary call. Declare the split if mean ratio is below .966315. Under the [locked](gate.md) conditional independent Gaussian model with block SD ≤.04 and aggregate absolute bias ≤.005, the worst conditional tail is .0002214. With joint completeness ≥.998 and otherwise no call, unconditional size is ≤.000222 and power ≥.997779. Audit these assumptions on controls or report inconclusive. This threshold separates the two specified responses only.
3. With slow motion relative to the carrier, action $I=E/\omega$ is conserved to adiabatic order. The averaged force in units of $I\omega_0$ is $-dc/dx$. At .125 it is (−.28914, −.25667), at .25 (−.32709, −.26090). Vary the carrier-to-pump frequency ratio to check convergence. A driven imitation with disconnected force port can match transit but has zero reaction.
4. Release the pump from rest at .25. For normalized energy $v^2/2+(x-.25)^2/2+.02c(x)$, initial accelerations are −.006542 and −.005218. At slow time $\pi$ the predicted coordinates are .236993 and .239569. [Simulation](bench.py) conserves averaged energy within $10^{-10}$ over one period [in the sampled run](bench.log). Check the sign and action scaling with attenuated inputs and measure damping separately. A passive implementation of the same Hamiltonian reproduces all these readings.

### The ambiguity left by LAW-0444

Use a second reciprocal circuit for a spatially varying lapse $1+Q_k\cos(k\theta)$ coupling to a mixed local operator $F=y_1^2y_2^2$ with harmonic amplitude $f$. Adding $\epsilon\partial_\theta^2 F$ to the density is invisible to constant and linear profiles for compact support with vanishing boundary terms. On the ring use periodic harmonics. Before calibration the gain is $1-\epsilon k^2$. Normalize at $k=1$ only.

$$
H_k=P_k^2/2+\omega_k^2Q_k^2/2+g_kQ_k f,\qquad
g_k=(1-\epsilon k^2)/(1-\epsilon).
$$

Independently drive both ports with opposite signs in turn. Measure slopes of the forces $-g_k f$ and $-g_k Q_k$, then release the source. Eliminating the static coordinate gives $-g_k^2 f^2/(2\omega_k^2)$, within a small-amplitude regime stabilized by the rest of the apparatus. At $k=2$, $\epsilon=0$ and $1/8$ predict gains 1 and 4/7 and normalized static exchange 1 and 16/49. Use a calibrated source stiffness at each harmonic. **Both are reciprocal.** Conservation and reaction alone leave the coefficient free. This distinguishes a spatially varying coupling from a true composition-dependent monopole force.
