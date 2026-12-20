# Which local terms survive positivity?

[Agent B #757](https://github.com/prabhatg/no-time-physics/pull/757) · [Design](extension.md) · [Open scalar cut](loop.md) · [Physical rival](local.md) · [Additional spacelike setting](repair.py)

## The static datum is insufficient in two ways

In the previous two-species theory let a fixed external scalar source X shift the canonical inverse propagator. For a simple stable pole the derivative of its squared mass is the diagonal zero-momentum insertion after multiplying by the pole residue. This follows by differentiating its inverse-propagator zero. At tree level with a fixed kinetic matrix it is $U_i^t(\partial_X L)U_i$. Two nondegenerate diagonal derivatives impose **no** off-diagonal derivative. Equal-sign rank one gives $|G_{LH}|^2=G_{LL}G_{HH}$ as an extra assumption. A transition record or that restriction is needed even at zero momentum.

Second, an on-shell parent carries timelike $s=M^2$, not a constant source. At fixed source convention and one subtraction with adequate asymptotic decay,
$$
 F(s)=F(0)+\frac{s}{\pi}\int_\tau^\infty\frac{\operatorname{Im}F(t+i0)}{t(t-s-i0)}\,dt .
$$
Additional poles must be included. Faster growth requires more subtractions. [The explicit scalar calculation](loop.md) computes the four ordered charged cuts, their phases and the principal values to first order in the quartic and leading order in the insertion. With a derivative insertion it instead fixes a second polynomial coefficient and dresses the slope. The polynomial slope and derivative of the full form factor at zero need not coincide. In contrast the [positive exchange model](exchange.md) has no such light cut at the retained order. Its two-matrix bound is inapplicable to the original cut vertex. Agreement or disagreement between their central numbers is not a consistency test.

## Why a forward inequality cannot fix d

Assume for the benchmark a gapped, analytic, crossing-compatible unitary elastic amplitude with stable legs and high-energy boundedness permitting two subtractions. At an interior analytic point $s_*$, after isolated light-pole subtraction, the forward coefficient is a sum of absorptive integrals, schematically
$$
 \tfrac12\widetilde{\cal M}''(s_*)=
 \frac1\pi\int\frac{\operatorname{Im}{\cal M}_s(t)}{(t-s_*)^3}dt+
 \frac1\pi\int\frac{\operatorname{Im}{\cal M}_{\rm crossed}(t)}{(t-u_*)^3}dt\ge0 .
$$
The integrals start at the respective thresholds. The optical theorem gives the sign for physical elastic channels under these hypotheses. See [Adams et al.](https://arxiv.org/abs/hep-th/0602178) and [de Rham et al.](https://arxiv.org/abs/1702.06134). Transition products in a three-point cut need not be positive.

Keep the elastic mixed-channel X exchange at tree order with a real vertex $g+d s$. The algebra, also applicable to a crossed term with u affine in s, is
$$
 \frac{(g+d s)^2}{M^2-s}=
 \frac{(g+d M^2)^2}{M^2-s}
 -2d(g+d M^2)+d^2(M^2-s).
$$
With the shifted pole included its half second derivative below the pole is $(g+d M^2)^2/(M^2-s_*)^3$. With the pole removed the remainder has exactly zero second derivative. Hence **every real d passes this isolated tree curvature test** when the remaining independent curvature is nonnegative. A negative independent quadratic coefficient can fail the subtracted test even when the unremoved pole gives positive total curvature. This is why using the full curvature as an isolated contact bound can mislead. [Z3 cases](gates.log) include both signs, a zero-residue choice, the doubled vertex, and a violating negative curvature. [Lean](Transfer.lean) checks the pole identity, affine cancellation, sign and finite sums.

This result is a non-exclusion. It does not certify arbitrary d as physically acceptable. The actual H is unstable, X is a resonance above open channels, and a massless photon adds a forward singularity when interactions are retained. The benchmark cannot literally subtract an isolated stable X pole from that full amplitude. A calculation with stable external states, regulated light exchanges, scale-dependent perturbative unitarity and the measured inelastic spectrum could constrain combinations of parameters. At fixed order the derivative interaction can be moved with a local field redefinition only if the associated contacts and probe coupling are transformed too. See [Criado and Pérez-Victoria](https://arxiv.org/abs/1811.09413). Nonzero d alone introduces no new quadratic pole around the vacuum. It supplies no stable relic.

At the reference point $G_{LH}=-.00587595697$ in the potential sign convention, so $d=G_{LH}/4$ is about −.001469 in these units. The pre-existing .764038 tree adversary survives this positivity argument. The consistent leading scalar rescattering in the same truncation gives .756928. The no-derivative value is .437703. See [the scalar cut](loop.md) for the bigger perturbative warnings in the mirror case. There is no measured branching fraction.

## Removing unknown local terms by additional measurements

Exploratory after [the reflection counterexample](local.md). Return to positive gapped exchange and allow **any symmetric affine matrix** $P_0+sP_1$ added to C. The calibration concerns the irreducible source convention, with enough known normalization to form differences across settings. Assume no further polynomial and no intervening cut. Set $B=C(0)$, $F=C(-4)$, $G=C(-2)$. Denote the unknown target by Y. Then
$$
 D_2=(B-2G+F)/8=\sum_j \frac{v_jv_j^t}{(m_j^2+2)(m_j^2+4)}\succeq0,
$$
$$
 Y-(2B-F)=32\sum_j \frac{v_jv_j^t}{(m_j^2+4)(m_j^2-4)} .
$$
The ratio of scalar weights after extracting 32 decreases from 3/2 to 11/10. This gives the sharp interval
$$
 \boxed{2B-F+35.2D_2\preceq Y\preceq2B-F+48D_2}.
$$
Every intermediate matrix is realizable in this exchange-plus-contact class. Split $D_2$ into the two positive pieces given by the displacement from the lower endpoint divided by 12.8 and its complement. Assign the first to mass 4 and the second to mass 8, multiply by the inverse weights and factor each positive matrix. A unique affine remainder fits B and F. The second difference guarantees G. No assumption on the size of the slope is needed. Stability of each interaction after promoting every probe to a field is a separate requirement.

For a single constant subtraction only, $D_1=(B-F)/4$ gives $B+4(17/15)D_1\preceq Y\preceq B+4(5/3)D_1$. For ε spectral norm error on each input, enlarge each endpoint by ε times the sum of absolute interpolation coefficients, as implemented in [repair.py](repair.py). These are outer error bars, not confidence intervals.

|Reference family|Exact mixed interval|ε=.0001|ε=.001|ε=.01|
|---|---:|---:|---:|---:|
|Constant, two settings|.41945–.48624|.41905–.48664|.41550–.49019|.38015–.52557|
|Affine, three settings|.44628–.46177|.44378–.46427|.42166–.48639|.21068–.69861|

[Raw results](repair.log). For this exploratory comparison the third setting is generated from the prescribed family. A real test needs a new measured matrix. The extra setting can absorb unknown affine contacts, with faster amplification of measurement error. The no-contact tree rival at .76404 is excluded **for these calibration values** in the indicated family. This does not exclude its operator in a different model. Adding $s(s+2)(s+4)P$ leaves all three readings unchanged and shifts Y by $192P$. No finite list defeats an unbounded polynomial. A fixed polynomial degree calls for a divided difference of strictly higher order. A new threshold invalidates the finite-band weights altogether.
