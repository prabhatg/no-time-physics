# How much can gravity remember?

A parallel pencil of freely falling test particles or minimally coupled geometric rays surveys the pulse. A photon pencil subject to the very nonlinear response being tested would be a circular calibration. Use the [wave coordinate](wave.md) $\xi=u/L$. Normalize separation to its entry value, $X(0)=1,\ X'(0)=0$. Define

$$X''=-kX,\qquad p=-X',\qquad K=\int k\,d\xi,\qquad k\ge0.$$

Measure the final width ratio $\mu$ and scaled angular convergence p in a transported frame. In flat outgoing space the transverse slope is a momentum ratio. For entry radius R the reading is $p=-(L/R)\,dx_\perp/du$. L is a calibrated length unit and the frame fixes the null normalization. There is no need for elapsed-time data or launch timestamps. The product of carrier frequency and integrated focusing transforms consistently under null coordinate rescaling. R, reference alignment, an independently measured transverse separation and an end-of-pulse flag are physical inputs.

## Guaranteed bracket

Before the first conjugate point, $dp=kX\,d\xi\ge0$. Hence $\mu\le X\le1$ and

$$p\le K\le p/\mu.$$

A downstream screen in free flight leaves p unchanged and decreases the width, so the upper bound remains conservative while X stays positive. A positive exit alone does not exclude earlier refocusing. A uniform pulse with $g=2\pi$ on a unit interval returns to $(1,0)$ after crossing zero. Supply a no-caustic certificate. One sufficient condition for support length U is $UK<1$, from the integral equation $X=1-\int_0^\xi(\xi-s)k(s)X(s)ds$ up to the putative first zero. The locked slab set obeys this uniformly. At the resolution in the [protocol](protocol.md), replace p by its lower and upper endpoints and $\mu$ by its lower endpoint in the denominator.

## An exact obstruction, even with every exit direction

For unit drift D with rows $(1,1),(0,1)$ and a thin focusing element L(q) with rows $(1,0),(-q,1)$, use four elements separated by three drifts. The strengths are integrated nonnegative focusing, interpreted as limits of narrow pulses.

| Input train | First drift width | Total K | Preferred port at zero readout error |
|---|---:|---:|---|
| $(0,1/4,0,1/10)$ | 1 | $7/20$ | low |
| $(4/75,1/8,2/15,1/20)$ | $71/75$ | $217/600$ | high |

Both have the same entire transfer matrix, with rows $(1/2,5/2),(-3/10,1/2)$. Both keep the collimated width positive. Any prepared entrance slope, linear survey or common downstream drift sees the same map. The totals straddle $71/200$. Thus no deterministic function of that map always identifies the noiseless preferred port. A randomized classifier of those two equally likely labels has accuracy one half. The physical fringe differences are small and within the allowed phase uncertainty. The observer abstains on their common record. These are not claims of two distinguishable single shots.

## Smooth proof

There is no dependence on singular lenses. Start with a smooth squared pulse k of compact support with X positive and an interior rising segment. Set $q=X^{-2}$. The independent solution $X\int_0^\xi q\,ds$ and X form the fundamental pair. For a smooth nonnegative nonzero bump G strictly inside the rising segment put

$$q_\epsilon=q+\epsilon G',\qquad X_\epsilon=q_\epsilon^{-1/2},\qquad
k_\epsilon=-X_\epsilon''/X_\epsilon.$$

All endpoint jets and the integral of q are unchanged. Thus the full two-dimensional transfer is unchanged. Positivity of q and k on the perturbation support persists for small enough $\epsilon$. The square root can be chosen smooth there and the old field retained outside. Yet

$$K_\epsilon=\left[\frac{q_\epsilon'}{2q_\epsilon}\right]_{\rm in}^{\rm out}
-\frac14\int (q_\epsilon'/q_\epsilon)^2 d\xi,\qquad
\frac{dK_\epsilon}{d\epsilon}\bigg|_0
=\int(kX^2+X'^2)G'\,d\xi=-\int k'X^2G\,d\xi<0.$$

The last equality uses the Jacobi equation. This works inside any unsurveyed rising interval. Even a finite set of internal samples need not recover exact K.

[Independent numerical example](memory.py) uses $X=1-\xi^3/8$ and $G=[\xi(1-\xi)]^6$ over the unit interval. It is a finite-interval example, with piecewise smooth continuation. At $\epsilon=-2,0,2$, the respective integrals are 0.395463111, 0.395362597 and 0.395204004. Direct integration returns a common matrix within $7\times10^{-14}$. Positivity over the interval follows from exact positive Bernstein coefficients of $q_\epsilon X^2$ and $(2q_\epsilon q_\epsilon''-3q_\epsilon'^2)X^6/\xi$. [Certificates](memory.log).

## A constructive spatial replacement

Record p at successive crossings of engraved **inverse-width** thresholds $W_i=1/X_i$ and at exit. This requires an internal angular sensor as well as a ruler. No spacing between readings is supplied to the estimator. Since $K=\int W\,dp$,

$$\sum_i W_{i-1}\Delta p_i\le K\le\sum_i W_i\Delta p_i,\qquad
\mathrm{width}\le p_{\rm out}\max_i\Delta W_i.$$

At 256 equal bins in the finite example the bound has width 0.00020927. [Refinement table](memory.csv) · [finite partition proof](Memory.lean). With exact thresholds and absolute slope uncertainty ε, summation by parts bounds the error of each endpoint by $2W_{\rm out}\epsilon$ for known zero entry slope. Width and alignment errors, missed tags and response latency must be added separately. Increased precision trades for additional irreversible records unless memory is reversibly recycled. The sharper instrument is exploratory. The primary forecast uses one exit survey.
