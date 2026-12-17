# Same matter, different prescriptions for vacuum stress

[Protocol](../competition.md) · [Six distance pairs](pairs.dat) · [Calculation](expansion.py) · [Full scores](scores.log) · [Residual plot source](plot.py)

Use a conserved minimal matter sector, dust, flat expanding FLRW, present scale factor 1 and E=H/H₀. Ignore radiation in these late templates and use natural units except where c is restored. The extrapolation to the bang is part of the specified count template. Early dark energy, perturbations, bias, curvature, a sound-horizon calculation and recombination are outside this score.

### A and U

For baseline A keep the old vacuum offset and its additional fields at their late backgrounds. For U use the covariant unimodular constraint with term −Λ(√−g−∂μτ^μ) in the action density, where the superscript denotes the corresponding vector-density component. Varying τ gives ∂μΛ=0. Varying Λ gives the four-volume constraint. The local equation with conserved matter is

    M² (Rμν − gμν R/4) = Tμν − gμν T/4.

Shifting Tμν by −c gμν gives T→T−4c, leaving the right side invariant (Lean). Bianchi and conservation give ∂μ(M²R+T)=0. An integration datum remains and its identification changes when the zero of energy changes. This algebra does not predict a small observed curvature or protect the shape of a field potential. In an isolated cell with no boundary flux Δ∫τ⁰d³x=∫√−g d⁴x, conjugate to the vacuum density in this action. See [Henneaux and Teitelboim](https://doi.org/10.1016/0370-2693(89)91251-3). A and U both yield E²=Ωa⁻³+1−Ω. Their homogeneous predictions coincide exactly at common Ω,B.

### C and the absolute scale test

Inspired by [Ahmed et al.](https://arxiv.org/abs/astro-ph/0209274), choose a different, explicit prescription. Track a comoving cell through its dust worldlines. Set the integration constant after subtraction to zero. Add a separately conserved homogeneous fluid in the dust frame. For a present volume η H₀⁻³, define

    I=∫₀ᵃ b² db/E(b),   V₄=η H₀⁻⁴ I,   N=M⁴ V₄,
    ρc=M⁴/√N,    E²=Ωa⁻³+K/√I,   K=1/(3√η).

M is the reduced Planck mass. N is the mean count, with the common count length M⁻¹ an assumption. Each independent unit sign in the action contributes ±1/V₄ to a putative density, so the signed sum has mean zero, variance N/V₄² and covariance N₁/(V₁V₂) between nested volumes 1 and 2. Its fractional scatter relative to the RMS is unity, even for huge N. For the positive RMS closure alone a Poisson fluctuation in the count instead gives fractional scatter ≈1/(2√N) at large N. These are different experiments. No derivation turns the signed process into a homogeneous positive fluid. Changing count density or the size of the cell changes the normalization. Choosing a Hubble cube already invokes a metric scale.

At η=1 the absolute prediction is Ω≈.315252, I₀=.236972, w₀=−.296681, q₀=+.195273. The apparently promising matter fraction fails as a history. In flexible C set K=(1−Ω)√I₀, so η is fixed by Ω. Conserve the fluid by setting its pressure through dρ/d ln a=−3(1+w)ρ. Assigning w=−1 at varying density would violate this conservation law.

### A stronger obstruction than the frozen forecast

Let u=d ln I/d ln a=a³/(EI), X be the fluid fraction, ν=−d ln ρc/d ln I, n=−d ln E/d ln a and prime mean d/d ln a. Then

    w=−1+νu/3,    n=3(1−X)/2+Xνu/2,
    u′=u(3+n−u),    q=n−1.

For C, ν=1/2. At the dust origin I≈2a^(9/2)/(9√Ω), u→9/2. At u=4, u′=2(1−X)>0 for nonzero dust. A first crossing from above is impossible. Thus u≥4, w≥−1/3 and **q≥(1−X)/2>0** for the entire expanding solution. The same argument works with variable ν≥1/2 if the solution starts above the barrier. Lean proves the algebra at the barrier and the inequalities, the differentiable evolution and crossing argument are analytic. This strengthens the frozen bound without refitting. It rules out acceleration for a family of comoving count prescriptions. Changing to a causal past cone, exchanging energy with matter or changing the growth of the signed variance can change the result.

One independent test uses a calibrated redshift drift. In FLRW, ż=(1+z)H₀−H(z)≤0 for this family since n≥1. Distance gives a separate integral test, Dₘ≤(c/H₀)ln(1+z). Combining radial and transverse distances gives DM/DH≥(1+z)ln(1+z) with no r_d. These are theoretical consequences. No redshift drift was measured here.

### Numerical comparison

Integrate Y=I√Ω/a^(9/2) as a function of s=K Ω^(−3/4) a^(3/4). Then dY/d ln s=(4/3)[(1+s/√Y)^(−1/2)−9Y/2], Y→2/9. Solve s₀/√Y₀=(1−Ω)/Ω. The first Ω=.001 bracket strayed outside the tabulated s range and failed before fitting. The fixed-cell root uses [.05,.99], independent of fit priors. A direct I evolution agrees in inverse E at the data redshifts to 2e−10 at six sample Ω. This is a numerical precision check.

Use [DESI DR2 II Table 1](https://arxiv.org/html/2503.14738v2), with combined LRG3+ELG1 once, omitting isotropic BGS, using both published errors and their correlation per row. Ignore cross-bin covariances. These six pairs are the specified BAO subset, distinct from full DESI or combinations with supernovae or the CMB. The paper's evolving-dark-energy fits do not imply support for this particular count law.

For unit template t=(∫dz/E,1/E) and inverse covariance W, define A=tᵀWt, b=tᵀWd/A, χ²min=(d−bt)ᵀW(d−bt). Integrate exp[−(χ²min+A(B−b)²)/2] over the uniform B prior using erf, then integrate uniformly in Ω. B=c/(H₀r_d). The unit model has only B. Constants shared by all models drop out. Report natural logs relative to U. Prediction ratio for the reserved pair equals the all-data ratio divided by the training ratio. This internal holdout used already public data.

| Model | Active parameters | Ω, B all data | χ² train | χ² all | AIC all | log ratio train | log ratio reserved | log ratio all |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| A or U | 2 | .29465, 29.444 | 10.07 | 10.15 | 14.15 | 0 | 0 | 0 |
| C | 2 | .15000, 34.767 | 74.47 | 75.00 | 79.00 | −34.337 | +.185 | −34.152 |
| C unit | 1 | .31525, 36.566 | 175.19 | 234.30 | 236.30 | −80.067 | −29.099 | −109.166 |

![Distances predicted from five bins](residuals.svg)

C hits the primary lower bound. Prefer the prior-integrated calculation to the nominal AIC there. With wider priors the all-data log ratios become −25.676 and −108.809. The flexible reserved score flips to −4.610. At the primary training optimum A/U predicts (38.847,8.654), C (38.631,8.687), C unit (37.963,7.981) at z=2.33 versus (38.988±.531,8.632±.101). Under the primary priors the last pair alone modestly favors flexible C after training.

The erf calculation and weighted sum use Arb conditional on numerical coefficients and nodes. Doubling Ω quadrature from 112 to 224, changing distance order from 24 to 40 and reducing the ODE step changes each log integral by less than 1e−5. The printed Arb radii do not bound ODE, quadrature or likelihood-model error. Prior changes dominate numerical resolution. H₀ and r_d separately, baryon split, individual masses and vacuum counterterms are unidentified. This score neither measures the axion nor distinguishes A from U.
