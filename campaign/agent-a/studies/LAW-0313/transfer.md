# Separating the source of tension from the source of screening

[Initial protocol](forecast.md) · [Topology and rival](challenges.md) · [Fusion program](spectrum.py) · [Enclosures](spectrum.log) · [Single vector](vector.log)

## A common law with an explicit cost

On a finite order give each cover an SU(3) link with Haar prior. The site field is a full SU(3) frame g. Couple neighbors by $K_b(g_i^{-1}U_{ij}g_j)$, with the reverse link the inverse. Here $K_s=\sum_x d_x e^{-s c_x}\chi_x$ is the group heat kernel. For Dynkin label x=(p,q),

$$d_x=(p+1)(q+1)(p+q+2)/2,\quad c_x=(p^2+pq+q^2+3p+3q)/4.$$

On each elementary four-cover diamond add an independent copy of the frame on each of its four corners and the same type of interaction along its boundary with parameter a/4. Haar convolution around the loop gives precisely $K_a(U_\square)$. This follows from Schur orthogonality, with no choice of starting corner. Independent matter copies per face are equivalent to specifying a bare heat action. Removing them leaves independent links in unitary gauge, and simple loops have only perimeter attenuation $e^{-b c_r P}$. The original site field screens flux. The private corner fields supply the tension. A small gauge-invariant face charge is sensitive to both, unlike an adjoint-only link action. Heat weights are positive and the same sampled links serve all observables.

The exact test uses a product of chains with one diamond per unit cell, open space of W bonds and a transfer trace along the other coordinate. A time cylinder is a trace boundary condition on the Euclidean statistical model. Identifying a causal future with its past would destroy the partial order. We make no such identification in the physical order. Exchanging the two axes of the entire laboratory gives the same law. A causal proper-time experiment needs a further [tilted check](counts.md).

## Static spectrum and proof scope

Trace the transfer through T layers with one external color representation r at a site, or r and its dual R bonds apart. These insertions are Polyakov lines, with frame dressing available. Divide by the vacuum trace and optionally normalize characters by dimension once. The negative large-T logarithm per layer is the ground energy relative to vacuum. In particular a single external charge measures the energy of its screening cloud independently of the pair. This is a sector trace. An undressed rectangular Wilson source can have poor or vanishing overlap with the lowest state. At zero spatial matter hopping it can select just the unscreened string.

**Analytical diagonalization.** Fix the site frames to identity. Temporarily omit the spatial frame weights. Peter–Weyl labels x on each spatial bond diagonalize the heat convolution. Time links act by the left and right regular actions on different endpoints and on the external color indices. Those actions commute with the heat multipliers and with actions at other sites. Integration against the temporal frame kernel is scalar $e^{-b c_y}$ on each irreducible summand y of

$$x_\mathrm{left}\otimes\bar x_\mathrm{right}\otimes r_\mathrm{site}.$$

Thus the diagonal cost is $a\sum c_x+b\sum c_y$. Gauss matching is implemented by the site projections including matter. The two indices of each bond live in separate factors, so the minimizing site choices can be realized simultaneously. This gives a positive trace-class operator D on finite width, by exponential representation suppression. In the vacuum the minimum is zero.

With spatial matter retained put $H=\prod K_b(U_\mathrm{spatial})$ acting by multiplication. If $|K_b-1|\le\delta<1$, the actual transfer $H^{1/2} D H^{1/2}$ has the same nonzero spectrum as $D^{1/2}H D^{1/2}$, between $(1-\delta)^W D$ and $(1+\delta)^W D$ in quadratic form order. Subtraction of the vacuum therefore costs at most

$$\epsilon_W=W\log((1+\delta)/(1-\delta))$$

in log units on **each** reported energy. The perturbation need not commute with D. For s=p+q≥3, $d\le(s+2)^3/8$, $4c\ge3s^2/4+3s$. Summing dimensions squared times heat coefficients at b≥4 log 3 bounds the remainder by 10/9 times the s=3 envelope, since the successive ratio is decreasing and below .1 (Arb). The low levels contribute $18e^{-b}+64e^{-9b/4}+72e^{-5b/2}$. At $a=4\log3,\ b=3a$, $\delta<3.388\,10^{-5}$ and $\epsilon_{24}/a<.0003700$. This bound is finite-width. At b=a the error is as large as .1051 W in units a, so no sharp crossover is certified there.

## Why three branches suffice

Let $B=b/a$. Write the diagonal energies in units of a. For these three charges and W≥1,

$$M_r^0=\min(Bc_r,2B+1),\qquad V_r^0=\min(c_rR,R+2B,2M_r^0).$$

