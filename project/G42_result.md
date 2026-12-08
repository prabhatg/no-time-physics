# G42 · Can two materials share a clock law when an excitation has two routes?

**One common phase-per-energy coefficient is forced on the connected tree under G41’s assumptions. Adding a second route creates an exception at an exact symmetry.** Two energy-conserving generators then predict exactly the same outputs for every field-prepared input state |F〉 evolved for any gate, while assigning very different probabilities to capture in material B when the finite donor P supplies the excitation. At gate 5 the two predictions are 0.680598 and 0.358333. This is a synthetic discrimination experiment and an exact finite-model result.

## What is being tested

A single excitation occupies the donor P, radiation mode F, or material A or B. The two materials share the same pump and field. The specified mechanical Hamiltonian has contacts P–F, F–A and F–B. The alternative geometry adds a coherent P–B path. Coherence and localization here refer to contact states in a finite model. Geometry of physical space, the generator of quantum motion, and a duration standard were supplied. No material masses or photons were measured. The test models no active gravity or field stress.

The admissible Hermitian rate generator K may have arbitrary on-site values and complex coefficients on those contacts. Conservation of the **specified full mechanical H for every initial state** is equivalent to [K,H]=0 under unitary evolution. Energy conservation for a few preparations is a weaker condition. The question is whether this restriction implies K=rH+bI in the excitation sector. The vacuum has its own energy zero and phase origin.

## Why the answer changes at symmetry

The A leaf fixes the answer almost everywhere. The AA commutator forces K_AF/H_AF real, say r. Entries AP and AB then force the same ratio on FP and FB. Entry AF fixes the A–F diagonal difference. Subtract rH and a scalar so the A and F diagonals vanish. All that remains is a Hermitian block L acting on P and B. The F row requires L to annihilate the bright vector (P+B)/√2 because the mechanical contacts to F are equal. Thus L can only be γ times the projector onto D=(P−B)/√2. On the tree this projector introduces a forbidden PB contact, so γ=0. On the loop it is permitted, and commutes with the mechanical PB block precisely when D is an eigenvector (or γ=0). For the real PB contact in this study that requires equal P and B on-site energies. This establishes the full classification for the specified family, including arbitrary complex candidate contacts.

The exact linear solve gave real nullities 2, 2, 2 on the tree and 3, 2, 2 on the loop for B detunings of 0, 0.0001 and 0.1. An arbitrary phase of D is invisible to a preparation confined to its orthogonal complement. The equality holds for the whole F-input state, including its phases. A donor input overlaps D and exposes the ambiguity by interference at B. A B Ramsey comparison to vacuum also exposes it. Dark-state interference is an established mechanism in coherent quantum systems. The additional result here classifies all allowed energy-conserving rates on this particular contact graph and identifies which readouts distinguish them. [Bergmann, Theuer & Shore, Rev. Mod. Phys. 70, 1003 (1998)](https://doi.org/10.1103/RevModPhys.70.1003)

## What the readings identify

One tree field-to-A capture probability of 0.04159136 and a complex A Ramsey reading of 0.267167−0.921111i suffice within the frozen brackets. Inverting those ideal synthetic readings gave r=1.25 in radians per mechanical-energy × clock-time unit and b=0.08 radians per clock-time unit. Their generating values were specified. The fitted inverse action is r, so the corresponding action per radian is 0.8. Monotonicity of the capture inversion was checked across the bracket using a uniform second-derivative bound: |p″|≤4t²‖H−I‖². After accounting for half a grid step the first derivative remained above 0.02028. The phase bracket is narrower than a single wrap. This is parameter identification in noise-free synthetic data.

| Signed or population readout at symmetric loop, gate 5 | Common rate | Extra dark rate +0.4 |
|---|---:|---:|
| F input, B capture probability | 0.014978 | 0.014978 |
| P input, B capture probability | 0.680598 | 0.358333 |
| B Ramsey real quadrature | +0.014134 | −0.083939 |
| B Ramsey imaginary quadrature | +0.229161 | −0.606575 |

A common sector shift +0.17 leaves every population invariant and rotates each vacuum-referenced fringe by exp(−i 0.17t). Measuring b therefore required a vacuum coherence and known analyzer axes. At a B detuning of 0.0001 exact energy conservation forbids the extra dark rate. Yet that competitor changes the mechanical energy at only 0.000020 per clock unit initially in (P+iB)/√2. In the specified matrix coordinates, the smallest nonzero singular value resolving the extra parameter is 0.0000570. Formal uniqueness can coexist with poor numerical sensitivity. These are conditioning diagnostics, without an assumed laboratory noise floor.

## Evidence and remaining question

The prospective comparisons passed at the frozen cutoffs. An independent 60-decimal reconstruction in bright and dark coordinates checked 48 signed quadratures and probabilities (independent.log). The seed-free archive contains raw synthetic probabilities and quadratures rather than sampled shots. No physical observation supplies support for a fundamental action or clock here. In particular, the proposed two-path result leaves the numerical action scale and the physical status of the vacuum reference open.

**Next comparison, G43.** Replace the prescribed vacuum analyzer and gate time with a finite quantum reference carrying the compensating excitation and a local record of its phase. In a fixed total-excitation sector, test which *relative* rate offsets two joint measurements can identify. Freeze a common shift on both apparatus and specimen as a blind control, and a one-sided shift as a positive control. Compare reference sizes and loss of contrast. Track any external clock still required for preparation or sampling. The further problem of a conserved local stress source for gravity remains open.
