# What can a ratio of vanishing charged lines measure?

**Certified, conditional on a detector law.** Exact subtraction of a common spectator in log probabilities does not remove statistical attenuation. Under one-pole propagation, a short gate can reduce the required preparations from exponential to polynomial in inverse pitch. An unseen positive tower defeats this improvement. In a pair of explicit spectra even *adaptive* access to all Euclidean times has a stretched exponential cost to identify which lowest gap is present. At a=2⁻²⁰, more than 2³⁵² independent binary preparations are necessary and 2⁴⁵⁴ suffice. The test asks for both error probabilities below 5%.

**Certified finite samples.** On the same eight histories, a disjoint count test for duration, length and thermal lapse passes jointly once. An optimizer allowed to choose the event allocation after seeing the geometry can pass six times. A background metric can reproduce all of these readings.

[Plan](plan.md) · [Masks](masks.log) · [Allocation extension](allocation.md) · [Ratios](sensor.log) · [Hidden spectra](hidden.md) · [Adaptive extension](adaptive.md) · [Lean](Readout.lean) · [Z3](guards.py) · [Replay](replay.sh)

## What is given to the observer?

The resource audit received the [prior charge bound](../../LAW-0201/band.md), masks, thermal model and order generator. It tests a stipulated readout in which **one independent preparation returns a binary flag with probability equal to a positive attenuated line value times efficiency**. This is an additional hypothesis. A Euclidean correlation function need not be an operational probability. The examples are spectral models, without an interacting realization or a proof of relativistic locality. The lower bounds do not cover a direct energy measurement, correlated samples, coherent queries or a detector exposing hidden quantum numbers.

A declared start, registration of every trial including blanks, a fixed end gate, externally labeled momenta j/L for j=0,1,2, and the capacity to repeat a given exposure are inputs. We use units with ħ=1. Under the single-pole hypothesis write

    u=mT,    v=cT/L,    xⱼ=√(u²+j²v²)−u,
    pⱼ(b)=ηⱼ S(b) exp(−bw xⱼ),      b=1,2.

Here m is rest energy, T is the duration to infer, w the chosen fraction, L a length, ηⱼ a fixed per-channel efficiency, and S a common factor including the reference and rest decay. With nonzero probabilities, take minus the log of pⱼ(2)p₀(1)/[pⱼ(1)p₀(2)] divided by w. This gives xⱼ. The common factor may vary arbitrarily from one gate to the other if shared by every momentum. With x=x₁ and y=x₂,

    x²+2ux=v²,   y²+2uy=4v²,
    2x<y<4x,    u=(y²−4x²)/[2(4x−y)],   mL/c = u/√(x²+2ux).

[Lean](Readout.lean) proves cancellation and elimination in common integer units. [Z3](guards.log) checks the real implications, singular controls and exact scale rivals. Both zero gap and an extinct line can destroy the inversion. A detector losing an extra factor exp(−bw xⱼ/40) fakes T larger by 2.5% with no change in the true dynamics. Missing closure makes unanswered trials ambiguous. A zero empirical count is a failed estimate, never replaced by a pseudocount.

## Finite power for one pole

In [sensor.py](sensor.py) take ηⱼ=1/2 and S(b)=exp[−bwT(1+γ/a)] with

    γ=−¼ log[1−⅜(1−exp(−1/256))].

This uses the decay scale of the q=e²=1/8 bound in a synthetic readout. The earlier proof does not imply saturation of the bound. We take m=c=1. The two settings w=1 and w=a refer to the numerical pitch in those units. The latter requires the ability to set fractional gates. Times here are continuous. A fixed lattice with no such controls would change the comparison. The detector sees only flags, commanded settings and closure.

A round uses one trial in each of six cells. With N rounds, the probability of any empirical frequency deviating relatively by more than δ=w/2²⁰ is bounded by 12 exp(−N min(p)δ²/3) by the multiplicative Chernoff inequality. This includes a missing denominator. On success both gaps differ from their targets by at most −4 log(1−δ)/w. Arb propagates the full boxes through inversion and checks that both recovered scales have less than 1% error. The expressions involve a *specified* lower bound on each true click probability. One may use the largest budget over the test grid when the setting is hidden. There is no finite uniform budget as efficiency approaches zero.

To lower bound the necessary cost, change T to 39T/40 at fixed L while increasing the common reference rate to keep T times total common rate constant. Alternatively change L to 41L/40 at fixed T. The corresponding accuracy intervals are disjoint. We require the instrument to work on both members of each pair. For a Bernoulli pair p,q the square-root affinity is H=√(pq)+√[(1−p)(1−q)]. It multiplies over independent trials. Total variation is at most √(1−H_total²) by Cauchy–Schwarz. If H_total²>.19, equal-prior error exceeds .05. [Log](sensor.log) gives d,n, inverse-pitch exponent k and, for each gate choice, exponents of two for insufficient N on the two rivals followed by sufficient N for the nominal two-scale reconstruction. These are per-case bounds. The zero row is a T=L=1 control.

