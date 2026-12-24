# Which response does causality constrain?

**The proposed pointwise minimum fails.** This theory check is independent of the failed water qualification. There is no new experimental claim. The mathematical counterexample uses one spin-coupled phase and internal elasticity. The proposed repair below uses the full frequency dependence of a pair of conjugate responses.

## 1. Observable versus separated term

In [0476](../LAW-0476/physics.md) the kinetic energy contains $I(\dot\theta+\beta\,\nabla\cdot\dot u)^2/2$, $\beta=v^2/c^2$. The spin coupling energy density is $-h\,S\cdot\nabla\theta$, with $h=\hbar c k_p$ and S a Pauli polarization per volume. For nonzero spatial Fourier components the static spin coefficient is $G=h^2/(Iv^2)$. On the slow branch $Y=\omega^2/(sq)^2$, $V=v^2/s^2$, and

$$
 \delta_{\rm obs}=(1-Y)(1-Y/V)/Y,\qquad
 \delta_{\rm minimal}=\varepsilon\beta^2,\qquad \varepsilon=Iq^2/\rho .
$$

The earlier product follows by equating these two residuals. A fixed static spin contact affects the observed spin response. Keep it identical in both competing media and distinguish it from the nonlocal longitudinal projector. Even granting perfect isolation of G, ordinary internal strains move the sound pole. The positivity of the added kinetic energy does not prescribe the difference between the measured sound speed at two wavelengths.

For the minimal truncation the floor on the larger dimensionless response is
$|q|(v/c)\hbar |k_p|/\sqrt{\rho\mu_0\mu_p^2}$. With the [old scales](forecast.log), the values at 1, 10 and 1000 kHz are 0.211, 2.113 and 211.25 ppm at v/c=1/2, with all three divided by five at v/c=0.1. These are design choices. Raising q cannot optimize a minimum that has disappeared. No water wavelength is selected for a discovery run.

## 2. Local counterexample with finite boundaries

Use the [energy and equations](auxiliary.md) and [stronger matched pair](crossed.md). The independent b field tracks compression. It replaces the high-spatial-derivative kinetic term of 0476 with first derivatives in a larger local theory. One or two d fields encode ordinary elastic relaxation and have no coupling to the spin phase at fixed imposed strain. Eliminating a static d field produces a strain-gradient correction with a finite high-q response. The microscopic Hamiltonian retains those fields.

* The kinetic metric is positive by completing squares. The potential is a sum of squares. Include a local spin cost $C_s |S|^2/2$ with $C_s>G$ for an unconstrained static spin variable. This stabilizes the phase-gradient square. For spectroscopy S is a source and the fluctuation variable read out is its conjugate field. No relaxation law for actual nuclear spins is implied.
* The principal spatial speeds in the matched pair are below c. A positive local kinetic metric and symmetric spatial principal form give the finite propagation cone by energy flux through its boundary. First-order strain-lock terms are lower derivative. The longitudinal sector suffices to defeat a universal claim. A 3D medium can add positive transverse shear with an adjusted bare bulk modulus at fixed longitudinal speed. A positive transverse stiffness alone does not produce a tensor graviton.
* The simplest choice Z=1 gives **zero** measured dispersion residual for all q and a finite driven phase. With just b, omitting d entirely also gives zero. This is an equality at a tuned W. The positive residual witness at Z=31/32 avoids relying on exact cancellation.
* In the stronger construction, t and r are re-paired between two neutral strains. Both media have the same long-wave sound speed, density, phase speed, coupling, static spin coefficient, entire imposed-strain-to-spin response, static elastic load versus q and driver load at Y=1 wherever finite. At ε=.001 the products straddle the conjectured floor. At the same measured mode the intermediate load at $Y=1/2$ discriminates them. One extra measurement costs one more drive setting with calibrated force and displacement. These particular rivals make different free-pulse predictions. The complete force spectra were never held fixed.

