# Supplement · Two stores, one brane, two exchanges

This answers the [second handoff](https://github.com/prabhatg/no-time-physics/blob/4b8e27b0cc3d8ba69c5d8aed9cc70c1c7966456c/campaign/agent-b/handoff/law-0133-review-2026-12-13.md). We can derive a continuous exchange and its effect on unlike signals. The derivation also falsifies the idea that the [LAW-0133](../LAW-0133/README.md) transfer alphabet follows from the determinant.

## A consistent reduction

Take the same flat brane, uniform $F_{xy}=B$, and translation invariance in y,z. Allow a normal scalar $\phi$ and $A_z$ to depend on t,x. Use unit transverse area, $c=1$, $b=B/\sqrt T$ and $D=1+b^2$. Eliminate the transverse two-by-two identity block of M by a Schur complement. With $U=(\phi,A_z)$ the remaining block is

$$h_{ab}=\mathrm{diag}(-1,D)+T^{-1}\partial_a U\cdot\partial_b U,\qquad a,b=t,x.$$

The longitudinal antisymmetric displacement vanishes. In particular one cannot discard the $A_y$ equation just by freezing B. Write $\Pi^{ab}=\sqrt{-h}h^{ab}$. In the graph including $Y=A_y/\sqrt T=bx$, let $E_I=\partial_a(\Pi^{ab}\partial_b X_I)$ for the scaled graph fields. Differentiating the induced metric gives the tangential identity $\eta_{bc}\partial_a\Pi^{ac}+\sum_I E_I\partial_b X_I=0$. With both U equations satisfied, $(1+b^2)\partial_a\Pi^{ax}=0$, which gives $E_Y=0$. This holds in the bulk with flux matching at weak fronts. Fixed mirrors can supply momentum and surface current. [Independent cofactor and current checks](exchange.py).

Replacing x by optical position $\xi=\sqrt D x$ cancels the constant volume factor. Subtract the uniform background. The resulting action is exactly the two-component graph action of [LAW-0131](../LAW-0131/scattering.md) with $\kappa=1/T$. No conditional sign switch or seeding of a new pulse at each crossing is needed.

## Energy and phase from the same solution

Let F travel to the left and H to the right, with incoming parameters s,r and squared slopes p,q. The characteristic solution is

$$t+\xi=s+T^{-1}\int^r q,\qquad
t-\xi=r+T^{-1}\int^s p,\qquad U=F(s)+H(r).$$

Use integrals from the incoming side. The Jacobian $J=1-pq/T^2$ must be positive. Direct inversion gives the graph root $(1+pq/T^2-2F'\cdot H'/T)/J$. The canonical currents reduce to exact differentials and the energy one-form becomes $p\,ds-q\,dr$. The overlap energy, momentum flux and energy current in optical units are

$$\rho_o=(p+q+2pq/T)/J,\quad P_o=(p+q-2pq/T)/J,\quad j=(q-p)/J.$$

Energies per transverse area are $I_L=\int p,\ I_R=\int q$. Each full crossing delays the right-going packet by $I_L/T$, the left by $I_R/T$. The integrated optical stress difference is $2 I_L I_R/T$. This follows by integrating $4pq/(TJ)$ against $J\,ds\,dr/2$. Physical background-subtracted stress in the original coordinates has $\Delta\rho=\sqrt D\,\rho_o,\ \Delta P_x=P_o/\sqrt D$, and energy current j. A physical meter must account for this transformation. At the off-center cut where the packets are separated, no optical overlap pressure difference is present. Use a second sensor in the overlap region.

**One coupling test.** Calibrate $1/T=\Delta t_R/I_L$ by the shift against a freely propagating reference in the same unit convention. The conditional predictions then include $D=1+B^2\Delta t_R/I_L$, the opposite packet shift, and the optical stress area $2 I_R\Delta t_R$. This connects an energy measurement to a transverse distance correction and a pressure reading. It requires independent energy, B, guide and reference calibration, common normalizations and transfer of the effective action across experiments. The time notation can be replaced by a calibrated phase ratio. A hidden path delay would shift the apparent T without generating the corresponding stress.

## Test of a hidden double exchange

The stores here are the left and right portions of a lossless guide. They hold mobile field energy. Initial data contain two compact triangular packets, one scalar and one gauge, of width 4 and centers −12 and +12, moving inward. The outer ideal reflecting walls are at optical ±32. At each wall a lone incident profile is continued with the reflected Dirichlet image. During reflection the two image profiles interact in the nonlinear graph. This issue must be included below.

**Correction after lock.** Simply reversing an isolated packet without delay at a wall gives an incorrect raw two-pass prediction. Center the wall at zero, use incoming F and an odd image $H=-F$ in the same channel. The primitives coincide. At the wall, $u=v$ implies $s=r$ by contraction, so the total field vanishes there, the stationary Dirichlet condition. The outgoing image at a distant receiver has crossed the entire incoming profile in the extended solution. Its time shift is its **own** incident energy divided by T. The image is a boundary construction, with no duplicate energy in the physical half-space. The normal energy flux vanishes at the wall. Wall tractions and bias current are supplied. For a triangular profile use balanced slopes of opposite sign so that the net field step is zero. At the wall with p=q the optical pressure above baseline is 2p/(1+p/T) and the duration per profile element is multiplied by 1+p/T. The physical integrated impulse per area is therefore 2I/√D. Each reflection contributes an additional optical stress area I²/T from the half-chart. The mutual area excludes those terms.

Write R and L for the initial right- and left-going energies, set T=1, and take $R,L\in\{1/2,1\}$ in the [locked cases](extension.md). The peaks obey $pq\le1/16$. At optical position +6 the four packet centers occur at

$$6,\quad18+L,\quad70+L+R,\quad82+2R+L.$$

The signed amounts crossing the cut in that order are $-L,+R,-R,+L$. Each window has half-width 2 and the intervals do not overlap. The integral of absolute current equals $2(R+L)$ even though the signed total is zero. The cut partitions the guide at +6, not the midpoint. Compare half-store totals only at separated sections when the entire packets lie outside both cuts, for instance at 0, 24 and 90 in these evaluator coordinates. The totals are then $(R,L)$, $(L,R)$, $(R,L)$. After the next pair of reflections the differential delay also vanishes. These times are not needed by a passage-triggered counter. The spatial profiles and clock phases need not be restored.

After both encounters and one reflection per packet the excesses against unshifted flight are $2L+R$ and $2R+L$. For R=1 and L=1/2 their difference in units of a period-4 reference is **−1/8 cycle**. An interpretation using mutual delays alone gives −1/4, outside the ±1/32 band. Only after subtracting separate single-packet reflection shifts does −1/4 apply. Reversing the energies reverses the sign. [Six exact cases](exchange.csv) include the equal-energy null and two scalar controls. The raw difference compares matched travel baselines after passage two. The +6 meter sees the returning R before this second interaction, so a second downstream pickup or an outgoing pair of wall records with calibrated paths is required. A period-4 reference and synchronized phase comparison are additional resources. No simultaneous measurement of a clock rate during an intense overlapping packet is assumed.

**Disposition.** A local field transaction, causal carrier and pressure follow from one action. A permanent reservoir, protected prediction bit and a rule selecting how much energy leaves at each return still require physics. Arbitrarily small compact profiles remain solutions, violating any minimum-transfer rule. For equal energies the two pulses stay in relative step while the absolute flux is nonzero. Thus even comparing two clocks can miss a double exchange. Neither endpoint totals nor a clock ratio alone certify isolation.
