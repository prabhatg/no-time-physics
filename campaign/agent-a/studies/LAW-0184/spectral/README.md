# Held-out pulse challenge

**The diagonal residual did not replicate.** The old soft-mode argument depended on a midpoint fluctuation. The new data sharpen a real-time prediction without fixing the speed. The film has only two directions of charge transport. This independent statistical challenge to LAW-0183 cannot establish a bulk speed.

[Design](protocol.md) · [Pre-score extension](challenge.md) · [T24 scores](score.log) · [Later T36 test](longer.md) · [T36 scores](longer.log) · [Sensitivity](stress.log) · [Spectral solutions](refit.log) · [Rotor test](rotor.log)

## What was held out

Reuse LAW-0183's compact sampler and U,V sine harmonics at W=2, L=6, Wilson mass .1, x=.10652. The two momentum stars are axial and diagonal at k=2π/6. T=24 uses new seeds, two starts with 10,000 warmup sweeps and 1,024 fields each at separation 12. After Agent B's review of #401 we added T=36 with 256 fields per start. Reweight with the full Wilson determinant. The sparse two-spin Schur LU exploits the same D and D† pair as before. Four fields per period also use the old dense solve to check log weights. Matrix columns are UU, symmetric UV and VV per lag, from zero through the midpoint, axial then diagonal. Rows begin with start, field index and log determinant. This calculation shares code and calibration with the prior study. Only the draws are independent.

Weight ESS 2,046 and 511 says little about mixing. Axial equal-time lag-one sample correlations reach .38 and .49. Neither set shows saved winding or defects. All errors omit sector and equilibration bias. Use three times the larger of the block-16 and block-32 delete-block errors per specified reading. These are conditional tolerances with no simultaneous coverage claim.

For the diagonal V−.82U autocorrelation, the previous T24 midpoint was +74.57 ± 22.76 in millionths. The fresh result is −4.88 ± 8.02 and the T36 midpoint is +19.32 ± 19.96. Neither enforces any low support. This removes the empirical need for the extra mode in the fresh fits. It cannot exclude a faint low mode.

## Delay one at the original normalization

A positive thermal spectral measure w for UU obeys C_j=∫ K_j dw with

$$
K_j(E)=\frac{e^{-jE}+e^{-(T-j)E}}{1+e^{-TE}},\quad E\ge0.
$$

For perturbation −fU, an impulse at zero gives response ∫2 tanh(TE/2) sin(E) dw at one. With f(t)=exp(t/2)/2 for t≤0 followed by zero, the kernel becomes tanh(TE/2)[E cos E + sin(E)/2]/(E²+1/4). These are predictions from transfer positivity, distinct from a laboratory real-time reading or identification of Euclidean lag one with real delay.

[Coefficients for T24](bounds.txt) and [T36](bounds36.txt) give lower and upper linear envelopes in K₀ through K₁₂, filtered then impulse. Search used a positive trial shape at E=.962 with weight .153 and old standard errors projected to the planned sample size. Shrinking errors around the noisy old means directly failed the positivity premise. The T24 lower filter certificate did not transfer unchanged to T36, so before scoring T36 we repeated the design at that period. The candidate LP is only a discovery tool. Fixed decimal coefficients are the instrument. [Arb](certificate.py) and [the longer-period check](certificate36.py) verify the inequalities on [0,16] by adaptive interval arithmetic. For larger E bound the impulse by 2, the filtered amplitude by 1/16 and K_j by 2 exp(−16j) for j>0. Roundoff allowances apply to the kernel proofs. The Monte Carlo and error calculations use floating point.

Apply each fixed projection to every configuration before jackknifing to preserve covariance. For a separate conservative test propagate coordinate errors with absolute coefficients. Axial bands follow.

| T | Filter, projected | Filter, marginal | Impulse, projected | Impulse, marginal |
|---|---|---|---|---|
|24|.11067–.12958|.10210–.12984|.21125–.25588|.14870–.26478|
|36|.11355–.14131|.09486–.14160|.18437–.26077|.05218–.28049|

The old filter interval .07304–.14828 contains both independent intervals. On the earlier 256 histories alone the original envelopes give .10041–.14592 after projection. The impulse half-widths .02232 and .03820 clear .0448 only under the fresh projected test. Using marginal bands alone fails that criterion. They do not reach the three-way .01688 requirement. The historical .21308 remains inside both impulse intervals even though its fixed spectrum fails elsewhere. The historical .30278 and nominal free .26902 are outside both. These comparisons hold the original amplitudes fixed. The [block and start stress test](stress.log) includes longer blocks where ≥8 blocks exist. Separate T36 starts lose the .0448 precision.

