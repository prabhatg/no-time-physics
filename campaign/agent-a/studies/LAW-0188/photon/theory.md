# Retarded scattering on cover contours

[Protocols](design.md) · [Exploratory extension](screen.md) · [Scores](score.log)

## The field and the ports

Keep the original finite order fixed throughout each experiment. Let G be the oriented edge gradient on covers and C the signed contour matrix. Each row is the two covers through one intermediate point minus the two through the other, with common initial and final vertices x and y. Thus CG=0. For an edge i→j the link is exp(iθ_ij), with θ from [shared.py](../shared.py). Its phase changes by g_j−g_i under a gauge transformation. Wilson phases Φ=Cθ are invariant modulo 2π.

Drive with a real conserved pulse J=Cᵀu. Read a closed contour v through vᵀCY, where Y is a real tangent increment on the same links. Specifically perturb the original link by exp(iεY_e). Differentiating the phase of its closed product at ε=0 gives CY. This is an edge admittance experiment. It proposes a **work law** JᵀY and defines the tangent increment dynamically. It does not derive this pairing from the stress tensor or equate the increment with a time derivative measured by a physical clock. A pure gradient in Y drops out. Since GᵀJ=0 the drive has no endpoints, including at the corners of the diamond. The Ward identities tested here are exact finite-incidence identities for external conserved probes.

Use unit edge impedance and write a=J+b for the outgoing amplitude and b=Ka for the returning amplitude. Put Y=a+b. Thus

$$
Y=(I+K)(I-K)^{-1}J,\qquad K=B^\top T B .
$$

Here B reads one loop degree of freedom per contour in the order-only model, or a vector per contour in the lab model. Bᵀ is its reciprocal emission. T sends the resulting amplitudes strictly from a closed contour to a later opening contour. In particular T_{βα} can be nonzero only if y_α≺x_β. All degrees and static couplings are precomputed on the given order.

For each contour ℓ let m_ℓ be the largest number of contours meeting any one of its four edges. For the order-only model define

$$
(Ba)_\ell=\frac{\sin\Phi_\ell}{2\sqrt{m_\ell}}(Ca)_\ell .
$$

The numerator linearizes 1−Re W for the Wilson product W. Reversing a row of C changes both signs, leaving the port unchanged. Its serious drawback is immediate. At W=1 there is no linear delayed response. The probe of orientation vanishes in vacuum.

The lab model replaces sin Φ with cos Φ times the **unit spatial area vector** of the oriented contour, obtained by summing half the spatial endpoint cross products with the contour signs. This linearizes Im W with an additional direction. Zero areas give zero. A bridge y_α→x_β carries the spatial projector I−nnᵀ with n along its spatial displacement. The order-only model instead carries the number one. In one spatial dimension the transverse subspace is zero. The lab model sets its delayed amplitude to zero there. The transverse projection and the lab's spatial structure are explicit inputs. The projection acts on the internal bridge channel. It does not imply an on-shell transverse photon propagator.

## Causality, normalization and ledger

For every eligible bridge multiply that projector or scalar by

$$
1/\sqrt{f_\alpha h_\beta},
$$

where f counts reachable later contours and h counts eligible earlier ones. Empty rows and columns send nothing. This sends each emitter into equal normalized outputs, applies contractions, then collects the normalized equal combination at each destination. The normalization has no velocity calibration.

