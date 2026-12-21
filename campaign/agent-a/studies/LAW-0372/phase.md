# A closed recoil test for a common phase per unit action

[Forecast](phaseplan.md) · [Exact transfers and two-state simulation](phase.py) · [Log](phase.log)

I received the question of transferring action units between matter and photons, and the parent handoff. I designed this test independently of the other 0372 calculations. The numerical cases followed the selection argument. This tests relative phase slopes under specified assumptions. It gives no absolute value of ℏ.

## Two conservation requirements

In one inertial laboratory use mechanical units with c=1 and phases in radians. Suppose ordinary energy and axial momentum are additive, separately measured, and conserved. Assume continuous time and axial translations act on free inputs and outputs by additive phases. Assume that a conversion with no extra input is covariant under both. These are distinct requirements. In units of the photon phase slope let the internal gap and center-of-mass kinetic energy have phase slopes $x_i$ and $x_k$, respectively. Let spatial momentum have slope $x_p$. If the slopes are reciprocals of action scales, $x_i=\hbar_\gamma/\hbar_i$. Only differences of internal energies enter. A state-independent rest phase cancels at fixed atom number.

Send two oppositely directed photons of equal helicity into a resting unresolved body with gap $D>0$ and initial mass M. The incoming axial angular momenta cancel. Use zero axial angular momentum for both internal levels and no orbital angular momentum around the beam. Full three-dimensional selection rules, matrix elements, focusing, transverse recoil and lifetimes are outside this one-axis model. From the supplied relativistic mass shell, with recoil q and kinetic increment T,
$$
 T=\sqrt{(M+D)^2+q^2}-(M+D),\qquad E_\pm=(D+T\pm q)/2.
$$
These are mechanical requirements, usable only if the energies and impulse can be calibrated independently of the tested phase conversions. The mass shell is a reference choice, not a derivation of Lorentz symmetry. One can substitute an independently measured T in the argument.

The free translation charge differences, in photon units, are
$$
 d_E=D(x_i-1)+T(x_k-1),\qquad d_p=q(x_p-1).
$$
In a sharp two-state sector take the input and output to be $|g,0,1_+,1_-\rangle$ and $|e,q,0,0\rangle$. A matrix element of a translation-invariant conversion between them must equal itself times $\exp[i(d_E t-d_p z)]$ for **every** displacement. Thus a nonzero element requires both differences to vanish. Equivalently compare translated local interactions across all origins. This is a selection rule for an ideal autonomous process. A finite switched operation can supply the missing charge, and a real excited level has a linewidth.

If $x_p=x_k$, one transfer with $qD\ne0$ forces both ratios to one. Without that equality, use two recoil magnitudes with the same gap. The time equations have determinant $D(T_2-T_1)$. Nonzero determinant fixes both energy slopes. Either nonzero q fixes the spatial slope. The claim is limited to constant slopes across these two settings. Repeating for a second material tests the same relation to a common photon channel. A single action parameter for each *whole* atomic species would already satisfy $x_i=x_k=x_p$ by assumption and a single closed energy transfer would fix it.

A quantitative bound follows if an independent phase-unwrapping procedure and apparatus audit give $|d_E|\le\epsilon$ at each energy and $|d_p|\le\epsilon_p$. Then
$$
 |x_k-1|\le\frac{2\epsilon}{|T_2-T_1|},\quad
 |x_i-1|\le\frac{(T_2+T_1)\epsilon}{D|T_2-T_1|},\quad
 |x_p-1|\le\frac{\epsilon_p}{|q|}.
$$
Include unresolved control charges and mechanical errors in these budgets. For real atomic lines recoil is often small compared with the gap, making the kinetic bound poorly conditioned. With no independent mechanical standard one may simply redefine each energy as its phase generator times a common action scale. A phase-only comparison then cannot identify separate action constants.

## Finite comparison with a phase reference

For two synthetic transitions take $(M,D)=(12,1),(19,2)$. With $q=2n(M+D)/(n^2-1)$ and $T=q/n$ the kinematics are rational. The [plan](phaseplan.md) fixes all six settings. The two photons form a finite number-state reference. An ideal half rotation gives equal amplitudes to the two branches. Compare the branches at displacement $(t,z)$ and apply an inverse half rotation with receiver phase 0 or π/2. In a convention using the input phase relative to the output, the two return probabilities obey
$$
 (2P_0-1)+i(2P_{\pi/2}-1)=\exp[i(d_Et-d_p z)].
