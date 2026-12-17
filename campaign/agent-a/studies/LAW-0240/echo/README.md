# An autonomous contact can evade a strictly local energy bound

[Design](design.md) · [Calculation](echo.py) · [Results](echo.log) · [Replay](replay.sh)

**An external observer can learn about a local rotation at zero mean excess energy of the measured pair at the baseline.** A detector touches only A, but the pair AB evolves while coupled. The effective readout can access their correlations. This defeats extending the local-channel theorem to a finite-duration contact. The instrument has an energetic preparation and a costly final readout.

I was supplied the local Fisher bound and the question about autonomous exchange. I constructed a separate three-qubit model after the local analysis. All quantities below are dimensionless in units set by the exchange amplitude and ℏ=1. The time T and phase axis are supplied from outside. No spatial interval follows from the contact graph. A metric realization with identical records remains possible.

## Construction and exact echo

Let A,B,D denote lowering operators of three two-level systems, n their respective occupations, and D the detector. Take

    H_AB = n_A + (5/2)n_A n_B − A†B − B†A + (n_A+n_B)/2
    H_D  = n_D/2
    V    = A†D + D†A,       M = H_AB + H_D + V.

The pair has the unique ground state g=α|10⟩+β|01⟩ with α,β>0, β²−α²=αβ=1/√5, α²+β²=1 and E_g=1−√5/2. The gap is −E_g. Prepare exp(−iθY_A/2)g with D in |0⟩. At θ=0 the local state of A is diag(β²,α²), of full rank, and its derivative is X/(2√5). The normalized derivative squared operator norm is D_F=1/4. The strict local-channel floor would thus be (−E_g) I for Fisher information I.

The time-independent M commutes with total occupation. At T=2π the one-excitation sector with eigenvalues −1/2, 1/2, 5/2 acquires the common sign −1. Thus at θ=0 the separate energy changes of pair, detector and interaction all vanish. The derivative of the prepared ket, (β|110⟩−α|000⟩)/2, samples two other sectors. In basis |110⟩, |011⟩, |101⟩ the two-excitation block is 5I/2+L with

    L = [[2,1,0],[1,−3/2,−1],[0,−1,−1/2]],    L³=λ²L,    λ=√21/2.

The exponential at T equals −[I−i sin(λT)L/λ+(cos(λT)−1)L²/λ²]. The earlier coefficient 1 instead of 5/2 gave a centered determinant −1 and failed the cubic used for this calculation. In the corrected model the pointer Y measurement has expectation zero at baseline, with derivative

    b = −β² sin(π√21)/λ = −.3052406900…

from the |011⟩ component. Both outcome probabilities are 1/2. Thus the conditional Fisher information per prepared and read probe is b²≈.0931718788. The derivative of the pointer mean probes correlations unavailable to an instantaneous A-only operation. No superluminal access or free measurement is implied. The zero is the pair's energy increment at θ=0 only.

## Timing uncertainty

For |δ|≤.01 the baseline state at T+δ differs, up to a global phase, from the returned state by at most α|δ| in norm. This follows from |exp(−iu)−1|≤|u| and ‖(M−E_g)|g,0⟩‖=α. Since the positive excess operator annihilates the baseline and its norm is 9/2−E_g, AB excess is at most (9/2−E_g)α²δ². The derivative of the signal slope with respect to time has magnitude at most ‖[M,Y_D]‖ since the input ket derivative has norm 1/2. Subtracting the spectral midpoint from M bounds this commutator by the spectral width 11/2. At baseline fixed total occupation keeps the pointer mean zero at each time. Arb checks that the resulting information exceeds .0626 and AB excess is below .000128 throughout. The strict local floor exceeds .00738. The same bounds apply to unresolved, θ-independent jitter supported in that interval, since all slopes retain their sign. SymPy verifies the finite matrices and SciPy independently exponentiates them at five times.

## Accounting for the detector

At θ=0 the product preparation lies E_g+1/2≈.381966 above the coupled ground. Initially the interaction expectation vanishes but the state has nonzero energy variance. Relative to this preparation the encoding changes total mean energy by [(9/2)β²−E_g] sin²(θ/2), with the detector still empty. The autonomous part exactly conserves M. At the echo the nonselective projection in the Y_D basis sends the baseline detector to the maximally mixed state. This **adds 1/4** to the total mean energy. AB is unaffected on average. A phase reference, timing control, repeated preparation, noise, memory and reset are external. A closed apparatus would have to account for these resources. The model assumes all trials are delivered and recorded once, with no loss or revocation. The log compares the numerical rows with relative tolerance 10⁻⁶ and absolute tolerance 10⁻¹², preserving exact text for the analytic checks.
