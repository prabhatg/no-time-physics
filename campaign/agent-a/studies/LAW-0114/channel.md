# Can a passive carrier implement the target phase?

[Report](README.md) · [Initial test](protocol.md) · [Link proposal](return.md) · [Joint test](joint.md)

This is an implementation test of the previous nonlinear clock phase. The weak-field wave model supplies no special hardware for this operation. Keep the distinction explicit.

## The on-site potential fails

In the one-excitation sector take constant diagonal energy $3J$, nearest-neighbor hopping $-J$, and two diagonal energy-controlled potentials 16 sites apart. A free wave has energy $3J-2J\cos k$. Set $2J\sin k_0/\hbar=16/\ell$ for $k_0=\pi/2+\pi/64$ and the inherited nominal flight $\ell=8.960803558$. This defines group travel in a chosen lattice. For $a_0=4(1-\sqrt{.525})+.006$ and $s(a)=\sqrt{1-(a-a^2/8)/5}$ define

$$
\theta(x)=-7.55\,\delta_B[s(a_0+x)-s(a_0)]/\hbar .
$$

For a probe gap .02, $\theta=.00465415214$. Target $e^{i\theta m}$ on outer energy label $m$. The potentials divided by $2J\sin k_0$ are $.2\theta(x)/\theta(.02)$ and $-\theta(.02)m/.2$. These signed potentials represent a hypothesis about couplings, selected to match the leading small-potential mixed phase at the center. Input calibration does not predict the value of gravity. Work in the fixed one-excitation sector only. A bosonic extension with strongly attractive defects would need a stability analysis.

Continuity and the defect-site difference equation yield $t=1/(1+iV/(2J\sin k))$ and $r=t-1$. Summing excursions with $z=e^{2ikD}$ gives

$$
T=\frac{t_A t_B}{1-r_A r_B z},\qquad
R=r_A+\frac{t_A^2 r_B z}{1-r_A r_B z}.
$$

After stripping the calibrated individual transmission phases at the central momentum, write $u_{xm}=(T,R)_{xm}$. The measured coherence averages $u_{0m}^\dagger u_{xm}$ over momentum and the launched energy distribution. Projecting only onto transmission can falsely suggest the correct phase. Ideal outer focus averages $\|\sum_m p_m u_{xm}\|^2$ over momentum. The marked-path rival assigns mutually orthogonal states to the prompt reflection and every subsequent exit direction and visit count. Its probabilities are geometric series. Only the first pair of exits overlaps the zero-A reference. The strictly causal walk uses the central lossless scattering matrices, one shift per step. Hopping has a different front. For a point input in the clean infinite chain, displacement $D$ has amplitude of modulus $|J_D(2Jt/\hbar)|$ with Bessel function $J_D$. Thus a group delay cannot enforce a strict cone.

**Two exclusions.** First, with $w=r_A r_B z$, the complex denominator lies on the circle centered at 1 of radius $|w|$. Its phase has sine bounded by $|w|$ because $|w|^2|1-w|^2-(\mathrm{Im}\,w)^2=(\mathrm{Re}\,w-|w|^2)^2$. Two individual transmissions above .999 constrain the residual transmitted phase to at most $\arcsin(.001)$. Equal intensities alone do not suffice. Flipping each potential between dimensionless ±1 with $z=i$ keeps the individual intensities at .5 but permits a four-corner phase of −.92730 radians.

Second, at $m=0$ the outer barrier vanishes. The reference transmits completely. The other branch has overlap modulus at most $1/\sqrt{1+(.2\sin k_0)^2}$. All other overlaps are at most one. Thus even optimal phase alignment costs a deficit at least .00136365 after weighting by the binomial midpoint. This exceeds the target loss plus tolerance .000381171. Changing only B while keeping its zero label transparent cannot fix it.

## Autonomous reversible links

