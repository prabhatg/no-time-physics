# Independent challenge · A receiver that copies displacement

I received the [initial protocol](gate.md). This is a constructive attack using no empirical inputs. [Code](rival.py) · [Output](rival.log). The examples are exploratory. The main limitation is an apparatus assumption about **which operator the impulse couples to**.

## A finite, co-located emulator

Give each carrier a rail A or B, a port number j and a conventional translational degree of freedom. The two internal swaps exchange $A_j$ with $B_j$, then $B_j$ with $A_{j+1}$. The full word advances A and retreats B by one index in the bulk. Leave unmatched edge states unchanged in each swap. The resulting word reflects the two outgoing states onto the opposite rail. Calling this a perfect cyclic translation at a boundary would be wrong.

Write $J|j,s\rangle=j|j,s\rangle$ for the port observable. Let the carrier of mass m and support of mass M have relative coordinate $r=x-X$, conjugate momentum $p=(M p_x-m p_X)/(m+M)$ and reduced mass $\mu=mM/(m+M)$. A physical relative translation $T(b)=\exp(-ibp/\hbar)$ moves x by $Mb/(m+M)$ and X by $-mb/(m+M)$. It preserves the center of mass. Introduce

$$
U=\sum_{j,s}|j,s\rangle\langle j,s|\otimes T(aj),\qquad K(q)=\exp(iqr/\hbar).
$$

Compare two concrete devices.

* **Moving carrier.** For every internal switch S use $USU^\dagger$. Each change of label moves the relative wave packet by the corresponding number of pitches. The impulse is K. It gives the real particle +q and the support −q.
* **Co-located register.** Use S alone, so a change of label leaves the relative wave packet where it was. Apply the very same mechanical kick, plus a diagonal internal rotation synchronized to that kick, $K(q)\exp(iqaJ/\hbar)$. This costs a field that resolves the internal label and responds linearly to the impulse control. It introduces one calibrated response slope. It requires no knowledge of future settings. The parameter a in this device describes phase sensitivity.

Since $U^\dagger r U=r+aJ$, the two impulse operations are exactly related by conjugation. Free kinetic flight commutes with U, as do both individual canonical momenta. The same holds for partial swaps under conjugation. Starting on port 0 the two states are related by U after **every** allowed word, including arbitrary sequences of kicks, finite waiting periods and reversed words. At completed gates they agree on rail and port counts, joint momentum distributions with either port, closed interferometer fringes and even the response to coherent superpositions of commands, provided the controller is included in the same construction. Ordinary independent timed dynamics suffices. A true carrier-position reading or unrestricted off-diagonal label tomography at a common physical location is outside that equivalence. Port-dependent loss or a detector depending only on the port labels can be copied as well.

The synthetic test propagates full complex states using a 31-point periodic relative grid, nine open slots on each of two rails and kicks at integer Fourier increments. It checks normalization, the joint port–momentum laws and the state relation to $2\times 10^{-11}$ for 240 prefixes. On the grid momenta are periodic. Continuous kicks on an unbounded relative line are covered by the operator argument. The internal emulator needs 18 addressable modes for nine slots. Copying an unbounded track needs an unbounded register. A finite timed controller need not monitor the history if the register itself carries j.

## Conservation, locality and what the observer missed

The momentum test concerns completed commands. Real mass cannot instantaneously jump at fixed physical velocity. One implementation of a hopping swap brings the two alternatives to the midpoint, performs the internal rotation there, then separates them. For a matching i ↔ k the first controlled translation is $b_i=a(j_k-j_i)/2$, $b_k=-b_i$. If D performs these translations then $D^\dagger S D=USU^\dagger$. Unmatched sites can wait. During a translating leg of duration t the relative impulse $Q=\mu b/t$ and its return realize

$$
K(-Q)\exp[-ip^2t/(2\mu\hbar)]K(Q)
=\exp[-iQ^2t/(2\mu\hbar)]T(b)\exp[-ip^2t/(2\mu\hbar)].
$$