The [matrix evaluation](response.py) is independent of rational elimination. Take $0<x<L$, u zero at each end, internal fields with zero normal derivative. Expand u in normalized sines and internal fields in cosines. For each $q=n\pi/L>0$ use amplitudes $(e,b,\theta,d_1,d_2)$ with $e=q u_n$. Divide energy by $\rho s^2$ and use time in units $1/(sq)$. The dimensionless kinetic and stiffness matrices H and K are those in the code. Choose $L=0.10$ m for $s=2000$ m/s, so n=1 is the old 10 kHz reference. This is a mathematical slab, not a measured water cell. The uniform phase mode is fixed separately by the shift symmetry. It is invisible to the gradient probe. Project distributed sources onto these same profiles. At a different boundary, surface traction, phase flux and surface modes must be measured again.

At n=2 the r=250 spectator has $1-4(.001)250=0$ at Y=1. An initial direct solution was singular. This is a genuine clamped internal resonance. It would require unbounded lossless actuator force, even though the formal phase transfer is regular. [Replay](response.log) identifies it explicitly. The counterexample at n=1 is regular. The rising-wave experiment uses negative Y and avoids this pole.

## 3. Quantization, recoil and noise

At fixed q define the two real readouts z as displacement strain and the phase gradient in the corresponding sine projection. Couple calibrated external forces by $-J^Tz$ and write $z=P^T X$ for the normal coordinate vector X before diagonalization. Keep q, signs, specimen normalization and h in P when converting to physical spin units. The matrix code scales out these factors for positivity tests. In physical units the Hamiltonian is

$$
 {\cal H}=\tfrac12\Pi^T H^{-1}\Pi+\tfrac12 X^TKX-J^TP^TX,
 \qquad [X_i,\Pi_j]=i\hbar\delta_{ij}.
$$

If $K a_j=\omega_j^2 H a_j$ with $a_i^THa_j=\delta_{ij}$, the free retarded two-channel susceptibility and its thermal noise are

$$
 \chi^R(\omega)=P^T[K-(\omega+i0)^2 H]^{-1}P
 =\sum_j {p_jp_j^T\over\omega_j^2-(\omega+i0)^2},\quad p_j=P^Ta_j ,
$$

$$
 S^{\rm sym}_{zz}(\omega)=
 \hbar\coth\!\left({\hbar\omega\over2k_BT}\right)
 {\,\chi^R-(\chi^R)^\dagger\over 2i}.
$$

Use the two-sided Fourier transform with angular frequency, half anticommutator and time dependence $e^{-i\omega t}$. Positive-frequency weights are positive **matrices**. Their off-diagonal entries can have either sign. At 298.15 K near 10 kHz the symmetrized noise is about $1.24\times10^9$ times its zero-temperature oscillator value. This is not an NMR signal-to-noise prediction. The commutator fixes the retarded mean exactly for this quadratic Hamiltonian. Zero-point fluctuations do not restore the product.

For local friction replace the kernel by $K-\omega^2H-i\omega\Gamma$, with $\Gamma$ positive semidefinite. With inverse D, the loss matrix is $\omega P^TD^\dagger\Gamma DP$. Its positivity is checked numerically. A local Hamiltonian dilation can use a bath at each point with positive terms $[p_\nu^2+\nu^2(x_\nu-c_\nu X/\nu^2)^2]/2$ per damped coordinate. The square includes the static counterterm. A finite spectral cutoff produces a memory kernel. Constant friction is its band approximation and requires corresponding bath noise in a quantum calculation. Take common weak damping toward zero for the frozen lossless pole comparison. Damping on independent d channels does not change the clamped spin transfer. Momentum flows through stress and supports, lost energy goes into the bath, and the drive supplies the measured load. This proves neither a fundamental Lorentz-invariant vacuum theory nor a microscopic realization of the couplings.

There is a useful sign test. For this **free** response the mixed residues $c_j=p_{1j}p_{2j}$ obey $\sum c_j=0$ and $\sum c_j/\omega_j^2=0$ because both $P^TH^{-1}P$ and $P^TK^{-1}P$ have zero cross entry. Aggregate degeneracies first. A nonzero sequence needs at least two sign changes in increasing frequency. With only one, subtract a constant from $1/\omega_j^2$ at that crossing. Every nonzero weighted term then has the same sign, contradicting both sums. The five modes give +,+,+,−,+ for the chosen port orientation. Integrated spectral weights, calibrated tails and contact terms matter. An unobserved high-frequency peak prevents a finite-band exclusion.

## 4. A bound that uses the right measurements