On a folded open path replace hopping into site $j$ by $-J U_j$ and the reverse by $-J U_j^\dagger$. All operations are static. A register moves with the carrier. With $W_j=U_j\cdots U_1$ starting before all gates and $\mathcal W=\sum_j |j\rangle\langle j|\otimes W_j$, the hopping operator is $\mathcal W H_{\rm free}\mathcal W^\dagger$. Every path ending at the same site acts identically, even if it repeatedly backtracks. The dressed local energies commute with the controls. This is why the free propagation law survives exactly. The identity assumes a single open path, ideal reciprocal links, no uncontrolled copies and no alternate path with a different unitary product.

From B to A, back to B and on to A, place four gates on entry into sites 0,16,32,48. The input register coordinate $j$ has a sine envelope on $0,\ldots,W-1$ with center $c_0=(W-1)/2$. The energy label $k=m+L/2$ translates the register by $k$ at B, requiring $W+L$ levels. A imprints $g(j+k-c_0-L/2)$ radians, B undoes the translation, and A imprints $-g(j-c_0)$. Their sum is $gm$. Here $g$ is the same function $\theta(x)$ evaluated on A's energy offset and scaled for the actual B step. The coupling area 7.55 is built into the gate. A coherent output anywhere past 48 has exactly the desired phase. Probability still in transit can spoil the unconditional signal. For a probe the five spatial regions have coherences $1,1,V C,V C,V$, where $V=\cos(g/2)^L$ and $C$ is the centered characteristic function of the register probabilities. Sum these with the instantaneous site weights. In the copy challenge an unread label is assumed left behind after the first shift, dephasing B at completed unshift. This is a diagnostic reduced-state channel. A permanently recording environment on every backtrack would require new propagation dynamics.

## Joint signs and resource limits

Use separate dressed local clocks, with the loaded **linear** rates of LAW-0113 and their memory links. We remove its instantaneous mixed potential while the carrier acts. Free pointer occupation is binomial with success parameter $\sin^2(N_i\delta_i t/(2\hbar))$. The gates coherently mix ready and retained amplitudes with sine $\sqrt{.72}$, then retained and unused tags with sine $\sqrt{2/3}$. Divert 1/8 of unresolved weight before attempt seven and all remaining after eight. Two shadow tags preserve the late flag. Sum each new sign weight times the probability of being at or beyond its position. The launch table retains the four-quantum material, radar and acknowledgement probabilities. In the separate storage study elapsed time starts at the earlier trigger. In the combined test the path packet is initialized once both are active, with the earlier timer already advanced by the lag. This assumes launch coordination. There is no subsequent timed gate.

The off-diagonal hopping current into site $j$ is the rotation rate times $\sqrt{j(L-j+1)P_{j-1}P_j}$ with the sign reversed after the turning point. Integration over a complete cycle tests reversibility. A stored sign is a snapshot, with a finite interval of reliability. For a fully traversed active register and unbiased signs the coarse first-time and flag entropy is 2.87821 bits per device. Ideal erasure of that classical record without side information would cost 1.995 times the bath thermal energy per device. Coherent reversal erases the evidence. No dissipative reset or passive storage forever is demonstrated.

The completed phase changes the launched pair's state vector by norm

$$
\epsilon^2=\sum_{ik}p_i p_k\left|e^{i\theta(\delta_A m_i)m_k}-1\right|^2 .
$$

For normalized pure states the trace distance is bounded by their vector difference, so the probability of the joint sign projector changes by at most $\epsilon$. This holds with arbitrary prior free phases, also branch by branch. With $C_f$ the probability past the final link, $P_s$ the unconditioned free sign weight and $P_a$ the weight of two active devices, a joint lower bound is $C_f\max(0,P_s-P_a\epsilon)$. It counts all losses. It is not a bound on a conditional readout with failed trials discarded. The numerical evaluation is over 97 checkpoints per interval.

The new timer preserves half span $E=L\delta/2$. Its launch variance is $E^2/L$. Thus eight times as many positions reduce energy variance by eight. Keeping the former variance would require $\sqrt{8}E$ plus the tag stock, beyond .006 at either contact. This obstruction concerns this launch state and spectrum. A real site controller, reference, lattice fabrication, routing supports, injected packet and their complete gravitational stresses remain physical inputs. The free packet costs $3J=.000268156$ separately. Ideal unitary links remove explicit switching work, without eliminating preparation costs.
