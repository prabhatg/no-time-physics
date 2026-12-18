# What follows if a smooth coframe is supplied?

[Protocol](composite.md) · [Numerical cell sum](lattice.py) · [Log](lattice.log) · [Exact contraction](exact.py) · [Polynomials](exact.log) · [Finite spin check](finite.py) · [Raw amplitudes](finite.log) · [Intervals](response.log)

The [microscopic study](microscopic.md) and this branch answer different questions. Here impose a coherent coframe in a chosen internal gauge and factorize products of edge bilinears. The classical Einstein–Cartan coupling is an **input**. A nonzero microscopic condensate, stationarity of this ansatz and its fluctuation measure have not been established.

## Which fields enter?

On the same periodic four-dimensional Freudenthal complex take one material coordinate per edge step. Let e=I+h so the metric changes at first order by 2h. For d=xⱼ−xᵢ use fᵢⱼ=(eᵢ+Rᵢⱼ eⱼ)d/2. Here Rᵢⱼ transports a vector back to i. Insert the [simplex curvature](simplex/README.md) with coefficient −1/2, vanishing net volume coupling and no other fitted contacts. This convention gives −∫√g R at leading smooth order. Indeed an infinitesimal oriented triangle contributes half the curvature times its two edges. Antisymmetrizing four edges and contracting the two epsilon symbols gives twice the scalar curvature after the 24 cells per cube. The physical spacing and conversion to Newton units remain independent. This is the torsion-free branch. Additional torsion or a frame-background potential would change the test.

Let q=t n, t=2π/N. For h exp(iq·x), the integrated linear spin link is the antisymmetric matrix

    Aᵢⱼ = i [(h d) qᵀ−q(h d)ᵀ] exp(iq·(xᵢ+xⱼ)/2) sinc(q·d/2).

Use sinc(s)=sin(s)/s. This follows from ω_μab=∂_b h_μa−∂_a h_μb. In the triangular product the linear term is A+B+C. The second antisymmetric term uses half the sum of the three ordered commutators. Along one edge the linear connection is a scalar profile times one generator. Nonlinear link corrections entering linearly sum to a boundary difference at uniform flat frame. For the spatially averaged quadratic score only their zero Fourier component could contribute. A translation-invariant antisymmetric edge correction can be checked by summing the incidence weights at fixed displacement. Only the two opposite momenta are paired. The independent finite test uses exact matrix exponentials of the linear generator on each link and actual Clifford triangle traces.

## What was tested

For Euclidean unit vectors x,y,z,w put P(v)=vvᵀ, S(u,v)=uvᵀ+vuᵀ and v=x−y. Normalize the quadratic action per site by mean-square amplitude times q² tr(h²). The [#600 coordinate test](../LAW-0280/rivals/README.md) demands four equal nonzero tensor readings and five zeros at two derivatives. It is complete in the reflection-even hypercubic class. The Freudenthal subdivision itself breaks independent reflections. The nine probes are necessary here, and are supplemented by a reflected diagonal. No inference of full nonlinear covariance is made from them.

| Probe | n | h | Limiting target | N=256 bare | N=256 combined, m/Λ=0 | m/Λ=1 | Largest absolute change from N=128, combined endpoints |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | w | S(x,y) | 1 | .999875 | .999847 | .999860 | .000460 |
| 2 | w | P(x)−P(y) | 1 | .999875 | .999847 | .999860 | .000460 |
| 3 | x+y | S(v,z) | 1 | .999624 | .999631 | .999628 | .001117 |
| 4 | x+y | P(v)−2P(z) | 1 | .999624 | .999631 | .999628 | .001117 |
| 5 | w | P(w) | 0 | 0 | 0 | 0 | 0 |
| 6 | w | S(x,w) | 0 | 0 | 0 | 0 | 0 |
| 7 | w | P(x) | 0 | 0 | −.00006023 | −.00003240 | .000181 |
| 8 | w | P(x)+P(w) | 0 | 0 | −.00003012 | −.00001620 | .000091 |
| 9 | x+y | P(x)+S(x,y) | 0 | 0 | −.00001004 | −.00000540 | .000031 |

The combined calculation adds a single continuum [heat response](spectral.md) to the quadratic branch, in units Λ=1 with κ=48π². Divide by 1+exp(−m²) to compare shapes at common infrared normalization. The mass factor multiplies the continuum spectral trace alone. The grid at m=.25 is in [response.log](response.log). This is a hybrid sensitivity test. It is not a fermion determinant discretization. No coupling from the separate Standard Model gauge exercise is being added.

## Exact finite-size response

For each of 24 simplices and 120 permutations pair the real Fourier waves. Put T=it and Z=exp(it). Each link has a Laurent polynomial in Z and T, with integer displacement projections no larger than two. [Exact summation](exact.py) clears factors of two, contracts small integer arrays and collects the powers symbolically. Each phase numerator before averaging is bounded by two terms with coefficients at most twice the integer generator. Entries of h here are at most two, |dᵢ|≤1. Even bounding each generator by 16 and the wedge entries by 10⁴ leaves the 2880-term integer contractions far inside signed 64-bit range. The results divided by t² are

    A = −1/2 + sin(t)/t + (1−cos t)/t²,
    B = (1−cos t) [6+18 cos t−4t sin t]/(12t²),
    readings = (A,A,B,B,0,0,0,0,0).

The reversed diagonal gives A instead of B. Both tend to one with leading errors −5t²/24 and −5t²/8. [Lean](Core.lean) checks the reduced limits and diagonal sign at the four-site wave. [Arb](response.py) bounds each reading. The direct sum agrees to absolute 10⁻⁹. At N=256 the largest bare error is .00037646 and the two-grid Richardson value for B is .999999845, versus .999997519 at N=128. The combined errors stay below .000373. All nine pass the predeclared .001 test at N=256. This is a deterministic convergence comparison at shrinking wave number. There is no ensemble of independent data giving a chi-squared significance.

**The new short-wavelength test** is to compare directions (1,1,0,0) and (1,−1,0,0) at equal magnitude. For N=4 the bare response is −.00956422 and +.54190451 respectively. This sign flip survives evaluation with nonlinear spin matrices and indicates a short-scale instability of that bare branch. At N=4 the two axis polarizations themselves coincide, predicting zero in the [old four-site discriminator](../LAW-0280/tensor.md). The two previous tuned repairs gave opposite nonzero answers. The extra continuum contribution changes the diagonal values equally under reflection and can remove this specific negative value. It cannot restore exact reflection invariance of the triangulation.

[Finite matrix verification](finite.log) uses amplitudes .01 and .005 on the original nine probes at N=4,8, followed by fourth-order extrapolation. All 18 cases agree within 10⁻⁷. It tests the original negative diagonal directly. The reflected value follows from the integer contraction. The check shares the triangulation and sign convention.