For that control at k=20, 2⁵⁶⁹ long rounds are insufficient on the time rival and 2⁵⁶⁸ on the length rival. The conservative long sufficient count is 2¹¹⁵⁹. The short sufficient count is 2⁸⁶, with lower exclusions 2⁵⁰ and 2⁴⁹. The short protocol costs O(a⁻²) at fixed positive T,L because click probabilities stay bounded below while the fractional tolerance scales as a. This advantage uses a one-pole law at early time.

## Positive rivals which defeat the short protocol

[Initial challenge](hidden.md) and [first verification](hidden.log). Put m=c=L=1 and Dⱼ=√(1+j²)−1. Use an internal label s in ℤ or ℤ+1/2. A diagonal transfer generator has positive energies 1+γ/a+Dⱼ+Bⱼs² at momentum j, Bⱼ=Dⱼ/10. Extend evenly to negative j. Squared overlaps are proportional to

    f(s)=[sin(πs/8)/(πs/8)]⁸,    f(0)=1.

Use the same preparation rule, total weight and fixed soft input q in either world. Momentum-dependent group velocities of excited modes are unrestricted in this example. The P=0 response is exactly identical at all times. At both nonzero labels the lowest **relative** gaps differ by a factor 41/40 and are incompatible with a common measurement accurate to 1%. Both ground residues exceed .26 ([Arb ticks](hidden.log) at 10⁻⁸). Mean, variance and third energy moment are finite by the |s|⁻⁸ tail. Reading the hidden sector directly would distinguish the worlds. It is withheld.

Let h be the density of the sum of eight independent uniforms on [−π/8,π/8]. Its characteristic function is f. It vanishes off [−π,π] and is maximized at zero by Fourier inversion of f≥0. Periodization at spacing 2π, or Poisson summation, gives Σ f(s)=Z=2πh(0) for both offsets. The uniform convolution formula gives Z=8 Σᵢ₌₀⁴ (−1)ⁱ binom(8,i)(4−i)⁷/7!=1208/315. All series here converge absolutely. Multiplication by exp(−Bⱼt s²) convolves h with the normalized Gaussian G of variance 2Bⱼt. The click probability at commanded Euclidean time t and offset r=0 or 1/2 is

    pᵣ = exp(−Et) Σₛ f(s) exp(−Bⱼt s²)/(2Z)
       = exp(−Et) Σₙ exp(2πinr) (h*G)(2πn)/(2h(0)),
    E=1+γ/a+Dⱼ.

Only odd aliases contribute to p₀−p₁/₂. All contribute positively. Their translated supports have disjoint interiors and lie outside (−π,π). The Gaussian tail bound therefore gives

    0≤p₀−p₁/₂≤2 exp[−Et−π²/(4Bⱼt)].

At zero time and at j=0 the difference vanishes. An elementary total-variation union bound optimized over t already gives exclusion through 2²⁵¹ shots at k=20. [Adaptive refinement](adaptive.md) improves this and gives a matching leading exponent.

## Adaptive lower and constructive upper bounds

Write p=p₀, q′=p₁/₂, H for their affinity, and Δ=p−q′. From the two squared differences of square roots,

    Δ²/(8p) ≤ 1−H ≤ Δ²/[2p(1−p)] ≤ Δ²/p.

Since p≥exp(−Et)/(2Z), we obtain

    1−H ≤ 8Z exp[−Et−π²/(2Bⱼt)] ≤ η,
    η=8Z exp[−π√(2E₂/B₂)],   E₂=1+γ/a+D₂.

The least E/Bⱼ is at j=2. At any common record prefix, even an adaptive algorithm uses the same conditional command rule in both worlds. Conditional affinities multiply the corresponding square-root prefix weights, so the total affinity drops by at most η per binary observation. Strategies stopping by N can be padded with constant outputs. At Nη≤1/2 the affinity remains at least 1/2 and total variation is at most 7/8, excluding 5% equal-prior error. [Lean](Readout.lean) proves the grid induction and the finite sum inequality using 4|x²−y²|≤5(x²+y²)−6xy. [Z3](guards.py) checks real steps. Randomized commands can also be conditioned on a common independent seed.

For a feasible test select j=2, let E=E₂, B=B₂ and δ=π/(8+√E). Take t the first strictly higher pitch multiple than (π+2δ)/√(2BE). The tail formula for eight uniforms gives h(π−x)=(4/π)⁸ x⁷/7! when x≤π/4. Retain only the Gaussian integrals over [π+δ,π+2δ] and its reflection at the first two odd aliases. Then

    Δ ≥ 2δ h(π−δ) exp[−Et−(π+2δ)²/(4Bt)] / [h(0)√(4πBt)].

