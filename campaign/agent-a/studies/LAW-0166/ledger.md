# What a common kinetic energy predicts

**CONDITIONAL assumptions.** Flat Einstein or fixed-sector four-volume gravity with a canonical field, arbitrary potential and constant offset, conserved dust and radiation, geometric optics, no extra rolling components. Use $n=\ln(1+z)$, primes for n derivatives, $E=H/H_0$, $D=E^2-\Omega_m e^{3n}-\Omega_r e^{4n}$, $\chi=\phi/(\sqrt2\bar M_P)$, $v=\dot\chi/H$, $K=v^2$. Matter probes are spectators. If the masses of the cosmological dust change appreciably, use the Raychaudhuri kinetic combination $(E^2)'-3\rho_m/\rho_{c0}-4\rho_r/\rho_{c0}$ with independently evolved densities in place of D′. Treating exchanging matter as conserved can fake a failure.

**VERIFIED identity under those assumptions.** Continuity gives $D'=2E^2K=3D(1+w_{\rm DE})$. For each signed linear channel $O_i=b_i+c_i\chi$,
$$
 E O_i'=-Ev c_i,\quad
 \frac{D'}{(EO_i')^2}=\frac{2}{c_i^2},\qquad
 \mathcal C_{ij}(n)=\frac{2E^2O_i'O_j'}{D'}=c_i c_j.
$$
The nonzero matrix must be **the same at different redshifts**. An outer product at one redshift always has rank at most one. Cross multiply before testing zeros. A true stall forces every finite-slope rate to vanish. Vanishing rates alone need not imply a stall. Signs between bins must be continuous except across stalls. A common additive offset drops out. A redshift-dependent response or calibration can mimic extra fields.

| Channel | Linear reading or equivalent | Required control |
|---|---|---|
| Polarization | $c_\beta=-g_{\phi\gamma}\bar M_P/\sqrt2$ in radians | Sign, frequency, winding modulo π, source and emission kernel |
| Atomic | $\ln\alpha,\ln\mu$ with their own constant slopes | Independent transitions and nuclear sensitivities, same mass convention as LAW-0163 |
| Spin | $\int\Delta\omega\,dt/u_\parallel$ has slope $\sqrt2 C_f\bar M_P/f$ for signed $\Delta\omega=C_fu_\parallel\dot\phi/f$ | Remove magnetic coupling, reverse direction, avoid velocity nodes |
| Relative masses | $\ln(m_i/m_j)$ has slope $b_i^m-b_j^m$ | Independent mass-ratio measurements or justified composition model |
| Free fall | A source response to these slopes | No direct identification of η with a linear reading |

**VERIFIED force bridge.** Suppress superscript m on mass slopes. With unscreened long-range scalar acceleration proportional to $G_{si}=1+b_s b_i$, write $u_i=vb_i$ and $\eta_s=2(G_{si}-G_{sj})/(G_{si}+G_{sj})$. Then
$$
\eta_s[K+u_s(u_i+u_j)/2]=u_s(u_i-u_j).
$$
For pure electromagnetic variation set $b_i=Q_e^i c_\alpha$ and neglect the small denominator correction. This gives [LAW-0163](../LAW-0163/transfer.md) $\eta_s(1+w)=2(\dot{\ln\alpha}/H)^2 Q_e^s\Delta Q_e/(3\Omega_{\rm DE})$, where $\Omega_{\rm DE}=D/E^2$. For arbitrary mass slopes compare matched sources i,j, $R_s=(2+\eta_s)/(2-\eta_s)$ and $t=u_i-u_j$. The determinant and second difference of the two-body G matrix both equal $(b_i-b_j)^2$. Thus [LAW-0164](../LAW-0164/joint.md) becomes
$$
K(R_i-2+1/R_j)^2=t^2(R_i/R_j-1).
$$
Since $t=-[\ln(m_i/m_j)]'$, the nondegenerate case reads $D'/(E O')^2=2(R_i/R_j-1)/(R_i-2+1/R_j)^2$. The force readings fix the normalization for this channel. The rotation case recovers [LAW-0165](../LAW-0165/signatures.md) directly. Neither free fall nor spin frequency itself should be differentiated as though it were a field coordinate. A static scalar can mediate a force.

**CONDITIONAL contrast.** Pure shift with frozen CP-even parameters has zero α, μ and spin-averaged scalar free-fall responses. Its swap equation reduces to 0=0. The spin coefficient is independent of the photon anomaly in the general trial. CP violation, changing saxions and higher-order forces can lift these zeros. Earlier CP-even Yb⁺ E3/Cs to E3/E2 drift ratios remain 117643/93130 versus −3.68718 for the r=36 comparison. Pure shift gives undefined 0/0. Simultaneous nonzero drifts require a different or enlarged model.

## How many fields do these records require?

**VERIFIED extension.** With canonical field vector and velocity v, replace K by its squared norm. The matrix becomes $(C\hat v)(C\hat v)^T$ for response rows C. A turn from (1,0) to (0,1) swaps two orthogonal responses at fixed kinetic energy. Velocities (1,2) and (2,4) pass. A turn invisible to the measured projections can also pass. Forces can reveal stationary components. With B the material slope matrix, $\mathbf u=Bv$,
$$
K(G-\mathbf1\mathbf1^T)-\mathbf u\mathbf u^T
=B(KI-vv^T)B^T\succeq0 .
$$
At nonzero K the residual has rank at most the number of canonical fields minus one. A nonzero residual falsifies a single scalar with these assumptions. With $b_i=(1,1), b_j=(0,1), v=(1,0)$ the entries are 3,2,2, so the swap gives 1/4 versus 1/2 even though only one component moves.

**VERIFIED exploratory scale-free extension.** Use matched sources of at least three materials. For reference 0 measure $r_{si}=G_{si}/G_{s0}$, correcting for source geometry. Reciprocity gives $A_{si}=r_{si}r_{0s}=G_{si}/G_{00}$. Test symmetry first. Let L form differences from 0. Then $LAL^T=(LB)(LB)^T/G_{00}$. Its rank lower-bounds the number of force directions without an absolute Newton calibration. A single rolling source requires this matrix proportional to $(L\mathbf u)(L\mathbf u)^T$ whenever differential drifts are nonzero. The matched-pair relation tests the remaining kinetic amplitude. This requires many measured compositions and relative mass drifts. Atomic ratios alone do not reconstruct universal mass changes.

## Do clocks tick in fixed proportion?

**VERIFIED reduction.** In the [Henneaux–Teitelboim conventions](../LAW-0165/clocks.md) use physical cell volume V and $\dot T=NV$ at lapse N. With other kinetic degrees frozen, nonkinetic density U and $p_T=\bar M_P^2\Lambda$,
$$
p_T-3p_V^2/(4\bar M_P^2)+p_\phi^2/(2V^2)+U=0,\quad
i\hbar\partial_T\Psi=[3\hbar^2\partial_V^2/(4\bar M_P^2)-\hbar^2\partial_\phi^2/(2V^2)+U]\Psi .
$$
Choose ordering, domain and a WKB packet. On a monotone branch the Hamilton–Jacobi solution gives $p_\phi=\sigma V\sqrt{3p_V^2/(2\bar M_P^2)-2(p_T+U)}$ and reduced generator $-p_\phi$. This is local. A φ-dependent quantum square root produces a derivative term when squared. Positivity and branch separation require further analysis. The trial starts at rest and then rolls monotonically. A compact coordinate needs an unwrapped branch. T increases through scalar turning points.

**REFUTED universal tick ratio.** The signed kinetic length integrates $\pm\sqrt{D'/2}\,dn/E=d\chi$ with the sign chosen for each branch. Only this clock and linear responses are proportional. The trial rotation per unit n changes by a factor above ten between z=0 and 2. Density D, scale factor, proper time and four-volume have different increments. In particular $d\phi/dT=p_\phi/V^2$ in proper-time conventions. No measurement here distinguishes fundamental time from a relational description. A time coordinate may be removed while the reference, boundary state and retained phase still carry physical information.

**CONDITIONAL records.** Apply [B232/T619](../../../../docs/theory-B232-T620.md) locally. Prepare independent drives and label routes before outcomes. Store winding and signed phase, bin membership, link calibration, rejected, lost, erased and unfinished attempts per preparation. Never pair by final readings. Require $E[r-\Delta V_{\rm local}\mid{\rm past}]=0$, integrable stopping and equal prescribed terminal potentials for mean agreement. A cosmological reconstruction cannot supply the local martingale hypothesis. Independent paths with equal four-volume still admit 720 versus 719 cycles. The actual T619 normalized mean-square law remains $4/3+62/(3L^2)-32/L^3$ and no universal quantum variance follows from this ledger. The spatial check here uses independent transverse and radial BAO information, with a shared acoustic ruler and survey processing. It does not derive a spatial metric from event records.
