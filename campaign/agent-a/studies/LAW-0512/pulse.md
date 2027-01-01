# Moving the electric coupling in the full LAW-0511 model

[Hamiltonian and propagation](pulse.py) · [Results](pulse.log) · [Original model](../LAW-0511/model.md) · [Prior tests](../LAW-0511/data.md)

This exploratory calculation follows up the electric-drive question in the handoff. Both candidate electrons already failed. Keep the Hamiltonians as possible simulators.

At zero transverse momentum use one positive x-spin sector of model C. In units of the auxiliary gap and its inverse angular frequency set the central block to $.5\tau_z$. Put $\Gamma=\tau_y$ and take six matrices $U$ given by three copies of $\Gamma$, then $\tau_x\sin p-\Gamma\cos p$, then two copies of $-\Gamma$. For each U and each sign $s=\pm1$ attach three orbitals with onsite block sI. The four edges from the center around that loop and back are .05 times either

$$
(I,I,I,sU)\quad\text{or}\quad(I,U,I,sI).
$$

Use Hermitian reverse edges. The Hamiltonian has 74 levels in this sector. The variable p is the externally imposed dimensionless link phase for the x translation. Holding it fixed, the transformation L equal to U on the second and third orbitals of each loop and I elsewhere implements the equivalence directly. The code checks this even at nonzero p.

**Critical control.** In time-dependent coordinates a pure relabeling has the Hamiltonian $LHL^\dagger+i\dot L L^\dagger$ and corresponding transformed states and detectors. It gives exactly the original predictions. We instead keep a fixed laboratory orbital basis and physically move the modulated links with no compensating scalar drive. This changes the electric coupling. The effect requires a choice of local charge reader. It cannot measure the history of an abstract matrix up to arbitrary basis changes. Compare [gauge dependence of light–matter partitions](https://arxiv.org/abs/1902.05160).

Prepare the lower light eigenstate at p=0 and apply $p=A\sin(\omega t)$ for N complete periods. Project once at p=0 on the upper light state. Count every launch. Write $\omega_0=2b=.928089082$ and $j=|\langle+|\partial_p H|-\rangle|$ for the end link, .00007725457559. The other placement gives .00003670449. With $T=2\pi/\omega$ choose $N=\operatorname{round}[\pi/(AjT)]$ for **both**. This chooses a nominal end-link π pulse from a weak-drive estimate. The calculations use the entire propagator. Each step exponentiates the midpoint Hamiltonian. Polar projection removes period roundoff before powering the unitary via the complex Schur form. The log records convergence at 64, 128 and 256 steps per period. No rotating-wave truncation enters the score.

| A | $(\omega-\omega_0)/(Aj)$ | Cycles | End link P | Interior link P |
|---:|---:|---:|---:|---:|
| .0005 | 0 | 12,013,387 | .997702 | .460925 |
| .0005 | −1 | 12,013,386 | .276691 | .178822 |
| .0005 | +1 | 12,013,387 | .358297 | .179111 |
| .005 | 0 | 1,201,339 | .789364 | .460917 |

Resonant entries use 256 steps, offsets use 128. End-link leakage outside the doublet rises to about $4\times10^{-7}$ at the larger drive, too small to account for the change in transfer. Even a small phase error can accumulate over many cycles. At the smaller drive the offsets are just $3.86\times10^{-8}$ in gap units. Resolving the nominal peak requires independent detuning control well within that scale and coherence over the pulse. Shorter runs at larger amplitude do not preserve naive weak-drive scaling. A laboratory test should interleave reversal, zero drive and relabeled-drive controls. At equal known independent detection efficiency f, the per-launch observed upper-state probability is fP, the null bin has probability 1−f and the remaining fraction includes leakage. Unknown efficiencies and decoherence could mimic a placement effect.

The drive supplies mean work .925956 or .427780 in gap units at the weak resonance, computed from the final energy distribution less the launch energy. A transition leaves a population record. Preparation, clock, phase and readout are external. This is a single-particle simulator calculation. A filled electron sea, QED production rates and an autonomously resetting field would require separate physics.
