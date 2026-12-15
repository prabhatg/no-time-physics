# What the spectral verifier checks

The following form reductions are analytic assumptions behind the **certified finite inequalities**. At fixed box size bounded matter currents couple linearly to finitely many positive-frequency oscillators. Creation and annihilation are infinitesimally form bounded relative to the number energy. Use the closed semibounded form and the variational principle, or nested finite occupation cutoffs and density. No finite photon cap enters the lower bound. [Lean](Pole.lean) verifies list costs, Gram algebra and implications for directed bounds. [Z3](guard.py) checks the scalar inequalities. The operator reductions themselves are not machine-formalized.

Let B_j denote the signed emission matrix and use a retained energy c(j)+b below Ω. Between sectors n and n+1 with n≥1 complete the square on annihilation with weight Ω−c−b against g B_j. Summing the annihilation norms consumes the corresponding number energy above one photon. This subtracts the Gram penalty Σ g² B_j†B_j/(Ω−c−b) at n≥1, leaves all the energy Ω at n=1 and at least c(total photon momentum)+2b above. The one-emitter penalty is M_i. Keep the 0↔1 transition. Schur elimination at candidate x subtracts the positive term g² B_j†(H_{P−j}−Gram+Ω−x)⁻¹B_j at zero photons.

## 1. Charge reference

Let d(i)=min(|i| modulo the zone as a circular distance, L/4) in mesh steps. It is subadditive. In motion use v=.706, c(i)=v d(i)h, b=.27h, h=8/L. At rest v=0 and b=.60h. Repeat the [high-sector completion](README.md) for an isolated charge. At all i prove a lower energy xᵢ=lb+vh[d(i)−d(P/2)]. For all i, wᵢ−Mᵢ+b>xᵢ. Thus at least one photon paying c+b always suffices by subadditivity. If even wᵢ−Mᵢ>xᵢ use completion from zero photons on. Otherwise keep the first transition and test the one-photon scalar Schur condition with the one-photon M subtraction. For n≥2 the previous inequality suffices. Free escaping photons also cost at least c. Thus the sum for any partition is ≥2lb. At equal partition a one-photon trial gives the upper endpoint, including for the projected calibration.

## 2. Rest lower comparison

For n≥1 the signed Gram penalty is at most 2(Mᵢ+Mⱼ) on the two charges by the two-term square bound. At test energy x let tᵢ=2wᵢ−4Mᵢ−x. At matter momentum R and retained photon energy y the diagonal is Dᵢ=y+(tᵢ+t_{R−i})/2. At n≥2 take y=2b, and at n=1 take y=Ω. The Coulomb matrix Uᵢₗ=A_{i−l} is entrywise positive. Bound the spectral radius of U D⁻¹ by its largest row sum. Convexity of reciprocation and rearrangement yield

    ρ(y) = Σ A↓ᵢ /(y+t↑ᵢ) ≥ max_i Σ_l Uᵢₗ /Dₗ .

Each half uses an independent permutation. The verifier sorts upper A and lower t, checks every denominator and ρ<1. Consequently D−U ≥ (1−ρ)D as forms by similarity to the symmetric normalized matrix. This proves high-sector positivity and bounds the one-photon inverse.

At total momentum zero the two velocities have opposite signs and so do the charges. Each emission row is proportional to the sum of the two corresponding vacuum amplitudes. For j and incoming i the eliminated quadratic term is bounded above by

    Jⱼ(i)² Σ_{q₁=j} g²/[(1−ρ(Ω))D_{i−j}] · |vᵢ+v_{i−j}|² .

This includes the coincident column case. The resulting lower Schur comparison is symmetric with nonpositive off-diagonal entries. Floating Cholesky proposes a positive multiplier z. Interval verification of all rows S z>0 proves positivity by diagonal dominance after congruence with diag(z).

**Changes from LAW-0195.** In the massive rest comparison take b=.30h. For the pair rest lower bound complete the q=0 oscillator square first, on all occupations. Its emission at opposite velocities is 2J₀(i), so subtract 4g₀²J₀(i)²/μ in the vacuum of the other modes. On their positive occupation sectors the original M overpays that oscillator by using μ−b instead of μ. Other modes alone determine the remaining occupation count. The coarse unsplit test had ρ>1 at L=512. No mode is removed in the massive trial or charge comparison.

## Moving lower and trial upper

Complete squares from vacuum with b=0, retaining c and the **signed** Gram. Test each residual matter block R with c(P−R) added. Far from the minimum use twice the two one-emitter penalties and the Coulomb row sum. Else reconstruct every signed entry, retaining cross terms including j=0. Bound the absolute combined off-diagonal coefficients and use a positive multiplier with interval row dominance, including the absolute j=0 interaction. [Moving comparison](moving.inc) checks 69 full blocks at 768.

[Search](search.py) proposes the even vacuum trial around equal partition in 10⁻⁸ units. Omit Nyquist, retain all other indices. At trial ceiling Y use the one-photon component −g(B_j u)_i/[w(i)+w(P−j−i)+Ω−Y−Umin] where Umin bounds below all Fourier eigenvalues of the attractive matrix A. Thus −A≤−Umin I. The resulting upper form at Y must be negative. The actual trial also yields the image and photon norm allowances. The failed moving ceilings 2.81728, 2.82001 and 2.82052 at widths 32,64,128 were widened by .00002. Search and margin tuning are outside the proof. The score rule stays fixed.

Use the normalized moving trial itself as a common readout. Translate both charged indices back by half the momentum for rest, leaving the photon components unchanged. Bound the translated overlap below from the vacuum dot product minus the worst photon overlap, normalized with upper norms. For floor l, trial ceiling h and energy cut D>h the inclusive projection weight is ≥(D−h)/(D−l). Transfer to the common source by subtracting the state distance from its square root at rest. Use 90% of the minimum rest deficit as cut deficit. In motion average the minimum guaranteed deficit with the smaller of 99% thereof and 1.01 times the largest target. In the three cubes that cut itself excludes 1%. This extended source was selected by exploration. It supplies inclusive spectral weight and cannot identify a single local pole.

## Arithmetic and replay

[Arb](large.py) checks directed 10⁻¹⁴ mesh inputs. [Interval verifier](large.cpp) uses IEEE binary64 nearest, no fast math or contraction, outward adjacent numbers for elementary operations and square roots. Bin positive mode weights at each axial index by frequency with actual enclosed minima and maxima. [Rest](large.inc) evaluates monotone ρ at the minimum or at a lower dyadic endpoint. Positive sums of fewer than 8192 resolvent terms use a relative 10⁻¹¹ margin covering 8200 rounding errors at 2⁻⁵³ including denominator evaluation. The enforced positive denominator and weight bounds exclude underflow there. Dense floating solves only propose multipliers.

[Inputs](inputs) specify L, M, μℓ, rest charge bounds, rest pair bounds, moving charge bounds, moving pair ceiling and optional moving floor (default 2.815). [Output](verified.txt) gives header L, M, μℓ and paired endpoints in trillionths for coupling scale, contact, work, force and normalized force. Each momentum row starts L,P and four endpoints T low/high, E low/high in 10⁻⁸ ticks widened by one. The last two pairs are interval evaluations of image and photon norm allowances in trillionths. Only upper endpoints constrain a shift or norm. [Scores](scores.csv) are outward in millionths after the first four fields. [Margins](margins.log) are diagnostics.
