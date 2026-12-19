# A quantum comparator with an energy account

[Protocol](plan.md) · [Independent challenges](extension.md) · [Lean](Stress.lean) · [Spectrum](spectrum.log) · [Source tests](extras.log)

## What is fixed by the field?

Use the conventional 1+1 minimally coupled real scalar with Hamiltonian density (π²+φ′²+m²e²ˢφ²)/2, where s denotes the conformal perturbation here. Units set ħ and light speed to one. The first derivative at zero is O=m² normal-ordered φ² after vacuum subtraction. For a Gaussian vacuum the connected noise kernel is 2m⁴W². Linear response uses its commutator. Total driven energy changes by the explicit time derivative of the Hamiltonian, and returns to conservation after switch-off. This is a prescribed metric and source.

Use the [2D stress spectral sum rule](https://www.sciencedirect.com/science/article/pii/0550321391901024) and compare with [gravitational form factors](https://arxiv.org/abs/1803.06948). Write s for invariant mass squared below. Combining the two propagators with a Feynman parameter and integrating the two Euclidean loop coordinates gives

$$\Pi(Q^2)=\frac{m^4}{2\pi}\int_0^1\frac{dx}{m^2+x(1-x)Q^2}
=\int_{4m^2}^{\infty}\frac{\rho(s)\,ds}{s+Q^2},\qquad
\rho(s)=\frac{m^4}{\pi s\sqrt{1-4m^2/s}}.$$

Use v=√(1−4m²/s). The measure 12πρ(s)ds/s² becomes 3(1−v²)dv/2. Its integral is one, the difference between UV and gapped IR values. The zero-mass integrand vanishes pointwise away from threshold, so interchanging the mass limit and the sum loses this information.

After subtracting the constant and the first derivative of Π at zero, multiply the remainder by 12π/Q². For z=Q²/m² the result is

$$ F(z)=\int_0^1\frac32(1-v^2)\frac{z(1-v^2)}{4+z(1-v^2)}\,dv
=1-\frac6z\left(1-\frac{4\,\operatorname{asinh}(\sqrt z/2)}{\sqrt{z(z+4)}}\right). $$

The subtraction is a convention. The unsubtracted difference Π(0)−Π(Q²) gives the complementary function times Q²/(12π). The pointwise denominator implies z/[5(1+z/4)] ≤ F ≤ z/5. Thus the low-frequency coefficient is exactly 1/5. Lean proves the spectral Jacobian algebra, finite sums and limits for both polynomial moments and the pointwise bounds. Wick reduction, continuum spectral representation, the integral comparison and choice of subtraction remain analytical. The [Arb evaluations](spectrum.py) certify the closed expression, independently checked by quadrature.

| Q/m | .1 | 1 | 2 | 10 | 100 |
|---|---:|---:|---:|---:|---:|
| F | .001996 | .164907 | .434838 | .945442 | .999401 |

On a periodic length 32 ring use m=1 and 128…2048 sites. Frequencies are ω²=m²+4 sin²(πj/n)/a². The zero-momentum Wick contraction gives a pole at 4ω² with weight 2m⁴/(Lω) per real oscillator, hence the charge sum 3πm⁴Σω⁻⁵/(2L). At the finest size c=1.000015 and all five F errors are below .000016. On the same modes restrict X=1/(2ω), P=ω/2 to half the sites in position space. Sum Gaussian entropies of the symplectic eigenvalues from XP. Three times the last three-point slope against log(1/a) is .997726 for both half and half-plus-one cuts. This applies the [two-endpoint entropy benchmark](https://arxiv.org/abs/hep-th/0405152). These are numerical checks on a field with supplied units.

## Work and a rival with identical flat physics

A square change 2εm² in mass squared for duration T gives excitation number ε²m⁴ sin²(ω′T)/(ωω′)² with ω′²=ω²+2εm². Summing ω times that number equals the two switch works from position covariance. At ε=.001 and T=.3,.9,1.7 the finest-ring relative errors of the linear-response work prediction are .0063%, .060% and .242%. A meter can swap |n,n,ground⟩ with |n−1,n−1,excited⟩ in opposite-momentum modes with gap 2ω. For mean occupation b the click probability is q=b/(1+b). Residual pairs have mean b²/(1+b). Collection requires a common future. Arbitrary energy-conserving partial swaps remain possible. With swap probabilities 1/2 except 3/8 at n=2 and one at n=3, the change is (1−q)q²(q−1/4)/2. It vanishes at calibration q=1/4 and is 1/64 at q=1/2.

The mathematical reviewer supplied a stronger degeneracy. Add λRφ/2 to the action density. In flat space this gives an identically conserved improvement proportional to (∂μ∂ν−ημν□)φ, leaving total charges unchanged with periodic boundaries. The curved linear source shifts the Gaussian mean while preserving centered covariance and ordinary reduced Gaussian entropy. Odd Wick cross terms vanish. The trace spectrum gains λ²m⁴δ(s−m²), adding 12πλ² to the spectral sum and 12πλ²z/(1+z) to F. At λ=.1 this adds .3770 to the sum. Equating that sum to ordinary entropy requires extra stress and UV assumptions. Curved field parity excludes this linear rival if imposed. An independent R² coupling changes the conformal Hessian by 8αQ⁴ without an absorptive line. Flat calibration alone cannot fix these terms.

**Discriminator.** For a pulse ε cos(t) exp(−t²/(2T²)) at m=1, T=4, the reference pair work per length and ε² is 1.39×10⁻⁷. The improved theory adds .125664 from its single-particle line. A signed mean-field measurement or a subthreshold energy measurement distinguishes them. This is a model prediction for an externally driven field.

## Charge and color

[Gauge code](gauge.py) uses the previous open staggered chains on length √2. The electric energy V is hΣ(Lⱼ−(−1)ʲ/4)²/2 in the centered Abelian model and hΣ(Σᵢ≤ⱼQᵢ)²/2 in the axial two-color model. The kinetic term is −T/(2h). Couplings are one. Perturb by 2εV for .9. The centered vector 2(V−⟨V⟩)|0⟩ gives a spectral measure via reorthogonalized Lanczos. Integrate 4sin²(.45E)/E over gaps E and compare against independently exponentiating the switched Hamiltonian. Zero electric coupling gives silence.

| Group | Sites | Work / ε² from spectrum | Direct | Error if all variance at lowest gap |
|---|---:|---:|---:|---:|
| U(1) | 6 | .038139 | .038134 | +12.2% |
| U(1) | 8 | .036711 | .036705 | +19.9% |
| SU(2) | 6 | .031632 | .031624 | +65.0% |
| SU(2) | 8 | .026783 | .026776 | +83.4% |

The two-color lowest excitation has negligible trace weight even though its total color Casimir is consistent with zero. [Parent data](priorColor.dat) give ten-site gauge-fixed entropy reductions .51–.95% against the two-species free cut. The free continuum benchmark is c=2. Neither this fractional reduction nor the work directly measures an interacting central charge.

[Refinement](resolve.log) repeats the static Schwinger test. The original flat squared-mass extrapolation .32600 versus 1/π (+2.42%) moves to .32240 (+1.29%) for the 14–20 fit. The direct 20-site value .31593 is .75% low. Four oscillatory cuts lie in .31344–.31525 at 18 sites. Sliding the extrapolation window by two sites moves the k=3 result from .4040 to .1852. The projected sin² normalization is stable at machine precision. Under-resolution and an unstable fit are evident. The continuum curved gap remains unresolved. An initial nearly symmetric eigenvector start missed a low free level at 18 and 20. [Rejected output](rejected.log) is excluded. Random starts and a check against the exact open free squared gap [2sin(π/(2(n+1)))/h]² repair that issue. The tests use supplied static cuts, without gauge evolution on a general order.
