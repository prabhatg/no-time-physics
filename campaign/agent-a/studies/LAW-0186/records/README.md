# Physical audit of measurement and statistical mechanics

**A positive transfer can support an externally started interferometer. Its Gibbs state alone gives no start signal.** A charge shift changes the gauge and matter state even on a failed detection. The recovered modulation depends strongly on this feedback and on the acceptance rule. The raw impulse failed a numerical stability test. The bounded-bandwidth extension passes that particular test.

This is an independent small-system challenge to the **nearest** fallback of LAW-0186. It drops two spatial axes and keeps two sites on a circle with two oppositely oriented links. It has neither a transverse photon nor a long baseline. No improved-action, 3D or speed claim follows. [Design](protocol.md) and [subsequent extension](bandwidth.md) have separate hashes. Period 12 was added for comparison with the main calculation. The mesh choices are exploratory.

## Physical Hilbert space and a deceptive control

Write the complex field as $\sqrt x e^{iχ}$, with measure $dx\,dχ/(2π)$ and Haar links. The matter action is $m^2\sum x_i+h\sum_{ij}|φ_i-e^{iθ_{ij}}φ_j|^2$ with m=.1, h=.25, counting each forward bond once. The two spatial link angles transform by adding the phase at the source and subtracting that at the target. The invariant angles are $a=θ_{12}+χ_2-χ_1$ and $b=θ_{21}+χ_1-χ_2$. A basis character $e^{i(ka+lb)}$ has electric integers k,l and scalar charges l−k,k−l. Total charge is zero. Include **all** windings in the analytic model. The numerical cutoff is specified below.

With a temporal face factor $G(φ)=e^{2\cos φ}$ let $c_j=I_j(2)/I_0(2)$. Write $X=(x,y)$ for the radial variables of the two sites. In temporal gauge project each slice onto the above invariant states. Splitting the spatial weight across adjacent time steps gives transfer $T=F D F$ with