The support takes the opposite impulse. The drive temporarily supplies the kinetic difference $(2pQ+Q^2)/(2\mu)$ and recovers it in the ideal free return. The two signs have the same scalar phase. Unmoved ports need matched phase compensation and all alternatives need equal free-flight intervals. Pulses, support, reversible label control, finite wave-packet overlap and an external duration are resources. No declaration of autonomous dynamics follows. Recoil during this interval can distinguish the devices, even though final momentum cannot. For purely kinetic velocity, $\int \Delta p\,dt=\mu a$ for one full relative step compared with a stationary reference. A meter of this integrated transient needs a time or response calibration and backaction accounting. A duplicated auxiliary moving mass could fake a support-only trace. A species-resolved particle measurement or a complete momentum ledger is stronger.

## The phase loop and the boundary

For $W=K(q)T(a)K(-q)T(-a)$ the bulk phase is $\exp(iqa/\hbar)$. A port counter with the diagonal phase response above gives it too. On an N-port cycle with $Z|j\rangle=z^j|j\rangle$ and T the cyclic shift, the analogous commutator has N−1 eigenvalues z and one $z^{1-N}$ at the seam. Its determinant is one. A constant phase on **all** slots requires $z^N=1$. At N=9 and $z=i$ the seam defect is $\sqrt2$. Such a test can expose a small wrapping register but cannot exclude a sufficiently large open register. Splitting each exchange into substeps does not alter the recorded overall permutation or phase if the partial operations compose to it. Counting arbitrarily inserted substeps as physical cells would change the inferred scale by convention.

## Even a gapped quantized pump does not lock the gap

Consider an infinite periodic array or a closed ring, with the two orbitals of each cell periodically repeated. In the first segment use, on each disjoint pair, $H=g(I-2|v\rangle\langle v|)$ for $g>0$, where

$$
|v\rangle=\cos(\theta/2)|A_j\rangle+\sin(\theta/2)|B_j\rangle,\qquad 0\le\theta\le\pi.
$$

For the second segment use the same expression with $A_j,B_j$ replaced by $B_j,A_{j+1}$. The intermediate Hamiltonian agrees at the junction and the final Hamiltonian equals the initial one. Each Bloch block has energies ±g. The adiabatically followed localized lower state advances one full cell, because during either segment the active dimers do not mix. The direction reverses on retracing the schedule. The pump explicitly has a clock, work source and physical or synthetic array. It does not demonstrate a spontaneous arrow. Within this model g is an independently tunable detuning and exchange scale. At fixed pitch and fixed particle masses, changing g and slowing the protocol accordingly preserves quantized displacement while changing the minimum gap $2g$. More precisely scaling all dimer energies by a factor λ and the duration by $1/\lambda$ preserves even the finite-duration unitary. No such rescaling of the free external recoil masses is necessary in the effective array. The script checks the eigenvectors and spectral invariants through both segments for gaps .5, 2 and 8. This is a counterexample to deriving H from local number conservation and winding. A law independently restricting which engineered couplings Nature admits requires experimental support.

## A conditional way out

After a common primary calibration select a *second*, independently validated interaction that supplies the same relative mechanical kick but has no label-dependent internal response. On a fixed bulk input one step and its inverse between opposite kicks then give phase $qa/\hbar$ for real transport and zero for the stationary register. Common propagation phases must be removed or bounded in a control. Choose q one quarter of the first-return impulse, so the forecast is $\pi/2$. If the reference error including imperfect closure is at most .05 rad, fringe visibility V is at least .8 and detection is unbiased, $P(+|\text{accepted},X)=(1+V\cos\phi)/2$ is at most .524990 for motion and at least .899500 for memory. Classify below .712245 as motion. Hoeffding gives either error at most .015961 for 59 independent accepted trials, below .05/3. The bound excludes calibration costs and is conditional on a locked accepted population. Record failed launches, ambiguous endpoints, reflections and loss per attempted word. Label-dependent survival invalidates this forecast.

If the second drive also couples to J with the calibrated slope, the two laws are again identical. A mere change of waveform or species without an independent bound on the internal response cannot establish translation. The experiment needs a material coupling standard, even if it uses no premarked metre stick.
