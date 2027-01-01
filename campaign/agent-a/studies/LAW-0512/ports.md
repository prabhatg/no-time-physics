# A closed device, an outgoing record and a test with no arrival-time measurement

[Decision before scoring](gate.md) · [Scattering and pulse evolution](ports.py) · [Checks](ports.log) · [Absorption experiment](loss.py) · [Design results](loss.log) · [Measured passive ring](passive.md) · [Pumped device](circuit.md)

## The precise question

Suppose a device is prepared with an empty interior. A single excitation scatters, the interior becomes empty again and a detector at one of three ports can fire. Is any orientation of the interaction identifiable without resolving intermediate states or timing an arrival? Yes, with a specified apparatus. Does the output record imply a unique temporal sequence of microscopic occupations? No.

If two hypotheses give the *same joint output state* on all accessible systems and references then every measurement has identical statistics. With equal priors the best success probability is $1/2+\|\rho_1-\rho_2\|_1/4$. More strongly, equal channels on all inputs including references make any downstream adaptive test blind, by induction over trials. Equality of individual reduced states is insufficient. Two Bell states can have identical marginal states and orthogonal joint states. If an experiment can insert an intervention before reset, it probes a larger process, and equality of the unperturbed output channel alone need not survive. These are statements about the observer, not a choice of interpretation of quantum mechanics.

The following model tests *internal reset* only. Even a port label is a physical difference in final records. The incoming energy distribution, orientation of the labeled ports, incoming boundary condition and calibrated coupling scale are supplied. A trial must be separated from the next or resolved by another label. An asymptotic scattering state does not provide a physical stop flag.

## Static rivals

Take a Hermitian matrix H of three modes with one independent broad, flat continuum at each mode. Work in the one-excitation sector with $\hbar=1$. E is an angular-frequency detuning from a common carrier. Elements of H and positive port amplitude half-widths $\gamma_j$ use the same units. Write

$$
W=\operatorname{diag}\sqrt{\gamma_j},\quad
G=(E-H+iWW^\dagger)^{-1},\quad S=I-2iW^\dagger G W .
$$

The frequency-independent direct path is the identity at the calibrated port planes. This is the lossless coupled-mode approximation with no extra prompt mixing. Positive damping of every internal mode excludes a persistent dark amplitude. The port dynamics preserve the norm of the total excitation. A static bias may break time reversal. A driven frequency converter also requires a pump-work account, as in [the independent review](circuit.md).

With $H\mapsto H^*$ all internal eigenvalues and node populations agree for **every real diagonal potential**, including independent changes on the three sites. Every pairwise hopping magnitude, isolated single-link transfer strength and reflection amplitude agrees. This follows from conjugation of internal eigenvectors and transposition of the open resolvent. The predicted S becomes $S^T$. The complete static *port matrix* was deliberately not included among the equal calibrations. A directional power measurement is already sufficient to distinguish the rivals. A coherent one-port probe without a reference sees identical reflection. For two ports unitarity forces $|S_{21}|^2=|S_{12}|^2$. A phase comparison, unobserved loss or a third channel evades the two-port statement.

## A relation between directional power and dwell time

Define the oriented product $J=\operatorname{Im}(H_{21}H_{32}H_{13})$, the signed output contrast $D=|S_{21}|^2-|S_{12}|^2$ and the Wigner–Smith matrix $Q=-iS^\dagger\partial_E S$. A choice of port numbering fixes the sign. Rephasing the local modes does not change J. This comparison uses the static phases in a loop rather than assigning times to virtual hops.

Set $z_3=E-H_{33}+i\gamma_3$. The numerator of $G_{21}$ is $z_3 H_{21}+H_{23}H_{31}$. In the reverse numerator the hopping elements are conjugated and $z_3$ stays fixed. The difference of squared numerator magnitudes is $-4\gamma_3 J$. The same identity holds cyclically. With $L=E-H+iWW^\dagger$,

$$
D=\frac{-16\gamma_1\gamma_2\gamma_3 J}{|\det L|^2}.
$$

