# Can a single edge change do two jobs?

[Decision record](link-gate.md) · [Calculations](loops.py) · [Transcript](loops.log) · [Clock and ruler](clock.md)

The [passive field](atom.md) has two problems. The total charge cloud is too small for its ordinary positive self energy to fit inside its rest energy. Also, a Hamiltonian built only from electric flux and gauge-invariant closed loops commutes with the divergence at every site. Defects then cannot move. For a constructive alternative, let a single microscopic update move an endpoint, and let the **closed histories of the very same update** supply magnetic stiffness. This changes the model and no longer identifies the observed continuum field energy with the microscopic storage cost at every wavelength.

## Local law

Give a cubic graph arbitrarily oriented edges with integer flux $n_e$ and unit translations $S_e|n_e\rangle=|n_e+1\rangle$. Let $\partial$ be signed incidence and $Q=\partial n$. Use

$$H=\frac{\Delta}{2}\sum_x Q_x^2+\frac{u}{2}\sum_e n_e^2
-g\sum_e(S_e+S_e^\dagger).$$

The sole off-diagonal process is a unit edge change with amplitude −g. Two diagonal costs are independent inputs, as are the graph, integers, Hilbert space and quantum superposition law. This is not a parameter-free unification. There is no independently supplied magnetic term. A change increments one end and decrements the other. In a sector with an endpoint it can move it one edge. On a closed graph the total divergence vanishes. Use a compensator far away or a boundary flux for a single charge. A finite region with nonzero net charge must have outward flux. That conservation permits a stable lowest excitation at fixed charge if it is deconfined. A neutral pair may annihilate. There is no derivation of fermionic statistics, a unique electron, or a normalizable isolated charged pole.

