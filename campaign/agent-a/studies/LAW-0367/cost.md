# Which energy must an observer pay?

[Independent design before scoring](costplan.md) · [Energy blocks and controls](cost.py) · [Deterministic results](cost.log)

The input was the proposed stability bound for a thermally occupied, strain-coupled projector, with the 0366 count law and B=.04. I had no primary scores or source code. The [0366 count curvature](../LAW-0366/bracket.log) is reused. My question is whether a lower bound on the energy increase **of the probe immediately after reading** implies a comparable cost per stored tick for an observer.

## A calibrated apparatus

At each reference cell use a qubit with Hamiltonian $H=D|1\rangle\langle1|$, measuring energies in units of $k_B T$. Let $r=1/(1+e^D)$, $p=\min(1,4/(k+1))$ for k pilots, and $u=(p-r)/(1-2r)$. For p below one take the measured projector $P=|b_+\rangle\langle b_+|$ with the orthogonal basis
$$
 b_+=(\sqrt u,\sqrt{1-u}),\qquad b_-=(-\sqrt{1-u},\sqrt u).
$$
Both gaps below permit $0<u<1$ for every unsaturated k up to 512. The saturated sites use the identity and need no readout work on the probe. This is a family programmed at fixed temperature. Changing the gap and reprogramming u is a different apparatus.

At fixed k the Gibbs mean is p. The strain perturbation is $+eP$. Differentiating that mean with respect to e gives minus the static susceptibility. Its diagonal population contribution and off-diagonal rotation contribution add to
$$
 \chi_k=r(1-r)(2u-1)^2+2(1-2r)u(1-u)/D .
$$
The ideal nonselective Lüders measurement produces mean probe excitation above its initial energy
$$
 Q_k=2D(1-2r)u(1-u)=D^2\chi_{k,\mathrm{off}} .
$$
The identity contributes zero to both. Averaging over the exact one-site binomial weights for 512 walkers on 64 cells gives the following numbers per cell. All k enter, including zero. The static modulus at nonzero wave number is $.04-.029592161996793303-\langle\chi_k\rangle$ in the fixed-slot model, assuming conditionally independent probes and equilibration.

|Gap D|Extra susceptibility|Static modulus|Probe excitation|Excitation after ideal feedback|
|---:|---:|---:|---:|---:|
|64|.00689807|.00350977|28.25448|0|
|128|.00344903|.00695881|56.50895|0|

The stiffness comparison uses the equilibrium apparatus before a reading. Repeated intervention without preparation can leave that ensemble. The numbers are floating-point tests, not measured calorimetry.

## Returning the energy while retaining the outcome

Give the apparatus a battery with levels $mD$ for m from 0 through M+1. Prepare it in an equal coherent superposition of levels 1 through M. Add two initially blank degenerate bits. Hold k fixed throughout. All gates below are block unitaries commuting with the sum of the bare energies at zero strain. They require externally set interactions.

1. Copy the incident qubit energy index i into a bit by a controlled flip. The given Gibbs state is diagonal. This operation would destroy local coherence on other inputs.
2. In each block of total energy $hD$ use the pair $|0,h\rangle, |1,h-1\rangle$ for $1\le h\le M+1$. Apply a flip to the outcome pointer controlled by the projector onto $b_+$ in this pair. Use the identity on the unused end blocks. Dephase the outcome pointer. Given i and branch b, each occupied block has unnormalized vector $b_i b$ times the incident battery amplitude. The probability of that outcome given i is $|b_i|^2$. A qubit excitation borrows D from the battery and the reverse transition returns D.
3. With the two classical bits as controls rotate b to i within every block. This returns the incident qubit and the complete battery wavefunction up to a branch phase. Uncopy the first bit using the recovered qubit. The pointer still holds the outcome. For p=1 simply write the deterministic outcome.

The apparatus has exactly the correct probabilities and instantaneous mean excitation for the specified thermal inputs at any M. The local qubit's conditional state before feedback has coherences attenuated by $(M-1)/M$ from tracing out the battery. Its trace distance from the ideal branch is $\sqrt{u(1-u)}/M$. At k=7 the observed distances are .5 and .015625 for M=1 and 32. Exact local Lüders behavior on arbitrary states is **not** obtained. The apparatus implements the joint block measurement and can approach the desired conditional states on this ensemble. Initial battery capacity, coherence, phase control and access to the joint state are important resources. Compare [Navascués and Popescu](https://arxiv.org/abs/1211.2101) on energy-constrained instruments.

