# Can thermal anchors exclude a later coherent source?

[Design](plan.md) · [States](entry.csv) · [Thermal coefficients](inputs.csv) · [Drive](ripple.py) · [Results](ripple.log) · [Continuation design](tail.md) · [Revision](adjust.md) · [Tail](tail.py) · [Log](tail.log) · [Lean](Ripple.lean) · [Z3](checks.py)

**No, if the allowed equations of state have unmeasured structure on the oscillation scale.** Starting from the same unseeded 20 meV trajectory at 140 GeV, an adversarial thermal ripple can change the projected late amplitude from about .02 to about 1. This tests identifiability under incomplete calibration. The ripple is deliberately tuned to the scalar. No calculation of the Standard Model predicts it here.

I received the [parent continuation](../../LAW-0244/continuation.md) and the prior scores. This is an independent test of the gap after electroweak evolution. The [two initial rows](entry.csv) use that study's Response with base profile, zero incoming offsets at 170 GeV and .04 step cap to 140 GeV. They contain the endpoint model parameters, F_N and the actual final Y−F,V. The fit coefficients are copied from [the prior low-temperature audit](../../LAW-0244/late/README.md), transcribed there from [Saikawa and Shirai, Appendix C](https://arxiv.org/pdf/1803.01038#page=48). The anchor values are calculated thermal references. They are not independent measurements.

## A conservative fluid rival

Write C=3M²m², r=ρ/C, F=(ρ−3P)/C, N=ln a from 140 GeV and q=ln r+4N. For a common s=s₀ exp(−3N), set f=q_N, F=rf, P=Cr(1−f)/3 and T=Cr(4−f)/(3s). These give dρ=T ds, ρ+P=Ts and

    g=F_N/r=f_N+f(f−4),       c_s²=(1+g/(4−f))/3,       T_N/T=−3 c_s².

A decreasing T defines a single-valued equilibrium P(T). Use the 140 GeV entry and the fitted 100, 80, 60, 40, 20, 10, 5, 2, 1 and .4 GeV densities and entropies. The knot locations come from entropy conservation. Fit piecewise quintic q to q,f and f_N at each knot, using the supplied initial F_N and centered log-temperature differences of f and N at the others. This reproduces all anchor values. It dips to f≈−.0083 between 20 and 10 GeV. Removing the 10 GeV knot still permits −.0037. The dip is a problem if requiring a positive trace throughout. The thermal speed and heat capacity remain physical in this test. The low-temperature nonnegative trace hypothesis below .4 GeV is separate.

On .02<N<.32 add the following function of entropy to q, using the undisturbed r in the definition.

    δq = A r W cos θ,     W=sin⁶[π(N−.02)/.30],      θ_N=ν/√r.

Take W=0 elsewhere and measure phase from N=0. Every calibrated anchor is untouched, including derivatives through order two. The fluid has no explicit time-dependent source once chosen. The tuning uses prior knowledge of m and the background evolution. The resonant derivative F−F_base contains a term −Aν r^(3/2) W sin θ. At ν=1 the driving frequency in mt is approximately one. This term is small in F but can add coherently for many cycles. For a prescribed background with h≈√r, the change in the complex oscillator projected at the end b of the driven calculation is estimated by

    i ∫ exp[3N/2+i(θ₁(N)−θ₁(b))] δF dN /(k√r),

where θ₁ uses unit frequency and k is the 140 GeV unit-target amplitude. This approximation neglects changes in expansion and terms of relative order h in the oscillator response. The main calculation solves the full nonlinear Jordan constraint and field evolution with each perturbed fluid.

At 100 GeV for A=.12, ν=1 and zero phase, the 20 meV change is 1.23916 target amplitudes versus 1.23857 from the integral. The output is 1.24810. The ν=1.3 control changes the amplitude vector by 5.9×10⁻⁷. At fixed temperature, the resonant example changes the fitted density by at most .0121%, entropy by .0092% and sound speed squared by .0101 on the sampled grid. For 5.43 meV, A=.02 gives a response near .76 with a sound speed squared shift of .00170. Both signs and quadratures appear in [the log](ripple.log). The largest change on doubling the fluid grid from 16001 points and tightening the solver was below 10⁻⁸. No lattice uncertainty or probability is assigned to these profiles. A resolved bound on heat capacity or on its spectral variation in this temperature interval would challenge the example directly.

## Propagation after the ripple

The first estimate at 100 GeV left a forcing budget .091 at 20 meV. As an exploratory correction integrate to 60 GeV, then estimate the residual analytically. Use the [parent energy identity](../../LAW-0244/continuation.md) with B=F exactly. This avoids jumps of higher derivatives. Put w=Y−F, z=V−hF_N, L²=w²+z² and Q=exp(3N/2)√(L²+3hwz)/k. Define D=F_NN+F_N and b=(r+F²/4)/(1+F+F_N). Then

    R=bD+F F_N/2,    d=D/(1+Y+F_N),    c=F_N/2+d[(Y+F)/4−b].

Use 32 panels in each remaining segment. On a panel bound |f|, |g| and |D|/r by U,G,H from polynomial Bernstein control values. The numerical hulls give −.009≤f≤.13, G≤.50, H≤6.87. For L≤4k exp(−3N/2), the lower bound r≥r₀ exp(−4.009N) gives L/√r<.0004. The constraint brackets h between .99√r and 1.01√r, with h<.003. Consequently |d|≤1.01Hr, |c|≤(.5G+.001H)r, |h′|≤3r+L/2 and |R|≤(1.001H+.5UG)r². The [checked energy identity](Ripple.lean) yields

    |Q_N| ≤ (a√r+L/√r) Q + 1.1 exp(3N/2) (1.001H+.5UG) r^(3/2)/k,
    a=[4.5+2.02(.5G+.001H+1.01H×.003)]/(2×.99²).

Integrate upper bounds I,J on these two coefficients by endpoint maxima on each panel, using decreasing r. Then Q_start exp(−I)−J ≤ Q ≤ (Q_start+J)exp(I). Results below 1.8 close the bootstrap strictly. At .4 GeV convert z back to V, allowing .51 r^(3/2) before rescaling. Use the prior 1±.00002 margins on the two modified norms and add 4.5r exp(3N/2)/k for the [late drift](../../LAW-0244/late/README.md). These trajectories enter the required small branch. The following brackets are conditional on the numerical inputs and coefficient hulls. The ODE and floating polynomial bounds are outside the proof kernel.

| Mass, meV | A and initial phase | Q at 60 GeV | Late amplitude in target units |
|---|---|---:|---:|
| 5.43 | 0 | .932 | .845–1.018 |
| 5.43 | +.02, π/2 | .286 | .200–.372 |
| 5.43 | −.02, π/2 | 1.676 | 1.588–1.764 |
| 20 | 0 | .021 | .014–.028 |
| 20 | +.12, π/2 | 1.220 | 1.212–1.228 |
| 20 | +.096, 0 (exploratory) | 1.0002 | .9926–1.0078 |

Square the amplitudes for abundances. The 20 meV example restores near-unit amplitude by adding structure to a fluid model. The use of a tailored frequency, delay and amplitude makes this a stronger rival than a smooth Standard Model interpolation. It does not predict the actual abundance or a new particle. Thermal time and spatial scale are supplied by metric evolution. The same records still permit a fundamental metric.

Use `bash replay.sh` or `bash replay.sh --skip-lean`. Six Lean results cover algebra, with six UNSAT and one SAT solver control. Numerical replay compares floating values with 2×10⁻⁵ relative and 5×10⁻⁹ absolute tolerance.