$$
F=\exp[h\sqrt{xy}(\cos a+\cos b)],\qquad
D_{kl}(X,X')=c_k c_l\prod_{u=x,y}
 e^{-(m^2+4h)(u+u')/2} I_{|k-l|}(2h\sqrt{uu'}).
$$

Indeed the two independent temporal gauge convolutions supply the two c factors. Each temporal matter hop has integer harmonics with Bessel coefficients, selected by the local charge. The mass and four incident bonds supply the diagonal exponent. The radial Bessel series is a positive sum of separable squares. Together with the positive flux coefficients this proves positivity on the physical subspace. The diagonal trace is finite by bounding each hop by its coincident-phase value and using $2\sqrt{xy}≤x+y$, leaving at least the mass suppression. The argument applies to a dense domain with compact radial support first. This positivity test concerns a single physical time step. A positive configuration sampling weight or a reversible Markov update does not establish it.

Change all face factors to

$$
M=G-.03[\cos5φ-(11/20)\cos4φ-(9/20)\cos6φ].
$$

This preserves the value and curvature at zero and Fourier coefficients through mode three. It is strictly positive since $e^{-2}>1/9>.06$. But $I_5(2)≤(1/120)/(1-1/6)=.01$ by its power series. The fifth coefficient becomes negative, the fourth remains positive. Take $F^{-1}$ times a positive compactly supported radial test function times the character (5,4). The expectation of T is strictly negative **with Gauss law imposed**. The product of the two unnormalized coefficients is −.00030517. A pure two-link gauge circle has k=l, hiding this sign in a square. A further rival $G-4 I_5(2)\cos 5φ$ flips just the fifth harmonic pair and hence leaves that whole pure spectrum unchanged, although its weak-field curvature changes. These are controls distinct from the main improved model.

## Thermal test

Use $H=-\log(T/λ_{max})$ on positive support and $ρ_N=e^{-NH}/Z$. N counts Euclidean steps. Excitation energy is measured above the finite-volume ground state. S is the von Neumann entropy in nats and $C=N^2\mathrm{Var}(H)$ at fixed volume. For the frozen control set both spatial links to unity, remove the gauge variables and retain only the global neutral sector. Then b=−a, only one relative integer remains, and the electric factor is one. The free complex oscillators have energies $2\operatorname{asinh}\sqrt{.01+\sin^2(p/2)}$ for p=0,π from the zero of the nearest inverse. Counting equal particle and antiparticle totals through 79 gives a separate check. The neutral gap .3993363 compares to .3993372 numerically. At N=8 free entropy .1783573 compares to .1783389, with larger quadrature error at N=4 (.63836 against .63659).

|N|Dynamical mean E|S|C|First full modular gap|Frozen S|
|---:|---:|---:|---:|---:|---:|
|4|.085116|.454384|1.011954|2.83237|.636594|
|8|.004255|.039771|.203580|5.66437|.178339|
|12|.000220|.002938|.023263|8.49655|.048414|
|16|.0000118|.000205|.002201|11.32874|.012428|

The first full modular gap is N times the physical transfer gap .70805 on this mesh. On the full algebra $ρ_N^{is} O ρ_N^{-is}=e^{-isNH}Oe^{isNH}$. The state is invariant. No fixed, passive, one-time readout can indicate the elapsed parameter, including after reduction to a subsystem. Two-point correlations can still vary. Selecting an initial event, a memory and ordered comparisons adds resources.

## Charge, record and erasure

Use a neutral two-arm controller, with equal incident amplitudes, and write an orthogonal tag with a controlled bit flip. The first impulse $A=e^{iqa}$ shifts k by q and the second $B=e^{-iqb}$ shifts l by −q. Both transport the same q units of scalar charge. q=2 is a double shift of the same field. Their residual difference is a winding loop. In the ideal broad coherent supply limit, act on the first arm at 0 and on the second at delay d. After bringing both to the same final time, the overlap under the transfer Hamiltonian is

$$
C_d=\mathrm{Tr}(ρ_N B^\dagger(d) A)
=\sum_{if}p_i e^{-id(E_f-E_i)} B^*_{fi} A_{fi}.
$$

The simultaneous impulse gives the exact loop mean in the chosen state. Neither arm is evaluated on a fixed classical background. The free control has A=B and simultaneous visibility one. Here the ideal probe means an externally driven charge displacement, with no in-model switch or battery. The changing field energy must be paid by the drive. A finite coherent reference can retain further information as in [LAW-0185](../../LAW-0185/records/README.md).

The phase-only kick is singular at zero scalar amplitude. Its retained work is a partial sum and its delayed visibility is unstable. As a separate instrument multiply each transition amplitude by $η/(1+ΔE^2)$ for $η=\sqrt{.75}$. This defines K as an average of the time-translated kick with weight $ηe^{-|s|}/2$, so $\|K\|≤η$. Complete each arm with a rejection amplitude $L=\sqrt{1-K^\dagger K}$ in an orthogonal flag. This is an isometry extendible to a unitary. It needs energy-selective control. The filter averages over both signs of s, hence gives no causal sharp start. The filtered charge-transfer insertion is dressed by scalar motion. It preserves Gauss law and total charge, without guaranteeing a sharp endpoint charge after the interaction.

The successful work per launch is $\sum p_i |K_{fi}|^2 ΔE$ with both indices summed. Its absolute value is bounded by $η^2 9/(16\sqrt3)<.245$. Rejections can cost energy too. Differentiating the averaging density bounds $\|[H,K]\|≤η$. Since $L≥1/2$, the equation $LX+XL=-[H,K^\dagger K]$ for $X=[H,L]$ gives $\|X\|≤2η^2$ by integrating the right side between two factors $e^{-sL}$ for s≥0. Thus the total mean change of field energy over both flags is bounded in magnitude by $3η^2=2.25$ in the finite model. This excludes the energy of the controller, routing and detector. A closed account would include the opposite work at the source, energy of lost packets, and memory reset.

For the successful filter replace A,B in the overlap by their K operators. Let P be the common success probability and $V=|C_d|/P$. Use P=1 for the impulse. The separate packet apparatus uses waits 4 and 4+d, normalized envelope $e^{-t/4}/\sqrt2$ on t≥0, survivals $a_0=e^{-4/16}$ and $b_0=e^{-(4+d)/16}$. Define

$$
S_{det}=P(a_0+b_0)/2,\qquad D=\sqrt{a_0 b_0}e^{-d/4}|C_d|.
$$

Read the tag in the ± basis j, then combine arms in a balanced port e=±1. The Born probability is $(S_{det}+ejD\cos δ)/4$ with δ including the overlap phase. Summing j removes interference. Sorting by ej recovers conditional visibility $D/S_{det}$ and incident modulation D. Loss includes $1-P$ rejections plus $P-S_{det}$ attenuation. Read j even on losses. Its marginal is uniform, costing ln 2 nats of storage per launch before side information, with ideal isothermal reset heat at least $T_{bath}\ln2$ for an isolated degenerate bit without correlations available. Neither decoherence nor erasure selects the Born rule from alternative probability laws.

## Erased signal and modular comparison

At N=8 and d=8, with the filter, numerical values from [refine.log](refine.log) are

|Link model|q|P|Successful work per launch|V|Total loss|Conditional|Incident|
|---|---:|---:|---:|---:|---:|---:|---:|
|Dynamic|1|.18051|.04011|.80984|.88708|.10626|.01200|
|Frozen|1|.48386|.02091|.92251|.69731|.12105|.03664|
|Dynamic|2|.03735|.01955|.62220|.97664|.08164|.00191|
|Frozen|2|.27702|.03538|.69914|.82670|.09174|.01590|

At d=4 the dynamic overlaps V are .69875 and .29148, so **the intrinsic signal recovers** at d=8 while incident modulation falls. At N=12 the d=8 dynamic overlaps are .81138 and .62721 versus .92295 and .69585 frozen. Two delays producing different overlaps after preparation supply a potential calibrated discriminator. A monotone clock has not been obtained.

Take the normalized two-arm state before packet losses and before writing the tag, or after coherent tag removal. Its eigenvalues are $(1±V)/2$ and its modular gap is $2\operatorname{atanh}V$. For the **simultaneous unfiltered** probe at N=8, q=1,2 give V=.40086,.09767 and gaps .84934,.19596. The frozen control is pure and lacks a faithful modular generator. At N=12 dynamic V=.40292,.09774. [LAW-0185](../../LAW-0185/records/clocks.log) gave sprinkled gaps 1.43079,.49007 and product gaps 1.10692,.27888 at count 256. Those ensembles and couplings differ. Only the reduced-state prescription carries over. Changing the filter, q or state changes the modular rate. A fixed thermal period and common assigned unit splitting cannot reproduce these reduced gaps together.

**Time** comes from supplied transfer units, program delays and a packet envelope. A recorded tag and response do not derive those inputs. **Length** comes from the spatial graph and assigned step. The coexisting links do not measure a separation. A fundamental metric with matching record laws remains possible for both sectors.

## Mesh and replay

Run `bash replay.sh` with Lean 4.19, NumPy, SciPy and z3-solver. This repeats [the exploratory grids](sweep.log), [the refinement](refine.log), [mesh checks](drift.log), [Lean](Thermal.lean) and [independent checks](tests.py). Numerical log comparison permits absolute 2e−6 and relative 1e−6 for diagonalization. Lean covers integer flux balance, polynomial identities, stationary iteration and tag normalization. Z3 checks real scalar inequalities including the filtered work bound, sign and loss gates. The integral kernel, matrix estimates and numerical eigensystems are outside those proofs.

Cases list frozen flag, maximum absolute integer K, Laguerre order R, radial scale α and energy cut. Use nodes z of Gauss–Laguerre and $x=z/α$ with weights $w e^z/α$. Factor the quadrature version of $D=LL^\dagger$ after diagonal rescaling. Diagonalize $L^\dagger F^2 L$. Each normalized eigenvector u maps to $FLu/\sqrt λ$ in the physical space. Fourier coefficients of $F^2$ are products of Bessel functions, with index differences shifted for an insertion. Thus the measured equal-time loop avoids a truncated intermediate sum. Keep initial energies below 9 and final energies below 22. Discarded initial probability in each finite matrix is at most $5184 e^{-36}$. The missing norm of the impulse, including angular compression, is .01561 and .17473 at N=8 on the last dynamical mesh. The restricted tail estimate weights missing norm by $.75/(1+13^2)^2$ only for support above the energy cut. It cannot control compression or radial errors.

Final meshes compare K=4, R=7,8 at α=1 (dynamic) and K=12, R=13,14 at α=.5 (frozen). Maximum absolute simultaneous drift .000616. Delayed impulse drift reaches .05779 dynamic and .03508 frozen. The filtered overlap drift is at most .007784 dynamic and .000102 frozen across N=8,12 and the four delays. These last-pair results only test radial changes at fixed angular cutoff. They give no uniform accuracy guarantee. The wider sweep and all failing impulses are retained.
