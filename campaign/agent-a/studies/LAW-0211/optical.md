# The optical measure of the physical photon

[Action and normalization](../LAW-0210/action.md) · [Inverse calculation](inverse.py) · [Arb output](inverse.log) · [Independent quadrature](independent.log) · [Adversarial construction](matrix/README.md)

## Which part is the same as a direct Maxwell term?

**Analytical model.** Use the previous compact, log-compensated five-group spectrum with 62 neutralizations at threshold 8. J denotes summed retained matter current density, t squared invariant mass, Q spacelike momentum squared. Let Z=∫J/t=4π/α and M_j=∫tʲJ, C=Z/M₀. All integrals over spectra are in tower units. With dw=J dt/(Zt) a probability measure, m=⟨t⟩ and s₂=⟨t²⟩,

    X(Q)=⟨t/(Q+t)⟩,   F(Q)=1−CQX(Q)=⟨t²/(Q+t)⟩/m,
    D_P=1/(QX)−C,    Y(Q)=1/(Q D_P)=X/F.

These follow from the same constrained connection, including the direct exchange term. No new radius is set. Apply [Physical.moment](Limit.lean) to a=t,t². For Q=n, aₙ=QX and bₙ=QmF tend to m and s₂. Therefore Y=m aₙ/bₙ→m²/s₂=1/W. The same proof works along arbitrary diverging positive scales by monotonicity of Qa/(Q+t). The Z3 and symbolic [checks](exact.log) include the two-line case.

Agent B is right about the ultraviolet equivalence. For fixed normalized shape X, the direct response is Y_d=η+(1−η)X. Take η=1/W. Then both are one at zero and have the same positive asymptote. The spinless condition παW/4≤1 is precisely η≥πα/4 [proved](Response.lean). However

    Y_d − Y = η(1−X) − CQX²/F.

At Q=1 this difference is .0016872441, or over 14% of Y. At 200 GeV it is .000394445 [certified](diagnostics.log). A fixed-shape rescaling differs from a refit of the mass. Changing the entire direct optical spectrum can reproduce Y as follows.

## Poles, residues and absorption

Write Q=−u+i0. On the interiors of the bands X has imaginary part −πJ(u)/Z. Direct complex division gives Im Y=Im X/|F|². In the gaps f(u)=F(−u) satisfies

    f(u)=∫tJ(t)/(t−u) dt/M₀,       f′(u)=∫tJ(t)/(t−u)² dt/M₀>0.

There are no nonreal zeros of F since the imaginary part of its integral has a strict sign in each open half-plane. There is no zero outside the outer endpoints. An upper sharp edge gives f=−∞ immediately to its right. In the five intervening gaps the limits at the next lower thresholds have signs +,+,−,+,−. The continuous low band consists of overlapping rows. Every interior point with finite nonzero J excludes a real zero. At internal sharp edges F diverges and Y stays bounded. At every root u, X(−u)=−1/(Cu). Thus the residue of Y is R=1/(Cu f′(u))>0 [Lean](Optical.lean). The analytic functions have only the indicated logarithmic or square-root endpoint behavior, so a subtracted contour closed at infinity gives

    Y(Q) = 1/W + Σ Rᵢ/(Q+uᵢ) + ∫ J(t)/[Z |F(−t+i0)|² (Q+t)] dt.

| u in tower units | √u/M_P | R | R/u |
|---:|---:|---:|---:|
| .751024958 | 1.59779 | .0005682993 | .0007566983 |
| 2.622983226 | 2.98601 | 4.65402×10⁻⁷ | 1.77432×10⁻⁷ |
| 13.51577859 | 6.77818 | .0112695242 | .0008338050 |

**Certified inputs and brackets.** [Code](inverse.py) uses the inherited β primitives and opposite residual signs. Differentiate the β primitive 2[atanh y−k atanh(y/k)] above a whole row, y=√(1−a/b), k=√(1−a/u), and its real arctangent continuation below the row. A [separate numerical integration](independent.py) of tJ/(t−u) and tJ/(t−u)² uses t=a exp(r²), sharing the fitted inputs. This checks the three poles independently of differentiating those primitives. The soft shares are .0057316111 constant, .0015906808 poles and .9926777081 continuum. A delta weight in the inverse describes a zero of D_P, not a propagating photon resonance. A smooth matter continuum alone cannot supply the isolated terms.

## Returning the inducing particles to the calculation

**Finite species obstruction.** At each Q take a real positive Euclidean transverse quadratic form K_Q. On a fixed common massless direction v, suppose K_Q[v]/Q=Σ xᵢ(Q) fᵢ(Q)²>0 from inducing loops only. Here fᵢ is the same real vertex seen by the i-th external probe and xᵢ≥0 is its undressed inverse contribution. Assume each xᵢ→0 and finitely many species. All couplings can be included in fᵢ with one common external normalization. The variational estimate of the [matrix reviewer](matrix/README.md) gives

    dᵢ=Q Dᵢᵢ ≥ fᵢ² / Σ xⱼ fⱼ²,       Σ xᵢ dᵢ ≥ 1.

A common cap H must satisfy HΣxᵢ≥1 [Optical.shared](Optical.lean). For one species a shared form factor cancels exactly in exchange. This includes nonpolynomial suppression if both vertices and loops really contain that factor. Zero response with a null kinetic form is outside the hypotheses.

