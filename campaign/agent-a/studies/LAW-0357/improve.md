# Does an ensemble metric derivative fix the signed wave?

[Local forecast](improveplan.md) · [Independent evaluator](improve.py) · [Scores](improve.log) · [Prior apparatus](../LAW-0356/physical.md)

**Conditional answer.** A specified off-flat action, measure and source prescription fix their derivative when it exists. The full flat probability law, including every measured mechanical and order observable in a prescribed metric, does not determine that extension. One signed oblique calibration fixes the coefficient of the previous improvement if its shape is stipulated. A second derivative term defeats the extrapolation. A compact improvement of this kind leaves the leading soft memory unchanged.

## Two extensions of the same flat experiment

Use the supplied (+−−−) convention with c=1. Represent the reference structure by material scalar fields giving a clock and three axis labels. From their gradients form an orthonormal frame $(U,E_i)$ wherever they are regular and the clock gradient timelike, projecting the three gradients into the rest space and taking the symmetric inverse square root of their spatial Gram matrix. This operation respects permutations and reflections of the cubic axes. Assume the prepared frame is constant in the flat working region. The clock and labels are included in the apparatus and are not reconstructed from anonymous counts.

Define the electric Weyl components $\mathcal E_i=C_{\alpha\mu\beta\nu}U^\alpha E_i^\mu U^\beta E_i^\nu$ and $D_v=v^\mu\nabla_\mu$ on scalars. Use material profile scalars
$$
Y_i=\frac{A L^2}{3}f(\tau) W_i(\mathbf X),\qquad
W_i=\frac{W(\mathbf X-hd\hat e_i)+W(\mathbf X+hd\hat e_i)}{2}.
$$
Here h is an offset ratio, d a fixed material standard, and the time and radial profiles are those of 0356. This apparatus describes a signed response relative to a common baseline. Add to the common action the scalar integral
$$
\delta S=-\int\!\sqrt{-g}\,d^4x\,\sum_i Y_i
\left[b_0-b_2d^2D_U^2-b_a d^2D_{E_i}^2+b_4d^4D_U^4\right]\mathcal E_i .
$$

The interaction is diffeomorphism invariant when the reference fields transform as fields. It is compatible with internal gauge symmetry for a neutral profile or a profile made from a gauge-invariant quantity, such as the real trace of a color loop. The additional terms do not prescribe a microscopic realization or a unique split of gauge stress and supporting stress. They represent possible nonminimal tidal couplings of the same apparatus. The derivatives are effective operators in a finite band. No positivity or stability assertion for a fundamental higher-derivative gravitational theory is made.

Everywhere on a fixed flat metric the electric Weyl tensor vanishes, for **every** matter history and order sample. The same holds on [conformally flat FLRW metrics](https://iopscience.iop.org/article/10.1088/1361-6382/acdb41), including de Sitter. In this last case vanishing also follows directly from constant curvature and trace removal. Any change in the material profiles alone, or in the metric along this family alone, still gives zero. All flat operations, even moving supports and varying return fluxes, therefore have identical matter laws at prescribed metric. The statement does not include a gravitational measurement of the backreaction, which is precisely a discriminator.

More explicitly, for a normalized sample law P and a regular action average, write the difference of derivatives as
$$
\delta_g\langle\delta S\rangle=
\langle\delta_g\delta S\rangle+\langle\delta S\,\delta_g\log P\rangle.
$$
The second term vanishes at the flat background. Even if gate boundaries move and an ordinary score is unavailable, the example works with a deterministic prescribed profile independent of the sprinkling. Alternatively let $Y_i$ include a bounded scalar order mark whose expectation is continuous under metric changes. The first-order change then uses the unperturbed mean of the mark times the curvature derivative, by the product rule. Flat Poisson laws and their complete fixed-geometry calibrations cannot constrain these coefficients. Counting changes of the null gate under a prescribed external wave measures the gate's susceptibility. It supplies no direct measurement of an extra material tidal interaction that does not enter the gate definition. If the candidate theory **defines** the entire matter action to be only a given function of the order, a metric curvature term of the form above is outside that restricted theory. This is a competing covariant completion, not a second derivative of the same fully specified action.

## Radiation and sign

At flat metric, derivatives of the volume element, frame and profiles in this added term multiply zero curvature. The surviving term is a conserved Hilbert improvement, by linearized diffeomorphism invariance since the linear curvature is invariant under a pure coordinate perturbation. A scalar Ricci coupling alone contracts to zero against a vacuum TT wave. Here the test wave obeys $R^{(1)}_{\mu\nu}=0$ so the linear Weyl and Riemann contractions coincide. Taking Riemann instead of Weyl at $b_0$ reproduces the local compact double derivative of 0356 exactly. The Weyl choice permits local Ricci differences while preserving the radiative TT projection. This calculation uses the signed coupling convention of 0356. The matter-frame derivatives, unlike a full d'Alembertian on the wave, need not vanish on the null cone.

For $q=\omega d$ let $n_i$ be the observation direction and $c_i=p_i^2-s_i^2$ the plus projection of the two transverse unit vectors. The effective coefficient per profile on shell is
$$
b_i(q)=b_0+b_2 q^2+b_a q^2 n_i^2+b_4 q^4 .
$$
In the earlier units $c=L=d=A=1$, dividing the Fourier amplitude by $2G A L^2/(c^5 r_{\rm obs}d)$ gives
$$
H(q,h)=-\frac{q^2}{3}\tilde f(q)\widehat W(q)
\sum_i c_i b_i(q)\cos(qh n_i).
$$
All three directions are checked with the earlier polarization convention. The body diagonal and axis stay null. In the oblique direction $(1,1,0)/\sqrt2$ the weights are $(1/2,1/2,-1)$. The two time and two spatial derivatives are checked independently by integrating differentiated profiles. Compact temporal support ensures no persistent strain step. For this cubic apparatus $\sum_i c_i=0$ makes the leading amplitude of order $q^4$ or smaller. This attack concerns the finite-frequency response, not the soft pole from escaping asymptotic matter.

## How much calibration buys a prediction?

Fix a signed reference, G, distance, wave timing, orientation and common gain. Read the difference from the common source. At $q=h=1$ the responses for $b_0=-1,0,1$ with other coefficients zero are −.0950689752, 0 and +.0950689752. An imposed tidal perturbation with the corresponding action or stress readout, or the outgoing wave itself, would distinguish this one-parameter family. Merely selecting a different homogeneous curvature cannot do so.

|Model|At q=1, h=1|At q=2, h=1|
|---|---:|---:|
|$b_0=1$|+.0950689752|+.8758752584|
|$b_0=1.5, b_2=-.5$|+.0950689752|−.4379376292|

Two independent frequencies suffice for these two continuous coefficients if the spatial law is fixed. For $(b_0,b_2,b_a)$ the two readings in the table plus $(q,h)=(1,.5)$ have rank three with raw matrix condition number 84.86. Exact calibration of the synthetic vector $(1,.125,-.25)$ predicts +.01022856739 at $(.5,1)$ and +.7676424554 at $(2,.5)$ within the stated tolerance. Adding $(q^2-1)(q^2-4)$ to the coefficient changes neither the training readings nor the second held-out reading, yet moves the first to **+.02934035407**. Each additional varied real coefficient costs two points at equal likelihood. A finite list of calibrated frequencies never fixes an unbounded polynomial family. A bounded derivative expansion, independent bandwidth bound or microscopic restriction is essential. No experimental likelihood or power follows from these noiseless rank tests.