Differentiation and $G-G^\dagger=-2iG^\dagger WW^\dagger G$ give $Q=2W^\dagger G^\dagger G W$, a positive Gram matrix. Its determinant is $8\gamma_1\gamma_2\gamma_3/|\det L|^2$. Thus in this model

$$
\boxed{D(E)=-2J\det Q(E)}.
$$

The sign cannot switch with detuning alone in this lossless three-mode model. Changes of diagonal potential or loading can change the size while leaving the ratio fixed. For $J\ne0$,

$$
\frac{\operatorname{tr} Q}{3}\ge \left(\frac{|D|}{2|J|}\right)^{1/3}.
$$

This follows from AM–GM on the three proper delays. It is a lower bound on mean delay **given** an independently known coupling scale. The dimensionless product cannot establish seconds. Adding an incoming plus outgoing common travel time τ multiplies S by $e^{iE\tau}$ and adds $\tau I$ to Q. At the matched example below, τ=1 would turn the predicted contrast 1 into an impossible 13.5 if left uncorrected. A propagation path and a storage interval therefore cannot be equated. Unknown dispersive reference planes, direct routing or gain invalidate the unqualified test.

## A route using only intensities and a calibrated sink

This exploratory extension avoids measuring the frequency derivative of a phase. Introduce a known equal extra amplitude loss $\eta>0$ on each internal site, leaving H and port couplings fixed. With $G_\eta=(L+i\eta I)^{-1}$ and the corresponding $S_\eta$, define

$$
R_\eta=\frac{I-S_\eta^\dagger S_\eta}{2\eta}
=2 W^\dagger G_\eta^\dagger G_\eta W .
$$

The equality follows by expanding the product. In the cofactor, only the width of the unused third site enters the odd term. Thus **at finite absorption**, without extrapolating to zero loss,

$$
\boxed{D_{21}(\eta)=-2J(1+\eta/\gamma_3)\det R_\eta}.
$$

Use the complementary port for the other two pairs. The normalized cyclic contrasts must agree. All three vanish when the loop product is real, i.e. J=0. Both sides can be estimated with different observations. If J is unknown, calibrate the common factor at one detuning or one sink setting, then hold it fixed. At a zero contrast the ratio is poorly conditioned. Fitting it separately at every frequency destroys this test.

Prepare three single inputs and, for each unordered pair, $(e_i+e_j)/\sqrt2$ and $(e_i+i e_j)/\sqrt2$. For each preparation record the fraction of incident power missing from all three output channels, including reflections in the collected power. For $A=I-S_\eta^\dagger S_\eta$ the first three readings give $A_{ii}$. The sum-state reading minus the diagonal mean gives $\Re A_{ij}$, and the diagonal mean minus the quadrature reading gives $\Im A_{ij}$. Divide by $2\eta$ and take the determinant. The procedure uses an interferometric phase reference and a loss standard. It requires no trigger on an intermediate hop or synchronized arrival counters. Detector inefficiency masquerades as absorption. An uncalibrated sink invalidates the test. A photon deposited in a sink can leave a record in its environment.

**Numerical design.** Take unit widths, zero detunings and $H_{21}=H_{32}=1,\ H_{13}=-i$. At E=0 and η=.25 the predicted contrast is **.614900**. The nine missing fractions are either .359452 or .219178. Independent input batches give forward .622586 and reverse .007686. For independent binomial outcomes, with n trials for each of the nine loss and two transfer measurements, the first-order residual SE is $1.28713/\sqrt n$. With critical 3.07809 and 90% design power, resolving .10 requires about **3,149 trials per setting**, 34,639 total. This approximates local power assuming the same variance at the alternative, negligible determinant bias, independent known widths, calibrated J and no technical noise. A 1% common missed-output fraction alone shifts the residual by .05445. Integrate the frequency-dependent model over a measured probe spectrum for broad pulses. A determinant of averaged measurements need not equal the average determinant.

## What a fourth state can hide

Couple additional lossless states with Hamiltonian B through V to the three contacts. Away from a pole, eliminate them to get $H_{\rm eff}=H+V(E-B)^{-1}V^\dagger$ and $M=I+V(E-B)^{-2}V^\dagger$. The contrast uses the effective loop product $J_{\rm eff}$ while the derivative matrix gains the metric M inside its Gram product. Therefore