Resetting memory is a separate cost. With i and k accessible as classical controls, the outcome entropy per cell is the binomial mean of $h_2(u)$ on active sites, using natural logarithms. At both gaps this gives .62531349 nats. Keeping only k as side information gives the mean of $h_2(p)$, indistinguishable at the printed precision. For independent probes conditioned on all k, the entropy adds over sites. No independence of the occupancies is assumed. For an ideal isothermal reset of a degenerate classical bit, raise one level suddenly to give the known distribution its Gibbs ratio, then increase the level quasistatically until unoccupied and restore degeneracy with the bath disconnected. The mean work approaches $k_BT$ times the binary entropy. Reversible reset is a limit requiring control and time. A retained copy must be accounted for separately. Compare [Abdelkhalek, Nakata and Reeb](https://arxiv.org/abs/1609.06981) on measurement and reset and [Lu and Wang](https://arxiv.org/abs/2609.00622) on costs in feedback clocks. The latter uses a different monitored-jump process.

This protocol can recover the interim excitation with an outcome still present. It supplies a counterexample to charging that entire energy again as mandatory dissipation under this record contract. If an experiment requires the separated qubit to remain in its postmeasurement state, feedback changes the contract. No claim about the minimum cost of an autonomous clock follows.

## Falsifier, conserved quantities and gravity

Insert a local phase $e^{i\phi}$ on the excited qubit before recovery. Free evolution of both resonant subsystems gives only a common phase in each block. An independently controlled differential pulse is needed. Rotation back leaves a probability $2u(1-u)(1-\cos\phi)$ of the wrong energy index at unsaturated sites. The mean probe excess then equals $(1-\cos\phi)Q_k$. At k=7 and D=64 the predictions for $\phi=0,\pi/3,\pi/2,\pi$ are 0, 16, 32 and 64, respectively. Battery changes are opposite. Complete battery energy dephasing after the projection keeps the interim energy and the outcome statistics but leaves 32 after feedback. This rival lacks coherent recovery. The incoming-index bit may fail to clear in those arms and its reset needs separate pricing. A terminal calorimeter that thermalizes the qubit without work extraction distinguishes the arms. A pulse of calibrated action $\int\delta E\,dt$ implements $\phi=\int\delta E\,dt/\hbar$ up to sign. At k=7 the normalized heat curves agree at D=64 and 128 for the same applied phase. Transfer of an absolute action scale requires independent calibration of that pulse and time. A cosine alone loses the phase sign and full cycles.

For a conditional gravity test deposit the terminal heat in a stationary inner store, with the opposite battery change outside a concentric probe sphere. Compare after energy transit and settling. In a weak, static Newtonian model with negligible changes of binding and support energy, outward-positive mean radial acceleration on the sphere changes by
$$
 \delta\bar a_R=-G\Delta E_{\rm inside}/(c^2 R^2).
$$
This follows from gravitational Gauss flux with the supplied mass-energy conversion. The ideal recovery arm contributes zero. For the dephased D=64 arm at k=7 one cell contributes $-32Gk_BT/(c^2 R^2)$ to the stated precision. A larger sphere enclosing both stores has zero net monopole change. A co-located battery can thus cancel the exterior signal at unchanged thermal readout. This geometry would require physically separating the stores after the joint interaction or routing energy locally to remote stores. Include transport, recoil and reset energy in a real measurement. The toy unitary itself carries no spatial momentum model. Neutral internal levels of the same charge preserve the pilot counts and charge. A balanced arrangement with equal opposite transfers can cancel net momentum, while clamps and carriers absorb individual impulses. The actual source is the total stress including supports. No isolated relativistic conservation law, light cone or gravitational coupling is derived here. Pulse schedule, bath, reference radius and metric are inputs. A fundamental metric reproducing the records remains allowed.

## Further attack on the readout, exploratory

A pointer controlled only by i with success probability $P_{ii}$ can be built using rotations of the degenerate pointer alone. Its effect is the energy-diagonal part of P. On all zero-load thermal preparations it gives the same binary statistics and conditional probabilities given the incoming energy, with zero probe excitation. The static stress coupling can stay fixed during independent mechanical tests. For k=7 this alternative always gives 1/2. A sharp local projector would repeat perfectly on its freshly prepared eigenstate, while a fresh diagonal pointer repeats with probability 1/2. Alternatively at fixed k=7 perturb the Gibbs Hamiltonian by eP. The ideal sharp slope is $-\tanh(D/2)/(2D)$ versus zero for the diagonal readout. The code checks these slopes by direct diagonalization. This comparison uses ideal local effects. Calibrating unstrained records alone does not establish those effects, and the finite block instrument above is also sensitive to the incoming energy-copy step.