The likelihood test on N identical binary observations has each error ≤Hᴺ by applying Markov's inequality to the square root likelihood ratio. Using p≤exp(−Et)/2 and the previous lower bound on 1−H gives the sufficient budgets with a factor-two margin in [adaptive.py](adaptive.py). Thus the natural log of the minimum hard cap on trials for these two simple hypotheses obeys

    log N* = π√(2γ/(aB₂)) + O(log(1/a)).

Indeed rounding adds ≤a to t of order √a. The δ shift changes the optimized exponent by O(1) and the remaining prefactors cost only logarithmic terms. This is an analytic implication with certified finite constants, no asymptotic theorem in Lean.

[Explicit decision](adaptive.log) at k=20 uses 361735 steps and 2⁴⁵⁴ independent attempts. Choose the integer tower when the total click count is at least the logged integer threshold. The checker encloses both means directly through |s|≤96.5 with a geometric Gaussian tail using f≤1. It checks both binomial Chernoff exponents at the rounded threshold exceed log 20. The comparison assumes exact control of efficiencies, preparation and closure. It consumes a prohibitive number of preparations. No attempts were physically executed.

## Disjoint time, length and bath

[Inputs](freeze.sha256) retain the original fixed-size samples at dimensions 2 and 4 and n=128 through 1024. [Masks](geometry.py) use external coordinates on the integerized samples. The observer sees labels, membership, trial closure and occupations. The assignment uses a permutation seeded by [202,d,n] modulo four and every role receives n/4 events. Station, moving, echo and thermal registers therefore have disjoint event sets. Motion reversal is a separate test. The near/far bath stations are disjoint from each other. Thermal species read independent shell replicas with the same count setting.

Use twice the dth root of each occupied fraction as its duration (full interval duration two). The echo distance in c units is half its duration. Compare station/moving for duration and moving/echo for radar, each against √2 at 10%. They share the moving reading. A second disjoint clock is not implicitly supplied with radar. Feed the station duration and echo length to the sensor as *inputs* in every nonempty case (4/8). The earlier non-disjoint [ruler](ruler.log) is retained separately. The [thermal](masks.py) masks use 4|t|<x in shifted Rindler coordinates, transverse |y|<1/4, and near/far radii (2,6)/8 and (6,10)/8. For counts i,j set distant gaps to nearest integers to m j/i, m=100,150,199. For the shell of N=10⁷ binary units with J=199N/400 excitations take population log odds log[binom(N,J)/binom(N,J−k)] at gap k. Compare distant/local log odds against two within 10%, and largest/smallest ratio within 1%. This assumes the earlier shell mixing and exact population readings. Thermal sampling cost is omitted.

[Results](masks.log) use 10⁻⁷ lower ticks, 1 success, 0 failure and −1 missing. Forward duration passes 2/8, reverse 4/8, radar and both geometry gates 1/8 in each direction. Thermometers agree on 7/7 nonempty cases but only 2/7 meet the target. One history passes everything, d=2 and n=1024. On [1024 alternative seeds](allocation.log) that history passes all forward gates 104 times. These are finite sensitivity counts. With retrospective allocation, an [exact assignment checker](allocation.py) verifies successful equal-quarter assignments for six histories in both directions. The other two cannot pass regardless of assignment. In 4D even one echo requires ≥3 moving events, hence ≥8 station events. At 128 only three station candidates exist, and at 256 at most one moving candidate exists. All events are retained, including those outside their assigned mask. The oracle is an adversarial control.

**Matched rival.** A fundamental metric sampled at the same points and with the same masks, trial schedule, efficiencies, spectral and shell laws gives the identical joint record distribution. The dimension, reference interval, orientation, energy law and phase-space preparation are background inputs. With time scaled by α and length by β independently, transform m→m/α and c→βc/α, and scale the gate, pitch and common decay rate consistently. Both u and mL/c remain unchanged. Holding m fixed obstructs the first change and holding m,c fixed obstructs the second. [Z3](guards.log) checks these transformations. Relative readings do not determine the ontology of either time or length.

## Replay

Run bash replay.sh with the parent environment. The order-only shared.py and ruler.log interface is retained. Floating coordinates and seeded permutations are fixed synthetic inputs. Exact combinatorics and integerized mask tests are separate from mass and shell integrals enclosed by Arb. The first floor through the exact thermal ratio one was unresolved, now simplified algebraically. Equal rest probabilities cancel before evaluating Hellinger loss, avoiding an indeterminate interval square through zero. Initial 195-bit precision could not select the integer threshold, resolved at 520 bits. The Lean cast step uses the integer successor lemma. No failed history or extinct read was discarded.