An adversary could switch the largest species from band to band. On momenta [K,2K] the sum of dᵢ exceeds 1/sup_{p≥K}Σxᵢ(p²), tending to infinity. Average on the band with dp/K [Optical.average](Optical.lean). Finitely many species imply a **fixed** species with unbounded averages on a subsequence. The normalized Gaussian density transform is at least exp(−1) throughout this band. Its opposite-charge attraction divided by K grows without bound, beating the spinless kinetic term ≤√6 K. This uses instantaneous exchange, a positive diagonal interaction and available opposite charges for each species. It does not apply to arbitrary four-point vertices, nonfactorizing loops, infinitely migrating species, negative kernels or compulsory counterterms. In particular a physically composite particle need not insert a separable vertex into every loop.

**A constructive escape.** The independent [two-form solution](matrix/README.md) uses a Lorentzian B∧dA term. With M=λ² and inverse two-form kinetic coefficient K_B=M(D_P−1/Q), the inverse photon response is M/(M+QK_B)=Y. The Euclidean mixing is imaginary. A local oscillator realization exposes the physical Maxwell fraction λ²/(M+Σsᵢ)=1/W when the constrained field is eliminated. It requires a new rank-two current. Setting K_B(0)=1 gives √M≈41.063 MeV, about 3.36×10⁻²¹ M_P. This is a normalization choice. The direct same-spectrum alternatives fail the curvature test. Neither this normalization nor the five [radius conventions](diagnostics.log) predict a common length.

## How much of the original spectrum can remain?

**Scalar positive additive completion.** Write Y as a direct current plus an independent passive remainder, each with nonnegative optical measure. Retaining λX requires λ≤1/|F|² almost everywhere on the original bands. At a sharp upper edge J(b−)>0 the logarithm makes |F| unbounded on a set of positive measure for every finite cutoff on |F|. Hence **no positive uniform fraction** can remain. Fitting one extra constant cannot repair the cut.

The sharp-edge assumption matters. For a smooth-endpoint control choose J proportional to h=(t−1)(2−t) on [1,2], zero elsewhere. Normalize with ∫h/t=3/2−2 log 2. Then

    F(−u+i0)=1+6u [3/2−u+h(u) log((2−u)/(u−1))−iπh(u)].

The real part has magnitude below 16 by x|log x|≤1/e, and the imaginary part below 10. Thus |F|²<400, so a share 1/400 of this control X can remain. There are no gap roots. This control changes the spectrum and still pays the high-momentum constant.

**Largest pointwise retained fraction.** Set h(t)=min(1,|F|⁻²) on the charged bands. This saturates the overlap of the two positive measures. Assign the rest of Y to an independent sector including its poles and constant. This realizes the split at the two-point level, without a field derivation of the complement's stress. Apply h also to each row's shear, keeping photon shear fixed. [Interval integration](bands.log) gives

| Fraction lost from original | Enclosure rounded out |
|---|---:|
| Soft current | .008498 to .008527 |
| Gravitational normalization | .18199 to .18237 |
| Event intensity | .67741 to .67770 |

The forecast of a loss above 1% in soft charge failed. Most soft weight lies at low invariant mass. At Q=1 the retained inverse contribution is about .00449 and the residual .00730. Even if the deletions vary by row at the same t, lost shear is at least the lost J times the smallest active Tᵢ/Jᵢ. The integrated [lower estimate](completion.log) exceeds 15.7% of B. These statements allow deletion only. New matter or increased stress support changes the test.

[Algorithm](bands.py) encloses each open cell in Arb. For distant rows below threshold expand 1/(1−u/t) through its first correction with a geometric remainder. Closer rows below threshold use endpoint monotonicity. On or above a cut use the logarithmic primitive with its absolute value and add the imaginary part separately. Narrow slivers of relative half-width 10⁻¹⁰ around endpoints receive the whole 0 to 1 retention interval. Upper bounds there use the absolute positive coefficient envelopes. Grid sizes, endpoint grading and both meshes are logged. The soft integral is evaluated as the original minus the lost integral. The coarser mesh did not reliably separate both scale bands. No probabilistic precision is implied by interval widths.

## Can the extra sector restore gravity?

With just the remaining rows and the photon, the causal-to-paired ratio is in [.97404,.97526]. This calculation uses a changed Newton normalization. Now allow any extra nonnegative shear of total mass E=B−B_retained. Giving it exactly the deleted shear duplicates every gravity reading and leaves the original scale failure. Alternatively, one neutral line at squared mass u can be tuned to make the paired crossing and causal conversion agree. Evaluating the paired residual at the converted momentum gives opposite signs at 1.05 and 1.07. The fitted common scale is about .116 M_P. This is an exploratory fit.

**Held-out failure for all positive refills of this particular retained spectrum.** At Q=4 the old normalized gravitational response is .12551130. To match it within 1%, the refill must contribute at least R=.99 B X_g(4)−B_retained X_retained(4). Concavity [proved tangent](Response.lean) gives E ū/(ū+4)≥R, so its mean squared mass ū≥4R/(E−R)>2.20. This forces a causal momentum above .1270 M_P. The retained rows alone already give a paired residual above zero at .120 M_P with the original B denominator. Any positive refill increases that residual. Thus the two 1% bands cannot intersect. [Certificate](completion.py). The separate [fixed-family theorem](gravity/README.md) considers arbitrary row filters preserving both original normalizations without new species. These two domains differ.
