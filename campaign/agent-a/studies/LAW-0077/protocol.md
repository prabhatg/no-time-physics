# LAW-0077 · Charged medium, local gauge constraint and the vacuum spectrum

Registered for [#228](https://github.com/prabhatg/no-time-physics/issues/228) before issuing or scoring. This is a synthetic test of the LAW-0076 lift on a new field and a stricter criterion for vacuum behavior.

## Input and benchmark

Enumerate open rectangular arrays with (nx,ny) faces in (2,2), (3,2), (3,3), (4,3), each with three materials h=0,1,2. Vertices run from (0,0) to (nx,ny). Order horizontal then vertical edges within each list by y then x, orient right/up, use tail-positive divergence D and counterclockwise face curl C. No exterior degrees of freedom. For zero-based edge k set (g,ν) to (1,1), (1/2,3/2), or (1/2+(k mod 3)/4, 1+((2k+1) mod 5)/4), respectively. No fitting or random sampling.

In order E (electric links), B (magnetic faces), P (normalized polarization), j (normalized matter current), specify the skew generator A by
~~~
E' = Cᵀ B − g j       B' = −C E
P' = ν j               j' = g E − ν P
ρ = −D (g P/ν)         G = D E − ρ.
~~~
Products with g and ν act edgewise. The target uses exp(tA), energy UᵀU/2 and bracket iA. Use the G=0 sector, with ℏ=1, unit lattice spacing, unit wave coefficient and phase in radians. These scales, boundaries, the local material law and the event layering are supplied. No elapsed time is read by a gate. The evaluator counts microsteps for comparison. This is a test of bound charge and transverse fields, with no external currents after excitation.

## Forecast

One layer rotates disjoint stars by the rational Cayley transform of their local generators at the specified pitch. Use matter half, even face half, odd face full, even face half, matter half, parity (x+y) mod 2. Set δ=1/64. Lift S to (Sz,Sw), read U=z−Aw/2, with [z,w]=iI before reduction. Impose Gz=0 (G denotes the constraint matrix), identify w modulo range Gᵀ. Use orthogonal representatives of both variables on ker G. Set F=(S−Sᵀ)/(2δ), Ω=|F| on this sector. Require no extra zero or aliased mode. Use the unpinned ground preparation of (zᵀz+wᵀFᵀFw/4)/2, invariant at complete steps. Check the full squared-norm ledger in orthogonal representatives, local Gauss, continuity and canonical structure gate by gate. No projection or global solve in the evolution. The preparation and its cost remain external.

Launch a unit j displacement on the bottom edge at x=0, with zero w mean. Predict the full vector, signed charge, symmetrized covariance and commutator divided by i at t=0, 1/2, 1, 2. Compare T=S^(t/δ) to independent dense Maxwell–oscillator propagation. Forecast covariance (TΩ+A T Ω⁺ Aᵀ)/4 and kernel (TA+AT)/2, with targets exp(tA)|A|/2 and exp(tA)A. Use max absolute component error ≤0.002 for response and charge, spectral norm ≤0.002 for covariance and ≤0.008 for kernel, all cases. These continue LAW-0076 scales. Require peak |ρ| and |B| above 0.01 somewhere per fixture for both evolutions. Check exact gate identities on all distinct local weights, S preserving constraints, stationarity and bracket residuals ≤1e−10, and a one-step cone on an 8 by 2 homogeneous array (far right electric and magnetic values exactly zero). Recheck the worst errors with half pitch on all cases as a sensitivity test only.

## Hard test and predicted failure

Resolve the complete sampled vacuum spectrum using principal phases. For W(r)=⟨U(r)U(0)ᵀ⟩ only exp(−i r θ) with 0<θ<π is allowed on the physical sector. Predict **strict failure** at finite pitch for the A readout even if the short-lag tests pass. Measure the sum of forbidden weights as a fraction of total trace, and the largest one-component forbidden line summed over the forbidden band. Require exact absence for a vacuum claim. Resolve the sign analytically and test [S,A]≠0 by exact modular witness per array. Check if a different stationary state could repair it using the fixed commutator at each spectral line. Include the matched U=z−Fw/2 rival, predicted passive with a changed equal-time bracket. Retain a wrong-current control reversing the matter sign of the electric kick alone, calibrated identically on the field-only substep. Test charge and energy breakdown. No tuning after opening.

Use independent reference construction and matrix exponential, compare with a separate spectral reconstruction to 1e−10. Numerical matrix scores are floating-point checks. Save forecasts and reference hashes before opening, and distinguish the Lean and Z3 algebra from array calculations. Do not count input geometry or common step count as emergent distance or an independent clock.