Here is a constructive substitute. Use the **clamped** experiment at fixed q. Control the strain e and spin source j. Measure the mechanical dynamic stiffness A at j=0, the conjugate spin response C at fixed e and the mixed transfer R from e to the spin readout. Use the retarded transform evaluated at $\omega=i\xi$ with $\xi>0$, and $t=\xi^2$. This is a Laplace response to an exponentially growing input ending at the readout. It is not the response to a sinusoid at frequency ξ.

For a reciprocal even-frequency oscillator realization, mass-normalize the internal coordinates and complete the kinetic square against e. With positive squared frequencies $\lambda_i$ the allowed constant contacts and the high-frequency inertia give

$$
 A=a+m_\infty t-\sum_i{g_i^2\over\lambda_i+t},\quad
 C=c_0+\sum_i{h_i^2\over\lambda_i+t},\quad
 R=r-\sum_i{g_i h_i\over\lambda_i+t}.
$$

For example an internal coupling $g_{0i}+t g_{1i}$ becomes $g_i=g_{0i}-\lambda_i g_{1i}$ by division. The inertial subtraction is the Schur complement $m_\infty=m_{\rm bare}-\sum g_{1i}^2$. A contact can be induced even with zero bare contact. Use the actual measured inertia or a justified bound. Let [F] denote $(F(t_2)-F(t_1))/(t_2-t_1)$ with $0\le t_1<t_2$. Then

$$
 \boxed{([A]-m_\infty)(-[C])\ge [R]^2}.
$$

The left factors and the mixed slope form a Gram matrix of g and h with weights $w_i=1/[(\lambda_i+t_1)(\lambda_i+t_2)]$. The determinant is $\sum_{i<j} w_i w_j(g_i h_j-g_j h_i)^2$. Equality requires proportional couplings on active support, which allows many modes. These are Cauchy–Schwarz and spectral representations applied to the chosen ports. They provide a different measurable constraint. No new general mathematical theorem is claimed. The estimate uses a change in spin susceptibility and excess dynamic inertia, neither of which is the observed sound-pole displacement.

[Lean](Work.lean) verifies the finite real inequality and related algebra. Integrable positive spectral mixtures follow by limits under the stated contact and convergence assumptions. [Matrix checks](response.log) give mixed fractions below .003 for the selected secants. Direct subtraction against a dimensionless .07 contact loses over 10% of the tiny C slope on the first two example intervals in binary64. Modal evaluation avoids that numerical cancellation. In a laboratory the corresponding danger is uncontrolled calibration drift.

## 5. The magnetic-field objection and the repaired inequality

A gyroscopic coupling $g x\dot e$ is passive. For a unit internal oscillator with potential $x^2/2$, unit g and unit readout x, $A=k+mt+t/(1+t)$, $C=1/(1+t)$ and $R=\xi/(1+t)$. The velocity-linear term cancels in the energy. At t=0 and 1/4 the preceding inequality would read $0.64\ge2.56$. It fails. Operating in a magnetic field gives no automatic even-frequency guarantee.

For an explicit extension, allow independent internal modes with both elastic $-g_i x_i e$ and gyroscopic $b_i x_i\dot e$ terms in the Lagrangian, with source $h_i j x_i$. Separate the mixed response into $E(t)+\xi O(t)$ by measuring both conjugate directions with consistent force signs. E has the even expansion above and $O=o+\sum b_i h_i/(\lambda_i+t)$. The odd term reverses under port exchange after accounting for the mechanical reaction sign. The mechanical weight is now $g_i^2+\lambda_i b_i^2$. Put $U=[A]-m_\infty$, $D=-[C]$ and $T=C[0,t_1,t_2]=\sum h_i^2 w_i/\lambda_i$, the second divided difference, using a derivative for a repeated node. With positive D,T,

$$
 \boxed{ U\ \ge\ {[E]^2\over D}+{[O]^2\over T}. }
$$

Apply the Gram bound separately to $(g,h)$ and $(\sqrt\lambda b,h/\sqrt\lambda)$ and add. This survives the single gyroscopic example with equality. The two slopes must be resolved separately. An uncalibrated derivative contact, nonequilibrium feedback, hidden source dynamics or unknown bath tails require a new argument. The result is scoped to this spectral realization. It gives a test of passive transfer, not an identification of an exotic field.