Microscopic Q at a vertex does **not** commute with the translation term. Equivalently adjoin a site rotor with integer charge constrained to equal the divergence, decorating each link shift with the matching two rotor shifts. The constraint then commutes with every move. Eliminating the redundant rotor reproduces the flux basis. Within $Q=0$, products returning to the subspace are closed and gauge invariant. This is related to [rotor emergence](https://arxiv.org/abs/hep-th/0507118), [quantum spin ice](https://arxiv.org/abs/cond-mat/0305401), [optical analogues](https://arxiv.org/abs/cond-mat/0605154) and [2026 proposals for state preparation](https://arxiv.org/abs/2604.24744). We do not claim the rotor or the loop mechanism is new.

## From virtual histories to a field

Use $\hbar=1$, link pitch one, $r=g/\Delta\ll1$ and $u/\Delta=O(r^4)$ on low-flux configurations. Project onto zero defects. One change costs Δ. Two opposite changes can undo each other but generate no curl. On a cubic graph without short wrapping cycles the smallest nontrivial closed path is a square. The 24 orders for one orientation have first and third intermediate energies Δ. Sixteen have adjacent first edges so the middle energy is Δ. Eight have opposite edges and energy $2\Delta$. No intermediate state is in the projected space, so no disconnected subtraction changes this off-diagonal matrix element. The three negative energy denominators give

$$-J=-\frac{g^4}{\Delta^3}(16+8/2),\qquad
H_{\rm low}=\frac{u}{2}\sum n_e^2-K\sum_\square\cos(\operatorname{curl}A)+\cdots,\quad K=2J=40\Delta r^4.$$

Here $S_e=e^{iA_e}$. Constants have been dropped. Flux-dependent terms from the second-order denominators are suppressed in this regime. Higher orders and high flux require a separate control. The coefficient can be computed without a microscopic timestamp by summing ordered histories with resolvent denominators. Those denominators still supply energy ratios. A true real-time evolution needs a Hamiltonian interpretation.

In the weak-fluctuation harmonic phase the incidence identities remove the longitudinal mode. For nonzero wavevector the two transverse eigenfrequencies satisfy

$$\omega^2=uK\lambda,\quad \lambda=4\sum_{j=1}^{3}\sin^2(k_j/2),\quad c_*=\sqrt{uK}.$$

Minimizing $u\|n\|^2/2$ at prescribed divergence gives $U=(u/2)Q^T(\partial\partial^T)^+ Q$. In three large dimensions the opposite-charge cross term approaches $-u/(4\pi d)$. Thus $\alpha_*=\sqrt{u/K}/(4\pi)$ for unit charges. This ties static forces to waves **if** the compact theory is in the appropriate phase. It does not establish a photon pole on the rough compact measure of 0508. That is a different generator. The discrete inverse-Laplacian result uses the harmonic approximation with real relaxed flux. Exact integer flux eigenstates need not realize its minimum.

## A quantitative conflict between light and inertia

At leading order for a freely translated endpoint, assume coherent hopping of amplitude g in a smooth background. Then
$$E(p)=\Delta/2-2g\sum_j\cos p_j+\cdots=M+g|p|^2+\cdots,$$
with $M/\Delta=1/2-6r+O(r^2)$ including the band minimum. Thus the ratio of kinetic mass times photon speed squared to rest energy is

$$\eta=\frac{c_*^2}{2gM}=\frac{(160\pi\alpha_*)^2 r^7}{1-12r}$$

at this order. Pitch, time conversion and the overall energy cancel. A common relativistic dispersion requires one. This is the difficulty with making a clock from the same exchange. A charge takes one change to move, while the field stiffness takes four. Holding the observed long-distance α fixed ties the electric stiffness to the fourth-order coefficient.

| $g/\Delta$ | $K/\Delta$ | $c_*$ in units of pitch times Δ/ℏ | $\eta$ |
|---:|---:|---:|---:|
| .010 | .00000040 | .00000003668 | $1.53\,10^{-13}$ |
| .025 | .000015625 | .000001433 | $1.17\,10^{-10}$ |
| .050 | .000250 | .00002293 | $2.63\,10^{-8}$ |

The leading ratio increases on this interval. Even multiplying K by ten at fixed α, reducing the hopping by ten and halving the rest energy only brings the upper value to .0000526. At .05 matching would require a coherent hopping fraction near $2.63\,10^{-8}$ holding M and the field fixed, or a factor about 6,169 in K holding α and the matter dispersion fixed. The formal near-gap-closing fit outside the interval is not controlled. Dressing by slow photons might be nonperturbative, so the calculation rules out the **unsuppressed hopping interpretation**. It does not put a lower bound on the exact charged-sector bandwidth. The leading massless branch itself ends at $2\sqrt3 c_*$, below .0004 M at .05. Two photons of this branch cannot carry the energy of annihilation. Higher bands would have to couple to the observed electromagnetic channel. This is a separate problem from the kinetic coefficient.

### Measurements independent of a fitted electron rest energy

Carry [the 0507 recoil calibration](../LAW-0507/clock.md) into [a direct annihilation measurement](https://doi.org/10.1143/JPSJ.53.4125). With $b=h/m_{\rm Rb}=4.59135925890(65)\,10^{-9}$ m²/s, atomic mass ratio $86.9091805291/.000548579909067$, and the measured photon speed, the kinetic energy scale is $hc^2/(b m_{\rm Rb}/m_e)=510998.951$ eV. The germanium detector measurement using ice and a positronium binding correction gives 511003.1 ± 3.2 eV per particle. The ratio is **.9999919 ± .0000063**, dominated by the older annihilation experiment. It is about 1.30 measurement SE below unity. This test assumes ordinary recoil phase, the mass ratio from trapped-ion analysis and transferable detector energy calibration. It would take order-unity errors to restore the leading model. Even allowing 1% absolute calibration uncertainty, the Gaussian log likelihood relative to a saturated mean is below −4900 at the best leading ratio. No precision likelihood for uncalculated strong dressing is available.

The triplet positronium [1S–2S interval](https://doi.org/10.1103/PhysRevLett.70.1397) gives $h\nu/[(3\alpha^2/16)E_{\rm ann}]=.999924$ at leading binding order. This uses the same annihilation reading. The [more recent optical result](https://arxiv.org/abs/2512.16018) changes the ratio by less than $10^{-8}$. Conventional higher-order effects matter at this precision. The check grants a bound pair, a Coulomb regime and ordinary phase conversion. In the proposed leading band the required annihilation channel is missing, so the comparisons are necessary matching conditions, not predictions for actual crystals from this graph.

## Numerical and laboratory checks

Fix the gauge phases externally on a four-site auxiliary ring with $u=0$, twist Φ, site rotor charges and the same Δ and g. Diagonalize the charge-transfer problem at total charge zero and one. This measures the virtual energy in a prescribed background, not the photon gap of a quantized one-plaquette gauge theory. The odd harmonic estimator $[E_0(\pi)-E_0(0)]/2$ divided by $40\Delta r^4$ gives .99864, .99153, .96648 for the three r values. The gap twist estimator $[(E_1-E_0)(\pi/2)-(E_1-E_0)(0)]/[2(1-\cos(\pi/8))]$ divided by g gives 1.040, 1.100 and 1.189. These contain higher harmonics. Cutoffs $|Q_j|\le2,3,4$ and reversal Φ to −Φ check truncation and symmetry. The four-site gap involves two neighbors per vertex, unlike six in the bulk. There is no thermodynamic extrapolation.

[Dai et al., Eq. 1 and Fig. 2](https://arxiv.org/pdf/1602.05709) measured 21.6(4) and 2.9(1) Hz in optical plaquettes. Their effective Hubbard transition element is about $40 J_x^2J_y^2/U^3$, with two-state oscillation frequency twice that element divided by h. At reported hopping ratios (.12,.11) and (.064,.075), inferred $U/h$ values are 1550 ± 29 and 1573 ± 54 Hz if only frequency errors are propagated. Assuming identical U predicts ratio 7.56 compared to 7.45 ± .29. Lattice depths change, U need not be fixed, ratios are rounded and the paper reports additional tunneling processes. This confirms the scale is experimentally accessible. It gives no evidence for a vacuum rotor, and the Hubbard matrix element differs from our J.

**New control.** Double the independently calibrated g from .025 to .05 at fixed Δ in a phased rotor emulator. Leading curl response grows by 16 and endpoint hopping by 2. The finite auxiliary calculation instead predicts about 15.60 and 2.16 for the specified twist estimators. A model with an independent, constant plaquette term matched only at .025 predicts no corresponding increase from that term. Vary the sign of the imposed phase, measure the zero- and one-charge gaps and track drift in Δ. For a 15.6 versus 1 ratio, a combined SE below 3.35 gives approximately 90% Gaussian power at the conservative threshold. An independent coefficient scripted to track the fourth power would require additional controls, including another loop shape.

## A constraint on attempts to repair the model

Grant a fixed nonzero long-distance α. If the first magnetic stiffness is of order $r^p$, the renormalized coherent endpoint hopping is of order $r^j$ and the rest gap tends to a nonzero constant, the ratio $\eta$ scales as $r^{2p-j}$. Analytic strong-coupling histories can give a finite, nonzero limiting ratio only when **j=2p**. For a square this requires motion first appearing in eighth order. Coefficients would still have to match. A gap vanishing as $r^s$ changes the necessary relation to $j+s=2p$.

For example, try to forbid direct hopping with a local selection rule permitting only changes $(0,0)\leftrightarrow(+1,-1)$ and charge reversal, with identical signs of all hopping matrix elements. A vacuum square survives by first making two pairs on opposite edges and then annihilating across them. Eight orders per orientation remain with middle cost $2\Delta$, giving $K=8g^4/\Delta^3$. But start instead with $(+,0,0)$ on a length-two path. Creating the pair on the empty edge gives $(+,-,+)$ and annihilating the first pair leaves $(0,0,+)$. The intermediate state costs Δ over the initial state. There is an unavoidable two-edge hopping element of magnitude $g^2/\Delta$ at this order because the intermediate state is unique on a straight path, all denominators have the same sign and the paths share the same background. This restricted repair gives j=2, still far too early. This argument uses local charge-only rules and a coherent low-energy expansion. It leaves open destructive interference, a closing gap, critical dynamics and nonanalytic photon dressing. It suggests testing the *order of open and closed amplitudes together* before fitting their scales.
