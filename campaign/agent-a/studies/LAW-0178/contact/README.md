# Boundary entropy, a receiver built from reflections and work

**Scope.** Internal physical audit prompted by [B #390](https://github.com/prabhatg/no-time-physics/pull/390). I received [G's covariance, surface code and scores](../surface.py), the [F battery](../energy/README.md), and the [previous fan](../../LAW-0177/gravity/README.md). This is an independent implementation with shared inputs and some known benchmarks. [Locally frozen extension](protocol.md) · [evaluator](audit.py) · [synthetic scores](audit.log). Run `bash replay.sh` with the parent dependencies. There are no laboratory observations.

## Four arms with a real normalization test

**CONDITIONAL G probe.** Use a neutral four-level control on an edge and the same reflection $R=2uu^T-I$, $u=(1,1,1,1)/2$, for both splitter and receiver. This is a proposed implementation using the incidence gate on a control. G has no original matter tags of its own. Supply input tag 0. In branch i apply $\exp(i c j_i\cdot q)$, where c is probe charge and $j_i$ is the unit boundary current around incident face i with the base edge oriented forward. These shifts are transverse because each boundary closes. Mark branch 0 with a phase φ. Return to the same contact for the second reflection, and count all four tag outputs. No elapsed time or length enters. This tests the ideal controlled operation and requires a phase reference, switch, charge calibration, and work source. The zero-charge run tests the receiver without the gauge shift.

By $R^2=I$, $R_{0i}R_{i0}=1/4$ for every i. The branch states have overlap $W_{ij}=\exp[-c^2(K_{ii}-K_{ij})]$ with $K_{ij}=\langle(j_i\cdot q)(j_j\cdot q)\rangle$. For example, with the shared edge along x, the +y current has components $(1-y,x-1,0)$ for unit Fourier phases x,y,z. The −y current is $-\bar y$ times this vector. Average their Hermitian products against $1/(2\Omega)$ over momenta, omitting zero. There are two adjacent faces and one opposite face relative to each tag. With $s=2W_{adj}+W_{opp}$,
$$
P(0\mid c,\phi,\text{prepared})=\frac{4+2s(1+\cos\phi)}{16},\qquad
V=\frac{s}{2+s}.
$$
The other three probabilities follow by using their own row of R. The calculation checks all four at 32 phases per charge and size. Every ideal preparation gives one output, with no silence, discard, failure or revocation. There is no claim about the number of physical preparations required to resolve a small difference.

| c on 128³ | Adjacent | Opposite | Maximum return | Minimum return | Visibility |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | .25 | .6 |
| 1 | .04026067 | .03754612 | .279516864 | .25 | .055743010 |
| 2 | .00000262739 | .00000198729 | .250001811 | .25 | .00000362102 |

**REFUTED neutral forecast.** I predicted unit contrast. Individual amplitudes are balanced but the marked arm faces three unmarked arms. Full contrast requires an additional operation. For example, reducing each unmarked transmitted amplitude to one third and routing the balance to other ports gives $P_0=(2+2\cos\phi)/16$ in the neutral control, now with a lower maximum. Another rival, reading the tag without the second reflection, gives 1/4 at all phases. This needs no change to the gauge state. The gate choice matters. The two-branch one-square comparison in [the phase test](../transfer-report.md) and the LAW-0177 fan are different observables. Autonomous availability of a controlled displacement remains open. The [finite battery obstruction](../battery.md) applies to each nontrivial branch.

## G boundary entropy with canonical probes

**VERIFIED in the stated subsystem.** Take every second site in both directions on one yz plane of an even L cube. Form a canonical pair using the oriented elementary yz plaquette boundary divided by two as the common smearing of q and p. Disjoint edge supports, unit norm and vanishing divergence make these pairs canonical even after projection. This selects $L^2/4$ physical oscillator modes. It defines a subsystem of the full pure vacuum. It does not partition space into two half-volumes.

Write $d=|1-y|^2+|1-z|^2$ and $t=(d+|1-x|^2)/16$. For each coarse planar frequency average the four transverse aliases (independent sign flips of y and z) and all x with additional weight $d/4$. These weights average to one. Each Fourier block of the restricted covariance is
$$
 \begin{pmatrix}Q&P\\P&P\end{pmatrix}
 =\left\langle\frac{d}{8\Omega}
 \begin{pmatrix}1&t\\t&t\end{pmatrix}\right\rangle,
 \quad \Omega=\sqrt{t(1-t)}.
$$
Use the continuous zero value of the weighted integrand at zero. The symplectic eigenvalue is $\nu=\sqrt{P(Q-P)}$. Each unsmeared block has determinant 1/4. Strict concavity of log determinant on positive matrices gives $\nu>1/2$ for the mixture since varying x changes the block on positive weight. With $n=\nu-1/2$, diagonalizing a one-mode Gaussian gives geometric number weights with mean n and entropy $(1+n)\log(1+n)-n\log n$. Sum over all real degrees of freedom, equivalently the full coarse Fourier grid once. Bounded continuous weighted integrands give a positive finite limiting mean by Riemann sums. The independent dense restriction at L=8 agrees on the symplectic spectrum within 1e−11.

| L | Modes | Total nats | Nats per selected mode |
|---:|---:|---:|---:|
| 8 | 16 | 1.84079 | .11504907 |
| 32 | 256 | 29.52766 | .11534242 |
| 64 | 1,024 | 118.11157 | .11534333 |
| 128 | 4,096 | 472.44652 | .11534339 |

The count scaling survives for this G subsystem. The old 2.10565 nats per three-factor fan arm has no universal transfer here. G is Abelian only, with different registers and a different vacuum. No area in meters appears. The commuting normal-flux records have a separate differential entropy sensitive to the choice of units.

## G heat comparison

**REFUTED in scope.** For electric flux normal to the same plane, project the transverse p covariance onto x. Its planar eigenvalue is the x average of $t d/[2\Omega(d+|1-x|^2)]$. The uniform mode is fixed. With $s_0=1/(4\pi)$, trial scaling a, sum over positive eigenvalues λ,
$$
 D(s)=L^{-2}\sum e^{-sa\lambda},\quad C=-\tfrac12 L^{-2}\sum E_1(s_0a\lambda),\qquad W=2+12C.
$$
At L=128 and a=1 the result is $D_0=.97907404,C=-1.73168516,W=-18.78022$ versus targets $1,-.5,-4$. This inherits the regulator and subtraction. G has one normal slot per primal site. The LAW-0177 value −.07856 depended on another imposed density and star covariance.

For each tested L, increasing a raises C strictly and lowers D strictly. At the first admissible $C=-.505$, D is already below .74 at all five sizes. Thus no positive rescaling reaches joint 1% agreement at that density. Even allowing a common extra density multiplier, a simultaneous fit at L=128 (a=32.835, density 1.905) gives $D(2s_0)=.57765$ against .5. This second test rejects that fit. We have no global uniqueness proof for two free parameters. All special-function calculations here are floating point, without interval certification.

## F battery and entropy accounting

**CONDITIONAL extension.** Keep F separate. Replace its full launch swap by a rotation on the same degenerate singlet span to prepare $\sqrt{1-u}|1,0\rangle+\sqrt u|0,M\rangle$, battery first. The extra angle is supplied. Both terms have U(1) cost 4, total gauge charge zero. Mean battery and field energies are $4(1-u),4u$. Thus $dE_F=-dE_B=4du$. A field-only bill misses the source. For $0<u<1$ both marginals have entropy $h(u)=-u\log u-(1-u)\log(1-u)$. Both first variations are $\log[(1-u)/u]du$, equal to their individual modular variations. At u=.25 both have .56233514 nats and slope log 3. Total entropy is zero because mutual information is $2h$. Dephasing the launch leaves the two local bills unchanged while mutual information and joint entropy are now each h. A reverse rotation returns the coherent preparation to the excited battery with probability one versus $(1-u)^2+u^2=.625$ after dephasing. Reversal requires control of the flag and reservoir.

In an energy first law the battery contributes work through its energy. A subsystem entropy balance must include battery entropy and correlations. Neither variation establishes a physical heat $T\,dS$ without additional thermal assumptions. Exact Z3 tests include three elementary no-go checks, the monotonic heat implication given numerical bounds, and a satisfiable attenuator rival. They do not certify Gaussian theory or the special-function inputs.