Every nonzero entry K_{e'e} requires the end of e to precede the beginning of e′ strictly. The same holds for positive powers of K. K is nilpotent, and the inverse in the response is a finite sum. No spacelike or backward impulse occurs, and the only instantaneous term is I. There is no repeated-time evolution for which this alone would prove a spectral pole or stability as the order grows. The normalization uses future fan counts. Causality here concerns drive changes on a fixed, prewired order. It does not hold as a claim of autonomous wiring using only revealed ancestors.

The norm bound uses

$$
\|Ba\|^2\le\sum_\ell m_\ell^{-1}\sum_{e\in\ell}|a_e|^2\le\|a\|^2.
$$

The first step is the four-term Cauchy inequality. The second holds because every m_ℓ in the sum for edge e dominates its multiplicity. T is a contraction by the normalized split and collection described above. Therefore

$$
J^\top Y=\|a\|^2-\|Ka\|^2\ge0.
$$

Missing energy at any contraction L is the squared norm in an auxiliary port with amplitude (I−LᵀL)^(1/2) times its input. Appending that port defines an isometry. It accounts for the irreversible-looking loss without claiming a recovered thermal state. The code separately balances the terms at input, bridge averaging, projection, bridge collection and emission. To avoid enumerating millions of repeated paths, it groups identical endpoint pairs y,x. The normalized intermediate amplitude is the unnormalized summed source at y times √(number opening at x / number closing at y). This is the projection onto the constant combinations within that bundle of paths. The first ledger implementation omitted this multiplicity in the *intermediate norm*. A negative stage loss exposed the omission. The corrected ledger uses the normalized bundle while keeping the same total transfer.

Because BG=0 and GᵀBᵀ=0, the delayed part annihilates gradients on both sides and GᵀY=0 for the conserved drive. A gradient added to the formal drive passes only through the contact as a gradient, which the readout kills. The tests use unit edge norm for a single diamond pulse J=C_αᵀ/2. Its own delayed readout vanishes since no strict bridge can fit between its two successive covers. Its contact work is exactly one.

The contact cannot simply be dropped. For any strictly separated pair of unit contour pulses with nonzero delayed transfer m, the contact-free work on their span has symmetric matrix with zero diagonal and off-diagonal m/2. Its determinant is −m²/4. An appropriate relative sign extracts work. This finite version of the [earlier adverse work test](../../LAW-0187/control/direct.md) also explains why providing an impedance is a substantive change of model. The construction establishes passivity for this chosen work law. It does not repair the earlier direct-link kernel.

## An invariant transverse construction

The [additional model](screen.py) retains B=(cos Φ) C/(2√m) row by row, using a scalar **oriented** amplitude. Let u and v be the outer future displacements of source and receiver contours. Let a and b now denote the respective signed differences of intermediate positions. For one eligible pair let T₀ be the proper time from the source opening to the receiver closing. Use signature (+,−,…,−). Multiply the normalized bridge by

$$
S=\frac{\det\big([u,v,a]^\top\eta[u,v,b]\big)}{8T_0^6}.
$$

Row reversal changes the corresponding middle difference as well as the sign of the contour. These signs cancel in K. If u and v are independent, the Schur complement gives the numerator as

$$
(u^2v^2-(u\cdot v)^2)\,a_\perp\cdot b_\perp ,
$$

where ⊥ projects off the timelike plane of u,v. Its orthogonal complement is a spacelike screen of dimension two in 3+1 and zero in 1+1. For parallel u,v the determinant is zero. There is no choice of rest lab. The screen depends on the two contours and need not coincide with the plane transverse to a particular null momentum.

In the total-span rest frame each event lies in the closed diamond between the two outer endpoints. Every displacement used above has Euclidean norm at most √2 T₀ because its time difference and spatial distance are each at most T₀. The determinant is the pairing of two exterior three-products under the induced metric. Sign reversal of spatial components preserves Euclidean norm. Hadamard's inequality for each product therefore gives |S|≤1.

Every dot product needed in the determinant can be computed by polarizing squared proper times,

$$
(q-p)\cdot(s-r)=\tfrac12[D(p,s)+D(q,r)-D(p,r)-D(q,s)].
$$

Only **comparable** pairs occur apart from coincident points. No self-dot of either middle difference appears. Cross-contour pairs are strictly ordered and each middle is comparable to its own two endpoints. This permits a count-only approximation D=(1+strict interval count)^(2/d) on comparable pairs, with D(p,p)=0. A common volume factor cancels. The one-count offset avoids a zero duration for every cover. It and d are inputs. Clamp the approximate S to [−1,1] for passivity. No clipping was required in the actual tests. This reconstruction loses the exact rank identity. In particular the measured 1+1 leakage is a finite-count failure. It does not prove nonconvergence under a new scaling law.

## Which physical null was tested?

A closed contour defines a conserved distributional spacetime current along the straight segments of its embedded edges. Every point of the earlier contour lies in the causal past of its closing vertex, and every point of the later contour lies in the future of its opening vertex. If the bridge is strict, all cross pairs are timelike with a finite gap almost surely. In flat 3+1 vacuum the retarded wave kernel δ(t−r)/(4πr) and its derivatives have support only on the light cone. The kernel follows by taking the spatial transform, which gives sin(kt)/k and the unit impulse slope. The longitudinal gauge term drops out between conserved currents. Thus sufficiently narrow smoothings of these separated contour probes have zero retarded Maxwell pairing, including for a linear Maxwell perturbation about a constant background. A nonzero delayed signal here is a test of **timelike tails**. It satisfies the causal upper bound but fails the exact free-field null. Interactions, a different dimension or a finite-resolution approximation can have tails. These results do not exclude a continuum limit.

In 1+1 vacuum, Ampère and Gauss determine the sole electric component from the current up to a global constant. A compact oriented contour has current given by the dual gradient of its signed interior indicator. With zero prior field the corresponding electric change is confined to that interior. There is no independent transverse wave. A delayed response at a later disjoint contour is therefore a negative control. For the count screen the 1+1 test is on individual bridge coefficients only.

## What can improve with density?

A sharper bound applies to the exact screen. In the rest frame of the entire span T₀ let the two contour durations be s,t. Both the endpoint and middle differences within the first contour have Euclidean norms at most √2 s. For the middle difference this follows by bounding the spatial separation by the sum of distances to the lower tip and independently by the sum to the upper tip, then taking their smaller bound. The second contour gives √2 t. Thus

$$
|S|\le (st/T_0^2)^3\le 1/64
$$

since s+t≤T₀. The bridge contraction then gives ‖K‖≤1/64 and the full admittance differs from I in operator norm by at most 2/63, independent of order size. This is a consequence of this particular normalization. It supplies no physical residue.

One can prove absolute consistency of the substituted screen at spans bounded away from zero. Condition on any two sampled endpoints i≺j. The strict count is binomial with n−2 trials and success probability p=(τ/2)^d by causal convexity and volume scaling. A bounded Bernoulli variable has centered log moment generating function at most s²/8 because its tilted variance is at most 1/4. The exponential Markov bound therefore gives probability at most 2 exp(−2(n−2)ε²) for an error exceeding ε in the sample fraction. A union bound over at most n² endpoint pairs controls even pairs selected later by the cover criterion. The offset in (count+1)/n costs O(1/n). Raising to 2/d gives maximum absolute squared-duration error O_P((log n/n)^(1/d)) in units of the outer duration. On T₀ bounded below, the determinant and denominator are uniformly Lipschitz in these entries, giving the same absolute rate for S. On the subnetwork that retains only such bridges, with identical fan weights on the two sides, the difference of the contractions is bounded by the maximum coefficient error. The resolvent identity and the exact norm gap give convergence in probability of the two admittances there.

This does **not** control the full network on vanishing spans, the error relative to a tiny screen, the long-wavelength pole or propagation at any measured speed. A poor finite cosine is compatible with absolute consistency on the restricted set.
