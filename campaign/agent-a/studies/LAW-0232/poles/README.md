# Can the joint reading distinguish a massive tensor from a scalar?

[Protocol](plan.md) · [Calculation](pole.py) · [Log](pole.log) · [Review #498](https://github.com/prabhatg/no-time-physics/pull/498)

**A common detector can erase a tensor pole exactly.** Let q denote squared spatial wavenumber in μ² units and X=q/(q+s). Normalize the massless response of a calibrated static dust source to one. Let a be the lens residue of a massive tensor and h the additional slow response coefficient of a scalar at the same squared mass s. Then

    L = 1 + aX
    D = 1 + (4a/3 + h) X
    D/L = 1 + [(a/3 + h)/(1+a)] q/[q+s/(1+a)].

The pure scalar on the right has no lens residue and a shifted squared mass. A gain 1+aX on both of its readings reproduces the entire pair at every q. Equivalently a common blur on the tensor model mimics an ideal pure scalar detector. Indeed, writing b=s/(1+a),

    1/L = 1/(1+a) + [a/(1+a)] b/(q+b).

For a>0 this blur is a convex mixture of a point response and a positive normalized Yukawa kernel b exp(−√b r)/(4πr). Even a DC calibration is identical. At a=.1, s=13.1779289617 and h=0 the impostor has b=11.979935… and slow residue 1/33. Exact fraction substitution checks the nine design bins. Additional common aperture convolution preserves the equality.

This is a static ambiguity requiring a free mass and an unresolved spatial response. It need not describe a causal transient. The infinite kernel can be approximated by moving its tail outside radius B back to the center with uniform transfer error ≤2a(1+√b B)exp(−√b B)/(1+a). Test a separately calibrated spatial impulse or an independently known pole location. Knowing relative gain only is insufficient. This challenge follows the protocol's gain test, with the precise kernel chosen analytically. The remaining scores assume the blur is absent.

## Fisher information

For known squared masses zⱼ let αⱼ,βⱼ be normalized pole residues of the coefficients of T·T′ and TT′. Divide by the massless reference 1/q. Subtract the known Einstein prediction after applying the same aperture. Each paired measurement then has mean

    Σⱼ Xᵢⱼ P (αⱼ,βⱼ)ᵀ
    Xᵢⱼ = sinc(ℓ√qᵢ) qᵢ/(qᵢ+zⱼ),    P = [[1,0],[2,2]].

Here sinc(u)=sin(u)/u. A one-dimensional uniform averaging window of half-width ℓ along a plane wave gives this transfer. Both probes integrate a static perturbation through a common unit-area time filter. Unknown earlier evolution, projected lens geometry, screening, or distinct causal windows change the design. The model treats known pressureless source modes and independent preparations. The background geometry fixes q and the time of stationarity. This is an information test after deprojection. It does not simulate the delivery of these source modes in one fall.

Let C=.01 [[1,.3],[.3,1]] be the covariance of one retained Gaussian pair in normalized units. Four of each five attempts at each q return a pair, the fifth reports silence by construction. The endpoints of the record are fixed, with no delayed changes. With n retained in every bin and independent noise, the Fisher matrix is

    I = n (XᵀX) ⊗ (Pᵀ C⁻¹ P).

For ℓ=.1 and the two parent squared masses s,t=13.1779289617,13.4100382829 the matrix divided by n in order αs,βs,αt,βt is

    917.424  820.853  913.257  817.125
    820.853  965.709  817.125  961.323
    913.257  817.125  909.118  813.421
    817.125  961.323  813.421  956.966

Numerically the columns in X have correlation cosine .99999492 and I has condition number 5.76×10⁶. Exact rank over a noiseless interval does not ensure usable separation. At equal masses fitting arbitrary α and β for each pole is singular. A positive scalar and tensor at one known common mass can still be separated under fixed spin templates and absolute calibration.

## Exposure

Parameterize a single feature by lens tensor residue a and slow scalar residue h. This replaces P above with U=[[1,0],[4/3,1]]. For distinguishing the two proposed spin assignments give the scalar null a free slow amplitude. Test a=0 against a=.10 with h=0 in the alternative. Profiling h throughout makes the test robust to any slow scalar residue at that location. It rejects a pure scalar, without proving that h vanishes. The complementary test of h=.06 against zero profiles a. The estimator is Gaussian with variance 1/(nJ), where J is the squared length of the whitened signal column after orthogonal projection away from all nuisance columns. Independent inversion of the full Fisher matrix checks J. At a one-sided 3σ threshold, power is Φ(amplitude √(nJ)−3). Round up to blocks of five and multiply by nine q bins.

| Nuisance in addition to the other amplitude | Attempts for a=.10 | Attempts for h=.06 |
|---|---:|---:|
| Calibrated isolated pole | 135 | 540 |
| Free channel offsets before aperture | 315 | 1575 |
| Free second pole at t in both channels | 9,236,295 | 50,742,585 |

An isolated tensor needs 90 total attempts at zero aperture width and 360 at ℓ=.3. The [log](pole.log) also tests free additive channel slopes and a local mass-derivative template in each channel. No finite guarantee holds for arbitrary response gains or arbitrarily small residues. These counts are attempts at *normalized mode measurements*. A physical photon count, source mass budget and integration time require additional mapping. There is no inference that G sets C or that these precisions can be obtained in free fall.

## Four-model comparison

For 200 attempts per q (160 retained), whiten the aperture-corrected **prediction** and synthetic residual by C and multiply each bin by √160. Let Y be this residual after subtracting the known windowed massless baseline and Z the whitened active columns. Use independent signed N(0,τ²) coefficients with τ=.2. These priors allow either sign, as is possible in cross transfer. Positivity in a diagonal model would change the odds. Fix s and use equal prior odds, with no search across masses. For each model the Gaussian marginal covariance is I+τ²ZZᵀ. With A=I+τ²ZᵀZ and v=τ ZᵀY, log BF versus the zero-residue model is (vᵀA⁻¹v−log det A)/2. A full data-space Gaussian density cross-checks it.

| Synthetic center (a,h) | Einstein | + tensor | + scalar | + both |
|---|---:|---:|---:|---:|
| (.10,.06) | 0 | 284.375 | 222.035 | 296.863 |
| (.10,0) | 0 | 164.100 | 87.913 | 162.674 |
| (0,0) | 0 | −1.743 | −1.595 | −3.169 |

Entries are **log₁₀** evidence ratios. For the mixed center, log₁₀ BF of both over tensor ranges from 11.87 to 13.38 across τ=.05,.2,.8. These are exact-mean synthetic designs evaluated numerically, without random scatter, unknown blur, uncertain deprojection or empirical evidence. The rival above shows why conditioning on the response matters even with many records.
