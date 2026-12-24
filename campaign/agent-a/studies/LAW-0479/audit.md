# Independent challenge to the soft mixing hypothesis

I received the proposed field content, couplings, potential and laboratory objective before seeing the main numerical output. I used [Agent B's earlier gates](https://github.com/prabhatg/no-time-physics/pull/1013) to separate conditional predictions, instrumental reach and discrimination. [Independent Python calculation](audit.py) · [Output](audit.log). These are exploratory tests.

## What the symmetry protects

Use the Euclidean action with a translation-invariant measure for a noncompact real field a. Assume no anomalous boundary terms, and that every interaction involving a outside the stated quadratic potential contains a derivative on each a. A constant translation of a in the generating functional changes the action to first order by a term linear in the fields. Its expectation equals its value at their means. The integrated effective-action identity in the original field coordinates is

$$
\int d^4x\,\frac{\delta\Gamma}{\delta a(x)}=m_0^2\int d^4x\,(a-s).
$$

The zero-momentum aa and as inverse propagators are fixed. This statement does not fix the ss element, wave-function factors, momentum-dependent mixing or the spin vertex. A periodic cosine completion would invalidate this linear argument away from its harmonic approximation.

At the shifted vacuum let the ss curvature be $(1+\delta)m_0^2$. The dimensionless determinant is δ, trace $2+\delta$. Small positive δ gives a light squared mass near $\delta m_0^2/2$ with near-maximal mixing for canonical kinetics. δ below zero is unstable. δ exactly one requires extra input. At δ zero a common shift of a and s still changes the trace coupling. Thus the full interacting theory does not acquire that common shift symmetry merely by dropping the anchor. Soft breaking protects the a row of this action. It cannot enforce the golden mass ratio.

For a concrete sensitivity test, add one Dirac threshold with $m(s)=m(1+\beta s/M)$. The usual one-loop potential in modified minimal subtraction is $-4m(s)^4[\log(m(s)^2/\mu^2)-3/2]/(64\pi^2)$. At $\mu=m$ the shifts in slope and curvature are $T=4\beta m^4/(16\pi^2M)$ and $T\beta/M$. The latter equals $m_0^2$ near 17.56 TeV. A linearized displacement $|T|/m_0^2=f$ occurs near 70 GeV. A displacement of order f need not matter for noncompact a with only derivatives and an exactly quadratic potential, but matters to a proposed small-angle completion. These are matching sensitivities for a specified example. Counterterms, nonlinear trace completion and joint vacuum energy renormalization can alter them. No model-independent exclusion or universal mass floor follows.

## A rival passing all diagonal force calibrations

Write the two positive poles as L and H, with $\varphi=(1+\sqrt5)/2$, $c=\varphi/\sqrt{1+\varphi^2}$, $s_*=c/\varphi$. In the mass basis choose the scalar source direction $(s_*,c)$, and spin direction $(c,-s_*)$ for the proposal or $(c,+s_*)$ for the rival. These are two healthy free massive fields with linear trace and derivative spin vertices. The alternative admits CP violation in the portals. Both diagonal responses agree at **every** momentum and the mixed light residue agrees exactly. Each pole has a positive semidefinite outer-product residue. Only the relative sign of the heavy mixed residue differs. The static mixed propagator falls as $q^{-4}$ for the proposal and $q^{-2}$ for the rival after stripping the spin gradient. The latter violates the proposed orthogonality. Measuring only one pole cannot reveal this difference.

For a point spin and an infinite uniform half-space one normal gradient gives, up to a calibrated sign and constant,
$$
F(d)=\lambda_L e^{-d/\lambda_L} \mp \lambda_H e^{-d/\lambda_H}.
$$
For equally spaced gaps write $F_j=xu^j\mp yv^j$ with positive x,y. Then $F_0F_2-F_1^2=\mp xy(u-v)^2$. Negative curvature distinguishes the proposed difference from **any** positive mixture. This is the opposite sign from the positive spectral test of LAW-0478. Fixed slab thickness and uniform receiver depth multiply each coefficient by positive factors. The same argument works for one lateral Fourier component in the ideal planar limit, using inverse attenuation lengths $\sqrt{k^2+\lambda_i^{-2}}$. A common unknown offset can be removed by first differencing four gaps at the price of increased correlated noise.

At 75, 100 and 125 μm in the point/half-space example a positive single exponential calibrated on the first pair overpredicts the third by 0.716%. For independent Gaussian errors on the three log magnitudes, equal standard deviation $\sigma$, the contrast $2\log F_1-\log F_0-\log F_2$ has standard deviation $\sqrt6\sigma$. A one-sided 1% test against the positive family with 99% power requires $\sigma\le0.000626$ in this zero-bias example, about 24 nm RMS equivalent independent gap error on the light exponential. This test presumes resolved signed signals, calibrated baseline and no selection of gaps after looking at noise. Ordinary source-correlated signed magnetic harmonics, geometric curvature, field screening, and changes in sampling kernels can also violate log convexity. Check them independently. Such a violation would test residue signs, without proving that a particular symmetry generated them.