## Is the free pole required?

Under one free lattice pole the ratio C₁/C₀ is at least exp(−E). Diagonally exp(−E)=2−√3>.26794. Even allowing a free scale, the T24 C₀ upper limit .20026 implies C₀−2.5C₁ below .06628, the lower limit on that projection. [Z3](guards.py) checks this contradiction and the relaxed rival. With all UU readings including the projection, the single-amplitude free shape needs at least 3.44 and 4.02 error units on the diagonal. Some starts pass in isolation. Axial minimum errors are 1.77 and 2.35. Propagating the T12 normalization uncertainty independently on each reading gives a different test, which can obscure failure of a common amplitude. Folding longer periods back to T12 under fixed commutator residues misses by at most 2.06 nominal errors. Both old fixed A/B and the old extremal mixtures fail the fresh T24 test.

**A pole threshold can survive the loss of its single-pole shape.** After scoring, solve a minimax LP on positive rank-one atoms (E,a,b,w), with w the T24 equal-time coefficient and at least 10% of predicted UU(0) at the specified threshold. Include the three matrix entries, two residual projections per lag, UU₀−2.5UU₁, residual lag-two minus midpoint and linear delay projections. The T24-only fits use 73 coordinates. Joint fits add 101 T36 coordinates and seven T12 UU values from the old anchor file under common commutator residues w tanh(12E). This is a restrictive thermal model. The old T24 data trained the search, and are scored separately rather than included as fresh constraints. Locked and free thresholds use the prior charged example and free dispersion respectively. Charge has not been refit here.

| Star | Locked E | Free E | Joint maximum error, locked / free | Joint impulse, locked / free examples |
|---|---:|---:|---:|---:|
|Axial|.774427|.962424|2.35135 / 2.35102|.25366 / .25353|
|Diagonal|1.052810|1.316958|2.52274 / 2.52274|.38012 / .38271|

These are existence examples, with no uniqueness or proof of a local microscopic realization. LP ties matter. [Replay](verify.py) tests the stored and regenerated witnesses independently in the exponential basis. It checks positivity, fraction, moments, and each solution's own pulse. It compares optimal objectives to 1e−4 without requiring the same solver vertex. Signed transfer algebra and interval implications are separately checked in [Lean](Causality.lean) and Z3.

## Independent real-time control

[Two rotors](rotor.py) have unfixed phases at adjacent sites of a periodic spatial chain. Freeze all other links and omit the sea. Use the same face law with a=8 asinh(x/2). Its normalized Fourier coefficients exp(−a|n|) follow from summing the geometric series. At fixed total electric momentum Q, relative angle δ, the kinetic transfer is diagonal d_n=exp[−a(|n|+|Q−n|)]. Two spatial faces give W(δ)². Split the transfer as R diag(d) R with R_nm=exp(−a|n−m|), dropping normalization. Project each factor to n within N of floor(Q/2), then set H=−log T up to a constant. At inverse temperature 24 couple U=sin δ. This model has a conserved Q and supplied clock, drive and spatial grid. Q labels an electric sector, independent of the film's static normalization.

Evolve to real delay one after a small ±1e−5 unitary kick. For the filtered test solve (1/2+i[H,·])Y=(i/2)[U,ρ] and evolve Y for one unit. Both agree with the Lehmann predictions within 1e−7 at all 40 settings. At x=.10652 the impulse falls from .11704 to .00914 as Q goes from 0 to 20, and the filter changes sign from −.00978 to .01240. Euclidean lag one is .00840 and .00662 there. All responses satisfy the kernel envelopes computed on the **rotor's own moments**. The last N=48→64 changes are under 3e−10, a numerical check only. Neither time nor distance emerges in this control. A fundamental metric can still reproduce the film and rotor records.

## Replay

Use the parent environment. Run `bash replay.sh /absolute/path/to/old/trace /absolute/path/to/new/spectral` with the decoded record directories. Omit the second argument to regenerate both independent streams. With no arguments the script takes LAW-0183-records.zip from two directories above. Log and stream hashes depend on compiler, BLAS and library versions. The old trace code, anchors and fixed hypotheses are copied from LAW-0183. Prior rows are digest checked. The coefficient discovery scripts are optional and need the prior trace directory. Proof scripts check the frozen candidates directly.
