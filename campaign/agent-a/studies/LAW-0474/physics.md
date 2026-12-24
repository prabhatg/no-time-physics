# Can one quantum pay for a departure from causal order?

**Hypothesis.** A conserved excitation occupies either an event or a connection between events. Occupation of an event selects that position for the exceptional junction. Occupation of a connection selects one common listener for the block. The readout rule asserts

$$
 3N(p-2/3)=P_V,\qquad e=\frac{1-P_V}{2}+\frac{P_V}{4N}.
$$

Here $P_V$ is a probability measured independently on the selector. This identifies the minimum exceptional fraction of the central optimal branch with an occupation. The first equation is a new **conditional physical postulate**. The second is its independent calibration check. They are derived from the response assignment, which conservation alone fails to select.

## Dynamics and an independent instrument

Use a connected tree with N vertex modes and N−1 edge modes and one resonant excitation. A tree is a supplied minimal connected graph. Let B be its oriented incidence matrix and D the symmetric block matrix with B and its transpose off the diagonal. A candidate Hamiltonian in the rotating-wave description is

$$
 Q=\sum_r a_r^\dagger a_r,\qquad
 H=\hbar\omega Q+\hbar g\sum_{rs}D_{rs}a_r^\dagger a_s .
$$

Every hopping term creates and annihilates one quantum, so $[H,Q]=0$. In a static device energy is also conserved. Choose $\omega>|g|\lVert D\rVert$ for a positive bosonic spectrum. In the one-excitation sector the bare energy is $\hbar\omega$ and the interaction energy depends on preparation. The dimensionless cost is one excitation by design. Its energy is set by a supplied frequency. Include switching work, sources, supports, baths and readout in any actual energy and angular momentum balance.

A maximally mixed single excitation is stationary. It gives $P_V=N/(2N-1)$ and reproduces e=1/4 with the calibrated optimum. This uses a uniform ensemble and the tree assumption. A connected graph with a single extra edge gives $P_V=1/2$ at equal mode occupancy, changing both predictions. Neither the graph nor the ensemble follows from a symmetry of the closures. In particular the uniform ensemble cannot display time evolution in this measurement.

For a distinct test prepare the incoherent uniform mixture over vertices only, then switch on the static coupling. Singular-value decomposition pairs a vertex mode of $BB^\top$ at eigenvalue $\lambda>0$ with an edge mode at frequency $g\sqrt\lambda$. The uniform vertex vector is dark. Thus

$$
 P_V(t)=\frac{1+\sum_{\lambda>0}\cos^2(gt\sqrt{\lambda})}{N}.
$$

On the three-vertex path the two eigenvalues are 1 and 3. [Independent matrix exponentiation](tests.py) agrees to absolute error below $10^{-12}$. Sample the average score over positions, or conceal a random permutation of physical positions and restore the order in analysis. Individual vertex occupations need not agree at a fixed time.

|gt|Vertex fraction|Empty fraction|Postulated p|Ordered control p|
|---|---:|---:|---:|---:|
|0|1|0.083333|0.777778|0.666667|
|π/4|0.514546|0.285606|0.723838|0.666667|
|π/2|0.611022|0.245408|0.734558|0.666667|
|π|0.814577|0.160593|0.757175|0.666667|

Randomly divert preparations to count photons or quanta in vertices versus edges before the flag test. Calibrate g on separate transfer data. Use identical mode occupations in the coherent uniform vertex superposition as a dark control. It predicts $P_V=1$ at every time. An incoherent state and its coherent counterpart have the same initial populations, total excitation and initial mean energy. A measurement resolving which vertex before evolution can destroy this contrast.

## Decisive negative control

Use exactly the same selector. In the active position choose one listener uniformly, let the other two flags be zero, and have the listener raise if its partners differ or a fair coin succeeds. In the mixed-word game two listener choices win, and one loses regardless of the coin. This gives 2/3. At fair settings each of the three flags and the empty pattern occurs with probability 1/4. The exceptional junction gives **the same four probabilities**. All other slots and the common-listener branch are unchanged. This ordered alternative preserves the **entire unconditional block flag distribution**, the selector occupation, bare energy, clock schedule and seed capacity. Each branch is normalized for grouped operations. It achieves $3N(p-2/3)=0$ even when $P_V=1$.

The [independent physical audit](control.py) also sends two active modes through a phase plate and balanced coupler. From an equal coherent superposition their probabilities become $(1\pm\cos\phi)/5$, with the third at 1/5 and total edge occupation unchanged. Test the slot contrast $p_1-p_2=2\cos\phi/15$ versus zero for the ordered control. Three phases, 512 setting triples per phase and all 64 pattern words were checked exactly. If dephased, the contrast disappears. Relabeling controls are essential here because the individual slot calibrations move.

A second adversary leaves the selector untouched and copies the desired flags to degenerate output registers after receiving the choices. On finite registers $(u,r,y)\mapsto(u,r,y\oplus F(u,r))$ is a permutation for any truth table F and seed r. It can commute with Q and the bare Hamiltonian and reproduce every open probability. This does not show zero switching cost or conservation of the coupled Hamiltonian while measuring. It demonstrates the need for genuine incoming records.

**Decision.** Conservation does not imply the response. Assigning a quantum to each flag would also fail because the mean number of raised flags is $3N/4$ at the calibration, greater than one for $N\ge2$. The selector is a control and the records need separate carriers. No universal work, torque or information cost per violation was derived. A matched calibration with different scores falsifies the proposed necessity. The independent observation of occupation and score remains a way to test the additional coupling postulate.

## Time and distance

The dispersion uses an external evolution parameter, coupling rate, specific incidence and calibrated phase. Its oscillations are periodic in each eigenmode and admit opposite-time preparations with identical occupations. There is no derived direction or absolute duration. Rescale a photonic layout, retune its couplers and use the same dimensionless pulse areas. All model probabilities remain unchanged despite a different physical span. The tree fixes adjacency while allowing many embeddings and dimensions. A graph distance, a spacetime metric and a common gravitational coupling have not been deduced.