$$
-\frac{D}{2\det Q}=\frac{J_{\rm eff}}{\det M}.
$$

For one mode coupled at a single contact only, the added term in H is diagonal. Then $\det M=1+|v|^2/(E-e)^2$. With $v=.6$ and $e=.43$, the carrier can be matched exactly by shifting the bare diagonal. At E=0 the normalized ratio is reduced to .33933 of its previous magnitude. For the same matched rival, **selectively** absorbing only at the visible contacts leaves the carrier response identical even at finite sink strength. Uniformly absorbing the hidden mode too gives measured D=.45125 but the three-state formula would give 1.10788 at η=.25. Coverage of the sink is a physical assumption.

**Exact false negative.** Let the three oriented hoppings be $i,i,-i$ and couple one hidden level to all three sites with $V=\sqrt3(1,1,1)^T$. With $x=3/(E-e)$ the numerator becomes $\operatorname{Im}[(x+i)^2(x-i)]=1+x^2$. The rank-one determinant is also $1+x^2$. The contrast-to-determinant ratio is identically the three-mode constant at regular energies. So a constant ratio cannot certify the absence of memory. This rival need not match every other datum. The pole-count control $\int \operatorname{tr}Q\,dE/(2\pi)$ gives 4 rather than 3 here. In the ideal flat-band model $\det S=\det L^\dagger/\det L$ on the full space, with the obvious rectangular W. Every coupled lower-half-plane pole contributes one turn of the unwrapped phase. Dark states cancel and the integral needs the full band and deembedded delays. A finite scan cannot certify the absence of distant states.
 
A finite-band check on that same masked example also succeeds in the simulation. With unit widths, e=.43, zero bare contact diagonals, E=0 and η=.25 on all four sites, the measured contrast would be −.620124 and the three-site prediction −.531719. Their gap .088405 is smaller than the .10 design target above. The fourth mode changes both the signal and the shot noise. This is an algebraic counterexample and a proposed diagnostic, without a detection claim.

## Independent normalization and timed rival

For the matched loop with no sink,

$$
D(E)=\frac{16}{16+12E^2-3E^4+E^6}.
$$

The [code](ports.py) checks 320 asymmetric matrices and detunings, a numerical derivative of S and transposition, plus [288 sink cases](loss.py). For a unit-norm Gaussian **intensity** spectrum of width .25 centered at zero, the integrated probabilities per launch from port 1 are .012263 reflected, .973825 at port 2, .013912 at port 3. The opposite bias swaps the latter two. Equal priors and random guessing on reflection give success **.979956**, error .020044. With independent .8 delivery to the detector, .2 of launches are missing, and random assignment of missing records lowers success to .883965. A detector retaining only reflections is blind. Reporting probabilities conditional on successes alone would change the question.

The ordinary timed equations

$$
\dot c=(-iH-WW^\dagger)c-i\sqrt2 W b_{\rm in},\quad
b_{\rm out}=b_{\rm in}-i\sqrt2 W^\dagger c
$$

reproduce all three probabilities and the integrated occupation .975044 in inverse half-width units for the packet. A separate numerical integration starts at −24 and ends at 32, with residual occupation below $10^{-20}$ in the truncated calculation. The incoming envelope and sampling are externally supplied. Neither an event-generation law nor a unique ordering of closed trajectories is required. Reversing bias at fixed input is a different experiment from reversing the entire apparatus including incoming and outgoing boundary conditions.

## Context and scope

[Graph-based coupled-mode theory](https://arxiv.org/abs/1406.4922) already relates nonreciprocity to loop products and dissipative paths. [Wigner time delay](https://arxiv.org/abs/1507.00075), [nonunitary scattering](https://arxiv.org/abs/2101.08335), and [experimental time-delay studies](https://doi.org/10.1103/PhysRevLett.134.147203) motivate independent phase and absorption readers. Combining the cofactor and determinant, exhibiting a masked fourth state and proposing the nine-input test are model-specific deductions here. There is no priority claim or evidence that the observed time parameter is emergent.
