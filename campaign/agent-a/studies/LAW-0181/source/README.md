# A work ceiling for the logarithmic Hamiltonian

**Independent internal audit.** I received the [parent design](../protocol.md) and the [old work controls](../../LAW-0180/source/README.md). The [first design](protocol.md) was locally hashed before scoring. The [source gradient](lapse.md) followed the initial scores. This is an analytical result and a finite-strip calculation on the pure face sector. The full matter extension below is conditional. No experimental observations or claim of a gravitational field equation.

## A bound independent of the number of oscillations and the electric cutoff

Use a finite spatial lattice, unbounded integer electric labels and the symmetric positive transfer
$$
 a=8\operatorname{asinh}(m/2),\qquad D=\exp(-a\sum_e|E_e|),\qquad T=B^\dagger D B,\qquad H=-\log T.
$$
For pure faces B multiplies by the square root of the spatial weight. The inverse determinant of one square is proportional to $(\cosh a-\cos\theta)^{-1}$ since the four covariant differences have eigenvalues $2-2\cos[(\theta+2\pi n)/4]$. Its Fourier coefficients relative to the constant are $e^{-a|n|}$. A scalar transfer normalization shifts all energies equally. Use the same one in every sector.

Let j be an integer path current and W its Wilson multiplication. Endpoint apparatus charges change so W maps one physical sector into the next. Include both sectors or pull the target back to the initial space. W commutes with B. Electric labels shift by j, so with $c=a\sum_e|j_e|$,
$$
 e^{-c}T\le W^\dagger T W\le e^c T,\qquad
 -cI\le W^\dagger H W-H\le cI.
$$
The first inequality follows by diagonal comparison and congruence. For the second use the operator monotonicity of log, **without** splitting log across noncommuting factors. To handle eigenvalues arbitrarily near zero add $\epsilon I$ on both sides of the middle comparison, using $e^{-c}\le1\le e^c$ to sandwich by the similarly regularized outer operators. Take the limit as quadratic forms by spectral monotone convergence after a common constant shift. In particular finite-energy domains agree as form domains and the work difference is bounded.

This bounds the absolute **mean** energy change in any finite-energy state and the ground-energy difference by the variational principle. A two-energy-measurement work distribution need not have bounded support. The same proof extends if the mobile Wilson transfer factors as above with D tensored with identity and a matter operator B commuting with coordinate multiplication. Projection onto Gauss must allow the compensated endpoints. It does not bound a transfer that also removes or creates fermions, changes the material vacuum by hand, or changes the reservoir Hamiltonian.

At m=.1 one link contributes at most .399833520555 in inverse transfer steps. Thus the original pair of opposite single steps costs at most .7996670411 and the pair of two-step paths at most **1.5993340822**, including at separation eight on a connected torus. Under the same numerical unit identification this excludes 3, 6 and 5.36631 for those abrupt field impulses. The earlier numbers still hold for their own Gaussian Hamiltonian. Equating a transfer step to the old ℏ/J is an extra calibration. The zero-electric Hamiltonian of LAW-0180 had zero cost for this operation. Integer electric labels alone did not fix that cost.

## Sudden versus relaxed work

Use two independent open 1×2 strips, one per path, with opposite bottom-edge orientations. These test patches omit couplings between the paths. A loop basis x has one integer per square. Top fluxes are −x, bottom fluxes x+j and vertical fluxes are successive differences with zero outside. This solves Gauss with external endpoints. Compress B to $|x_i|\le K$ before forming the transfer, representing the shifted sectors with the same x range. This is a loop-basis truncation, not a wall on every electric label. The sampled Fourier coefficients use 4096 angles. [Numerical record](audit.log) · [calculation](audit.py).

Let ψ be the leading neutral transfer eigenvector and let $H_j$ use shifted bottom fluxes. Each strip contributes $\langle\psi|H_j|\psi\rangle-E_0$ suddenly and $\min H_j-E_0$ after ideal relaxation. Energies and variances add across these independent copies. The difference is available excitation energy, without an assumption of thermalization.

| K | Steps per path | Relaxed | Sudden | Variance |
|---:|---:|---:|---:|---:|
| 3 | 2 | .987818 | 1.150505 | .240554 |
| 5 | 2 | .979423 | 1.144528 | .243791 |
| 7 | 2 | .978423 | 1.143780 | .244174 |
| 9 | 2 | .978277 | 1.143669 | .244229 |
| 9 | 1 | .515339 | .575904 | .103456 |