* For one charge and open boundaries, if all sites are singlets the flux cannot end. One nontrivial site must carry the external representation or its dual, by propagation from vacuum on either side. Two or more cost at least 2B and require at least one live bond. Direct screening attains the first cost. For 6 and 8 a one-bond cloud attains the second by $6\otimes\bar3\supset3$ and $8\otimes\bar3\supset\bar3$.
* A trivial bond between charges separates two single-charge problems. Otherwise every interior bond costs at least one. If the transported label ever differs from r, cutting there requires at least one nonsinglet site on each side. Otherwise propagation from each vacuum boundary would fix the cut label. This gives R+2B. If the transported label is r everywhere the direct cost is at least $c_rR$. Uniform flux and the same tensor inclusions attain the two connected branches. For 3 the middle branch is redundant. When two one-bond clouds are cheapest they fit separately for the tested widths. For R≤2 the connected cost or direct zero-bond screening suffices.
* [Lean](Flux.lean) proves the lower envelope for arbitrary lists between endpoint labels, symmetric transition costs ≥b on changes, nonnegative costs and live bonds costing ≥1. It handles a cut through vacuum, a change and a uniform path by induction. The representation reduction, extensions to exterior margins, attainable states, heat bounds and trace argument are analytical. No continuum spectral theorem is claimed as a Lean result.

The independent dynamic program recursively generates tensor multiplicities by fundamental tensoring and subtraction. It checks dimensions, minimizes over labels p+q≤4 at all widths, and repeats selected cases at cutoff 6. It uses R=1…20 with zero and two margins and a width-24 displaced pair, B=1,3,5. The all-label lower bound above removes the cutoff from the stated open-chain formula. Selected diagonal results at B=3 follow.

| r | Single | Initial slope | Transition to unit slope | Full plateau | Intersection with plateau |
|---|---:|---:|---:|---:|---:|
| 3 | 3 | 1 | already 1 | 6 | 6 |
| 8 | 6.75 | 2.25 | 4.8 | 13.5 | 7.5 |
| 6 | 7 | 2.5 | 4 | 14 | 8 |

Intersections are continuous interpolations of diagonal branches in bond counts. The experiment resolves integer separations. Mixing need not leave a kink. To compare V to twice an independently measured M add the V error and twice the M error. At B=5 both composite clouds cost 11. On a spatial ring N=2R another state can cost N. If any trivial bond exists one can cut to an open line. Otherwise all N bonds cost at least one. The winding state uses 3 and its dual on opposite arcs for 6, or 3 on both for 8. The numerical ring checks find the lower of N and the open prediction for R=2…10. Changing topology can mimic early screening.

**Physical reviewer's rival.** Replace the frame kernel by $1+3e^{-b}(\chi_3+\bar\chi_3)+e^{-2b}[8\chi_8+6(\chi_6+\bar\chi_6)]$. All other Fourier coefficients vanish. At B=3 it is positive, with δ bounded by $18e^{-b}+136e^{-2b}$. The same triplet and short slopes coexist with composite masses 6 and full crossings at 6. Thus a calibrated fundamental measurement cannot determine the higher offsets. The changed representation law is an independent assumption.

## Does the original unit vector suffice?

[Follow-up forecast](vector-plan.md) · [Arb code](vector.py). Keep the true 312 vector on every site and combine one independent thin center event per indexed face with the heat action. Convolution adds $\sigma=-\log(1-3f/2)$ only to nonzero-triality bond costs, so $s_r=a c_r+\sigma\,1_{p-q\not\equiv0\bmod3}$. Fixing the vector to the first axis leaves SU(2). The temporal kernel proportional to $\exp(\kappa\mathrm{Re}\,U_{11})$ is invariant on both sides by this stabilizer. On (p,q) its Fourier transform has one nonzero eigenvalue $I_{p+q+2}/I_2$. Indeed functions on SU(3)/SU(2) are functions on the five-sphere. Harmonic polynomials of bidegree (p,q) have traces removed, dimension $d_{p,q}$ and one highest-weight vector, giving each type once. The isotropic sphere convolution acts by the Bessel ratio at degree p+q (equivalently integrate the Gegenbauer expansion). Thus projection to the invariant direction does not raise the minimum within a retained type.

Set $m_l=-\log(I_{l+2}/I_2)$. These increase at the tested κ by the Bessel series bound $I_{\nu+1}/I_\nu\le\kappa/[2(\nu+1)]$ for ν≥2. The previous argument applies with $M_r^0=\min(m_{p+q},2m_1+s_3)$ and $V_r^0=\min(s_rR,s_3R+2m_1,2M_r^0)$. Spatial factors lie between $e^{-\kappa W}$ and $e^{\kappa W}$ before a normalization that cancels. Error ≤2κW. The code independently contracts labels through degree three and checks these bounds' centers.

At $f=.1,\ \kappa=6\cdot3^{-12}$, the single masses are 13.18334746 and 26.65437700 for both composites. The independent energy errors are below .000542 at W≤24. Initial slope ratios are 2.169756 and 2.446504. Intersections with full screening are **5.7860, 5.9123, 5.9123** bonds. With no vortices they move to **6.0000, 6.1309, 6.1309**. The heat term supplies roughly 96% of the fundamental slope. At the original κ=4 the error bound reaches 192 log units. That case is unresolved by this method. The deliberately tiny κ nearly matches the earlier fundamental mass. It is a calibration, not a prediction. This model demonstrates a sufficient finite-grid gauge action, without deriving one from the order or from isolated vortices.