$$
For other units, multiply the phase argument by the photon phase slope. The spatial displacement stands for a scan of the relative coupling origin or translated wave packets, not propagation from one click to another at zero elapsed time. The simulated operations are plane-mode idealizations. The output of a displaced coupling alone is not an independent momentum standard.

An explicit Hermitian pulse generator in this block is $i g(t)(e^{i\varphi}|B\rangle\langle A|-e^{-i\varphi}|A\rangle\langle B|)$, where A,B are the two kets above. Supply integrated angular strength π/4 and reverse the sign on the second pulse. In the degenerate common case each rotation commutes with the free mechanical energy, momentum and axial angular momentum and with both translation generators. In the split case with nonzero residual it retains the mechanical balances but requires an externally phased interaction. Those rows are driven readout challenges. The closed conversion would be forbidden there. There is no implicit coherent laser of infinite occupation. The two branches differ by at most the two stated photons. On a successful absorption the energy $D+T$ and impulse q reside in the body. On return both photons are restored. One must still supply pulse switching, the overlap and free propagation of the packets, the relative analyzer phase, the time and displacement standards, preparation, detection and resetting. Their cost has no derived upper bound here.

The 180 simulated probabilities agree with complex rotations to $10^{-12}$. For $2^{20}$ independent binary preparations per quadrature, a simultaneous 99% Hoeffding halfwidth on all 180 is .002237. This conservative design uses 37,748,736 preparations across the 36 distinct physical settings, two photons prepared per trial. It assumes perfect preparation and detection. The five models represent alternative predictions for the same settings. No experimental or random measurement counts enter the calculation.

* With $x_k=x_p=5/4$ and $x_i=1-T_1/(4D)$ the first temporal calibration passes. The first spatial test fails in both materials. For mass 12 the second recoil has residual −5/756, giving .02077 maximum quadrature probability difference at $t=2\pi$. For mass 19 the corresponding difference is .04746. All four held-out temporal settings separate the split rival under the design criterion.
* With $x_i=1+1/D$, $x_k=x_p=1$, one extra cycle hides at $2\pi$. A second duration $2\pi\cdot31/32$ reveals it. A 32-cycle rival passes both. No finite rational grid removes all possible aliases. A bounded slope range or independently varied durations would be needed.
* The mechanical transitions, phase slopes and coordinate standards were supplied. The clock and ruler are separate external resources. The test permits a fundamental metric consistent with the same records.

## Adversarial control with two compensating stores

Allow two hidden stores with phase slopes 2 and 1 relative to the photon, each initially at rest energy 10. When the body is excited give the first store changes $(e,p)=(-d_E,-d_p)$ and the second $(-e,-p)$. Ordinary energy and momentum shifts sum to zero. The extra translation charges are $(2e-e,2p-p)=(-d_E,-d_p)$. Both mismatches vanish for the *total* system. No extra axial angular momentum is needed. Each store can use an initial state and six orthogonal output labels, with energies $10\pm e$, momenta $\pm p$, and squared invariant masses greater than 80 in the chosen units. These assumed internal energies and the transition selector are extra tunings. They allow a finite-dimensional enlarged pulse respecting both symmetries in the specified blocks. Local preparation and a microscopic dynamics for the stores remain open.

The inverse pulse must act coherently on the stores as well. Without it their orthogonal states would erase the reduced visible interference. With it all return probabilities and visible energy and recoil records agree with the common model. The stores can be fully restored on the return branch and retain the compensating transfers on the excited branch. Interrogate the stores immediately after the first pulse or disable their participation in the inverse pulse. An ideal store measurement finds a changed label with probability one half, whereas the model without them predicts none. This construction shows why a bound on **total** missing mechanical work alone is insufficient.

## Relation to earlier work

[Sahoo](https://arxiv.org/abs/quant-ph/0301044) obtains uniqueness by imposing a restriction on the composition of quantum Hamilton algebras. [Llanes-Estrada](https://arxiv.org/abs/1312.3566) discusses particle-dependent constants, anomaly constraints and neutrino mixing. [Morel et al.](https://doi.org/10.1038/s41586-020-2964-7) use rubidium recoil and interferometry to determine the fine structure constant under the established conversion laws. Their accuracy is not a bound on the independent parameters introduced here. The present calculation is a finite identifiability test under translation covariance and calibrated mechanical exchange. It does not establish priority, absolute action units, a common limiting speed or universal gravitational coupling.