The final mean changes are below .01. An immediate undo has zero work. Removing spatial weights saturates the bound with zero variance. Finite-cutoff convergence tests are numerical, without certified infinite-cutoff errors.

## Locality and conservation

On one open 1×3 strip let P and Q project onto zero flux on the first and last bottom links. For $y=(1,0,1)$, the magnitude of $\langle0|[P,[H,Q]]|y\rangle$ equals $|H_{0y}|$. Here 0 denotes a zero-loop **basis vector**, not the interacting vacuum. A sum of terms each missing at least one of those links would give zero. So does the trial generator $a\sum |E|-2\log B$ since its spatial term separates by plaquette. At K=1,2,3,4 the true magnitudes are .00004580, .00006883, .00006962, .00006933. For $y=(1,1,1),(1,0,-1)$ the last values .00099593 and .00005442 also clear the threshold but **miss** the final 1% change goal. This is evidence against a single-plaquette Hamiltonian on the tested strips. It neither demonstrates arbitrarily long tails nor rules out exponential localization. Locality of the Euclidean action alone does not supply a strictly local real-time stress.

One explicit energy partition at finite cutoff interpolates $B_s=B^s$, $D_s=D^s$ from identity to the full transfer. Expand $-\partial_s\log T_s$ linearly into insertions from each spatial face and each electric edge, then integrate each over $0\le s\le1$. This sums exactly to H. The derivative of log on a positive matrix acting on X is $\int_0^\infty (T+u)^{-1} X (T+u)^{-1}du$. Its support need not equal that of X. Assign these terms and all source, recoil and interaction energies to cells $h_x$. For a static generator $I_{xy}=i[h_x,h_y]$ obeys $I_{yx}=-I_{xy}$ and $\dot h_x=-\sum_y I_{xy}$. This is an exact conservation identity. Local decay of this assignment remains open.

## Battery and source redshift

Supply a two-level battery of gap b and two initially stationary support rotors with energy $K_R=(P_1^2+P_2^2)/8$. Use the compensated coupling $V=g\sigma^- W e^{i(\phi_1-\phi_2)}+\text{h.c.}$ where W acts on both paths. The forward branch gives the supports opposite impulses of one, costing .25 together. This is specified recoil, not a derivation of free momentum transport. With initial excited battery and field vacuum, $\Delta\langle H+K_R+V\rangle=bP_{down}$. In this two-sector coupling $\langle K_R\rangle=.25P_{down}$. At short continuous generator time t, $P_{down}=g^2t^2+O(t^4)$ in the finite strip. Its conditional field work tends to the sudden mean. All other launches count as battery up. The interaction pays the remaining balance. Switching or reading the battery can cost work. The paired actuator is correlated across two paths.

A uniform lapse scaling the total generator redshifts every gap by the same factor. This assumes the coupling to all energy. Assign recoil energy at each tail or its neighbor under $1\pm.01$ alternating by vertex parity. The difference is zero for opposite tail parities and .005 when both tails are even. This repeats the matched [prior recoil challenge](../../LAW-0180/source/README.md).

**Additional field test.** For two column lapses $u_1,u_2$, take $H[u]=\bar u(-\log T_\epsilon)$ where $\bar u$ is their mean and $\epsilon=(u_1-u_2)/(2\bar u)$. In $D_\epsilon$ weight the first bottom electric cost by $1+\epsilon$ and the second by $1-\epsilon$, leaving other terms unchanged. Swap the two assignments for a rival. This is an explicit alternative lapse postulate. Hold the unperturbed state fixed and compare energy changes, without assuming adiabatic following. At K=9, $\epsilon=.01$, the first-step paired field work differs by **.01139878**. The centered slope .5699390 becomes .5699392 at .001. The second-column reading reverses the sign and the two-step reading differs by less than 1e−9 by reflection. [Scores](lapse.log) · [code](lapse.py). The unperturbed and uniform calibrations do not select which assignment gravitates.

Run `bash replay.sh` with the parent environment. Five Z3 exclusions and one satisfiable density rival cover the absolute-value bound, old-work mismatch, conservation rearrangement and scalar lapse arithmetic. Operator order, the logarithm and physical interpretations are analytical. Duration and spatial units are supplied. A fundamental metric remains possible.
