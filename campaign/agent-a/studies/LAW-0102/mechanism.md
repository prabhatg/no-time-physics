# What the internal detector can measure

## From a constrained action to the experiment

Motivation comes from [local vacuum sequestering](https://arxiv.org/abs/1505.01492), its [constraint analysis](https://arxiv.org/abs/1812.11625), [quantized four-forms](https://arxiv.org/abs/hep-th/0004134) and [matter reference systems](https://arxiv.org/abs/gr-qc/9409001). The particular linear flux energy, compactification, wall kinetics and apparatus below are hypotheses. In particular a usual kinetic four-form can instead give quadratic energy. Quantizing the linear model does not make its spectrum bounded below.

Take a compact flat spatial torus of unit coordinate volume, metric signature $(-+++)$, $c=\hbar=1$. Retain the first three-form of LAW-0101 and condition on a measured value of its second momentum K, the reduced Planck mass squared. Write the schematic action with orientation chosen for positive wall jumps as

$$
S=\int\sqrt{-g}\,[KR/2-\Lambda-d-U(K)]\,d^4x+
\int \Lambda\,dA + S_m+S_{\rm ref}
-\sigma\sum_w\int_w\sqrt{-\gamma}\,d^3\xi+\sum_w e_w\int_w A+S_{\partial}.
$$

Use the signed extrinsic-curvature term $K\int_{\partial}\epsilon\sqrt{|h|}\,\mathcal K$ for induced metric data, including both outward faces if cut at an interface. For fixed A keep the displayed first-order polarization. For fixed momentum subtract $\int_{\partial}\Lambda A$. Varying piecewise gives the oriented jump of Λ equal to wall charge. Oppositely oriented closed walls are neutral in total. Varying the metric before reduction also requires the junction condition $K[\mathcal K_{ij}-h_{ij}\mathcal K]=-S_{ij}$ in a common normal convention. **The homogeneous truncation averages wall stress and drops the local junction problem.** It does not solve that condition or local gravitational radiation. The model therefore tests global constraint compatibility only.

For homogeneous lapse N and scale a, $x=a^{3/2}$, $V=x^2$, the gravity Lagrangian is $-4K\dot x^2/(3N)$. The homogeneous reference is an ideal signed dust pair with action $P_T(\dot T-N)$. In reduced units the constraint is

$$
C=P_T-\frac{3p_x^2}{16K}
+V(\bar\Lambda+d+U)+H_{\rm walls}+H_{\rm clocks}+H_{\rm optical}=0 .
$$

The lapse enforces C and drops out in dust time. The dust momentum balances the rest of the energy. Its sign and spectrum are unrestricted here. We have no positive-energy clock construction. For a system operator O at dust reading τ its complete observable acting on histories is
$e^{-iH(T-\tau)}O e^{iH(T-\tau)}$. Direct differentiation gives zero commutator with $-i\partial_T+H$. The ordering in the pulse uses the corresponding time-ordered propagator. This dressing is exact for the one remaining constraint. A marked material site fixes the ring origin. A spatially resolved diffeomorphism-invariant laboratory in full gravity remains to be constructed.

## Gauge operations and records

Let $q=\int A$ have period $2\pi q_0$, with $q_0$ of dimension mass to power −4. Large gauge invariance of a closed insertion requires $e_wq_0$ integral. A fixed twisted wavefunction has momenta $(n+\theta)/q_0$. Use $q_0=1$, $K=1$ in numerical units unless varied. In cyclic cell order the four fluxes are
$n+\theta+\mathbf1_{i<j}$ for $i=0,\ldots,3$, with $l=4n+j$ and $0\le j<4$. Adjacent differences satisfy Gauss law. Increasing l by one raises exactly one cell and moves the boundary charge, with pair creation and annihilation at the ends. The average is $l/4+\theta$. In this restricted basis a dressed one-cell step is $|l+1\rangle\langle l|$ and four steps implement the closed Wilson shift W. The phase of an isolated link depends on the basis. Phase relative to the readout propagation along the same links is invariant.

With access to cell-flux projectors and each allowed step and adjoint, products generate all finite matrix units within each connected component. A cut into disjoint blocks forces every such observable to be block diagonal. This is an upper envelope of operations. The simulation uses only a fixed autonomous readout H, clocks and a site projector. It provides a lower bound on access. A Wilson shift changes **momentum**. Counting windings of the coordinate q is a different operation.

The Hamiltonian, signs, initial conditions and samples are in [the design](protocol.md). The mobile excitation is a lattice optical analogue with a dispersive hopping band. The material two-level gaps are supplied. B couples through its excitation, A through a local flip. Both and their interaction source the geometry. X readings are signed expectations, not elapsed times. The connected statistic is $\langle X_A P_2\rangle-\langle X_A\rangle\langle P_2\rangle$, computed after mixing when a record is discarded. It need not certify entanglement.

## What is protected

On the continuous momentum line label translation by −d maps the entire model at zero shift to the shifted one if all preparations and records transform too. Wall couplings here depend only on differences, area and j. On the compact lattice the same intertwiner exists at fixed θ for integer $dq_0$, with $l\mapsto l-4dq_0$. A fractional shift can always be absorbed by changing θ if θ is an unknown free parameter. At fixed θ it changes the spectrum of the bare flux plus offset. A signal of d cannot separate d from θ or from U at fixed K. At $U=u/K$, $u=.25$, K=2 the sharp-state peak changes relative to u=0 at that same K are .00758, .00970, .00654 and .00276. This tests an assumed counterterm. It supplies no reason for the small observed vacuum density.

In the absence of walls at sharp n the propagation is exactly the constant-vacuum model in this truncation. The previously fitted classical GR history remains available. No homogeneous expansion history on its own distinguishes the mechanism.

## Volume weights and a first revival

For the free rotor the Fourier kernel is proportional to
$\sum_n e^{i(n+\theta)(\Delta q-\int VNdt)}$.
Poisson summation gives support at $\Delta q-\int VNdt=2\pi w$ weighted by $e^{2\pi i w\theta}$. A uniform additional d supplies $e^{-id\int VNdt}$. Only the coordinate modulo its period can be read directly. The closed W has $\dot W=iVW$ in the infinite lift, since the four-step translation commutes with the period-four wall terms. This equation alone cannot count a complete turn.

For two fixed geometry paths, set $\Delta=(V_2-V_1)T$. Tracing the rotor yields
$2\rho_{12}=e^{i(\theta+d+U)\Delta}\sum_n p_n e^{in\Delta}$.
A sharp momentum state has translation-invariant density on the circle. Six independent fair two-state charges with a compensating reservoir and total n=k−3 give $\binom6k/64$ after tracing the record, so the last factor is $\cos^6(\Delta/2)$. Both have mean n=0. A uniform average over a unit interval of θ multiplies it by a sinc. A continuous uniform momentum of width one gives that sinc on its own. The latter choices have no first revival. These preparations agree on the mean source, not all its moments. A common sharp reference contribution cancels from the relative phase. An exactly opposite volume difference coupled to the same flux cancels the whole effect. An independent reference need not do so. The revival requires a geometry comparison, which in this static limit is assumed.

For dynamical paths the amplitudes are fixed by H and the initial state. In a time slicing, insert volume and wall resolutions between factors of the propagator. Each path carries the product of transition matrix elements and $e^{-id\sum V_s\delta T}$, integrated over all jump times in the limit. The paired path weights for a record E are these products times their conjugates, the initial density element and the final E element. They can be complex. No positive universal distribution over unrecorded increments follows. A further instrument can change these weights. Energy conservation and Gauss law alone do not select the boundary state.

## The signal at equal energy

For any real spectral projector F of H and real orthogonal vectors a,b, both $(a\pm ib)/\sqrt2$ give $(a^TFa+b^TFb)/2$. This covers degenerate energies and includes the compensating dust momentum. After propagation the difference in a detector probability is $-2\,{\rm Im}\langle a|U^\dagger E U|b\rangle$. A cut, a permanent orthogonal path tag or factorization of the detector evolution makes that element vanish. In the real ± comparison the first three off-diagonal energy moments vanish by the four-link path bound, but the fourth is .07662. This prompted the conjugate test.

[Preparation](preparation.md) engineers just such a pair. For positive last link, reflection splits the five-site chain into even energies 0,4,8 and odd energies 1,5. Evolution for π/2 is $P_+-iP_-$, producing the plus-i state up to a global phase. Conjugating by a sign at site four produces its partner. The average end-switch work is $\langle H_{\rm read}\rangle-10/3=.165621$ for both ideal preparations. The controller is an assumed dust-triggered potential including compensators that freeze geometry and apparatus during preparation. This requires control resources and an ideal reference. Its energy change is assigned to dust by the constraint. With ±5% duration spread, intermediate occupation reaches .00795 and mean readout energy differs by .001326. The signal persists but this noisy comparison loses exact spectral matching. See [work](prepare.log) and [all readings](pulse.csv).

For continuous volume use the flat dx ordering and project multiplication operators and the negative kinetic term onto a cosine basis with reflecting ends. Reflection of the optical chain leaves only origin and two normalized pairs. Site two receives half the outer pair probability. Both B amplitudes are kept coherently. [Convergence](cavity.log) concerns modes and flux support inside those chosen boundaries. There is no large-universe limit here.

## Can a single constant fit one record?

For the two-volume experiment remove wall hopping, preserve initial matter and geometry, and allow any constant offset d. At fixed d the no-wall rival uses one flux, with no hidden correlation with the prepared sign. Fit the ideal plus-i trajectory alone. Define e as the maximum absolute discrepancy over the 51 readings of A, B and light. Centering V removes a common phase and leaves norm 1/2. Duhamel's inequality bounds the change of each expectation by $T|\delta d|$, hence e is $4\pi$-Lipschitz.

The frozen [grid](rivals.csv) minimizes at its edge −4 with e=.06698, giving a lower bound .05441 on [−4,4]. The [exploratory extension](tail.log) samples [−80,80] every .004. Its best node is 7.024 at .06321. Subtracting $4\pi(.002)$ leaves .03807. For the two tails let D be the block-diagonal Hamiltonian with mixing removed and B the off-diagonal mixing of norm β=.19. The spectra are ordered with gap at least $|d|-4.272$. Solve $[D,S]=B$ off diagonal. After shifting the blocks across the gap, the convergent integral of left and right decaying exponentials against the coupling gives $\|S\|\le\beta/{\rm gap}$. Integrating the Duhamel formula by parts using S bounds the propagator difference by $(2+T\beta)\beta/{\rm gap}$. The static rival has e=.06510 independently of d. Subtract twice the propagator bound to get e above .043 on both tails.

Thus the numerical exclusion extends to every real constant for this specified rival, conditional on the computed matrix values. This is a norm bound with floating-point inputs, not interval-certified or a rejection of general relativity. Other interacting hidden sectors could reproduce the signal.
