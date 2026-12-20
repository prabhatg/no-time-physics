# A spectral measurement of how the source moves

[Hamiltonian](source.md) · [Angular evaluator](angular.py) · [Spectral data](lines.csv) · [Convergence](angular.log) · [Exploratory test](transfer.py)

**Question.** Can an experiment distinguish two positive kinetic energies that agree for every fixed setting of the reference? The [independent rival](rival.md) gives them identical clamped physics, including spectra. Relative motion changes the answer. This section uses a force and a phase-sensitive observable on the same quantum system. It is independent of any assignment of a vacuum energy to the spectrum.

## An interacting sum with a sign

Hold x at zero and quantize a and b on a 2π torus with periodic boundary conditions and dimensionless ℏ=.35. Use the [main protocol](protocol.md) without the optional self plaquette. The clamped shape force operator, current and reference observable are
$$
 F=q p'_0\Gamma(a),\quad J=q p_0\Gamma'(a),\quad Y=\cos b,\quad F'=\eta J.
$$
In a real ground state define the signed spectral moment
$$
 M_j(F,Y)=\sum_{n>0}(E_n-E_0)^j\,\mathrm{Re}(F_{0n}Y_{n0}).
$$
The cross weights can be measured by subtracting the autospectra of calibrated F+Y and F−Y drives and dividing by four. This requires known relative strength and phase, a weak probe, resolved excitation energies, a prepared ground state and coverage of the tail. The sign matters. Summing magnitudes gives another quantity.

For diagonal inertia, $M_1=0$ and
$$
\boxed{M_3(F,Y)=\frac{\hbar^4 B\eta}{2ID}
\left\langle J\sin b\,\cos(a-b)\right\rangle .}
$$
This follows by the usual energy-weighted commutator method. Set $A=[H,F]=-(\hbar^2/I)(F'\partial_a+F''/2)$ and $Z=[H,Y]$ with b in place of a. The first moment is half $\langle[F,Z]\rangle$, zero by separation. Spectral expansion gives $-2M_3=\langle[A,[H,Z]]\rangle$. The free part drops out by separation once more. For multiplication by V, $[V,Z]=\hbar^2Y' V_b/D$. Only the cross derivative $V_{ab}=-B\cos(a-b)$ survives inside the remaining commutator. The pin and every additive single-angle potential disappear from this explicit derivative but still affect the state. Smooth periodic potentials and the compact torus justify these manipulations on the ground state. [Lean](Support.lean) checks the abstract commutator reduction, finite spectral algebra, first and third moment implications and single-line exclusion. The differential representation and its infinite spectral limit are analytical.

The [grid calculation](angular.log) diagonalizes the Fourier kinetic term and pointwise potential on 17², 25² and 33² grids. At the finest grid $M_3=-5.821030055\times10^{-5}$ and $|M_1|<10^{-13}$. The independent ground expectation gives the same displayed cubic moment. The coarsest relative error is about $9.7\times10^{-7}$, just within the threshold. B=0 gives zero. The response survives with C=0 even though the classical unloaded minimum carries no current. In a parity-symmetric ground state $\langle J\rangle=0$ but $\langle J\sin b\rangle=.00515609$ at the main settings.

A single nonzero transition energy cannot give both moments. With an energy cutoff .3 the partial cubic moment has the **opposite sign**, +.000007214. It becomes −.000053679 by .6 and −.0000582101 by 3. Refinement is numerical evidence, without a rigorous experimental tail bound. In particular, extracting only the lowest doublet would miss this signal. The [line table](lines.csv) omits lines with both absolute cross weights below $10^{-11}$. All states enter the computations. A negative imposed phase curvature −.06463 in the ground energy is a warning about making that additional phase free. It is not a negative oscillator frequency in the fixed Hamiltonian.

## A calibration using the order counts

An independent critic proposed a stable alternative with angular kinetic energy
$$
T_\kappa=\tfrac I2(\dot a-\kappa\dot b)^2+\tfrac D2\dot b^2 .
$$
It has determinant ID in velocity space, and cross inverse inertia $\kappa/D$. At fixed b the alternatives coincide. If b is prescribed as a weak drive of frequency .75, the κ=1 shape transfer is .437488 times the κ=0 answer. Under a specific smooth pulse its low-mode work ratio is only $7.46\times10^{-8}$. These ratios concern the driven classical experiment. The following **exploratory** discrimination uses a released quantum reference.

For any smooth potential and constant inverse inertia A the first moment of multiplication operators is $\hbar^2\langle\nabla F\cdot A\nabla Y\rangle/2$. Hence
$$
 M_1(F,Y)=-\frac{\hbar^2\kappa\eta}{2D}\langle J\sin b\rangle,
 \qquad
 M_1(Y,Y)=\frac{\hbar^2}{2D}\langle\sin^2 b\rangle .
$$
With nonzero denominators this gives
$$
\boxed{\displaystyle \kappa=
-\frac{M_1(F,Y)}{M_1(Y,Y)}
\frac{\langle\sin^2 b\rangle}{\eta\langle J\sin b\rangle}.}
$$
The common energy-frequency conversion and D cancel. This does not derive ℏ. The angular variables are radians. Relative calibration of force and current remains essential. A term depending on both x and b in the measured force, a coordinate-dependent inertia, frequency-dependent gains, or an inaccessible sector can invalidate the inference.

|Input κ|First cross moment|Inferred κ at 33²|Gap|
|---:|---:|---:|---:|
|−.5|−.000268883|−.5|.000134343|
|0|0|0|.000991265|
|.25|+.000129966|.25|.00225434|
|1|+.000488716|1|.00726757|

[Transfer log](transfer.log). Errors are below $10^{-7}$ at 33². Substituting the [order-only aspect measurement](records.md) for $\eta/3$ instead of its analytic value, κ=1 gives **1.0096 [0.9797,1.0414]** propagating only the count uncertainty. This uses a shared activation factor on separately simulated records and a noise-free spectral evaluation. There was no laboratory measurement of the current or spectrum. The aspect result alone measures neither κ nor the dynamics of the source.

A two-sided 5% Gaussian test against zero needs total first-moment error no larger than about .00017444 for 80% power at the κ=1 signal with other inputs known. Against a zero cubic moment the diagonal model needs .00002078. A finite bandwidth alone does not meet these specifications. Calibrate normalized lines, the relative sign and the high-energy remainder before any claim of exclusion. Repeating with different stiffnesses or charges tests the proposed transfer without changing κ.

## Status of the old ring

In [0355](../LAW-0355/interaction.md) the shear/current correction is degenerate with a pole refit at first order in that particular quartic. Retire it as an extra test at that order. Retain the trace term with its composite-operator convention. At λ=.1 and S=128 the old twisted trace correction beyond pole shifts is −.0000362667 and the periodic one −.0000170887. With known masses and total normal error .00001 the twisted residual gives 95.22% power but the relative residual −.000019178 gives only 48.32%. The latter needs error no larger than .0000068454 for 80%. These are designs based on already seen coefficients. Higher orders, calibration and the trace contact remain open. The new low-dimensional moment identities carry no inference about an absolute cosmological constant or an interacting continuum QFT.
