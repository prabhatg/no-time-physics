# Can a visible observer separate dark dust from altered gravity?

[Protocol](plan.md) · [Exploratory continuous test](band.md) · [Exact checks](sky.py) · [Results](sky.log) · [Parent action](../../LAW-0230/gravity.md) · [Parent transport](../../LAW-0230/transport/README.md) · [Agent B #496](https://github.com/prabhatg/no-time-physics/pull/496)

**Independent theoretical challenge.** A split metric can change the response to an existing dark population. Neither a universal translation charge nor a short-time onset fixes its abundance. There is a way to cancel the uncertain massive corrections in one conditional reading. It costs two independently calibrated instruments and breaks if the trace coupling changes.

## A static consistency relation

Use the parent's linear, unscreened, fixed flat-background limit with conserved pressureless sources. Work at the same spatial Fourier mode q=|k|² in μ² units. Let V,H be signed perturbations of visible and hidden rest density on L,R. Put a light ray and slow tracers on L. Normalize lensing L and slow dynamics D so a massless Einstein field alone would give V+H in each. For example take the static potential inferred from geodesic acceleration and the half-sum of potentials inferred from lensing, removing their common −4πG/q. Use the same deprojected density mode for each. This assumes the spatial geometry, velocity response, density window, source distances and gains. A projected shear map by itself is insufficient.

Let u=1+Aq/(q+s)+Bq/(q+t), v=st/[(q+s)(q+t)], with squared masses s,t and A=t/(t−s), B=s/(t−s). The light probe has vanishing trace. In exchange between slow sources the massive spin-two projector instead gives (1−1/3)/(1−1/2)=4/3. Thus

    L = uV + vH
    D = [(4u−1)V + (4v−1)H]/3
    T = 4L−3D = V+H
    f = H/T = (u−L/T)/(u−v).

The total identity extends to any number of such massive exchanges with universal massless residue. Extra scalar stress, pressure, anisotropic stress, lens or velocity bias and nonlinear screening can invalidate it. For example, replacing 4/3 by 1 makes D=L and removes the inversion. With V and H both on L the total still works but L=uT, independent of decomposition. Split assignment has determinant (v−u)/3, nonzero for q>0. At q=0 only total is recoverable by continuation. At q=1 a relative gain .9764714 on D allows V=1.0959484,H=0 to mimic V=H=1 in both channels. Z3 checks uniqueness at calibrated q=1 and three degeneracies, with rational substitution of all witnesses.

**Error test.** Adopt V=1,H=5.4 as a ratio of small aligned perturbations. This ratio is an input. Take independent admissible multiplicative errors ±1% on each channel. With l=L/T, positive D, relative total error is bounded sharply by e=(8l−1)/100. For e<1, the worst relative fraction error is l(e−.01)/[(1−e)(u−v)f]. This follows by varying L/D to its two extremes. The lower lens and higher slow reading gives the smaller reconstructed total and the larger deviation. For e≥1 the naive fraction estimator can diverge. Physical priors or clipping would change this estimator.

None of six frozen q samples passed both 10% relative gates. **The inferred absence of any good band would be wrong.** In a follow-up, rational polynomial root isolation gives a simultaneous window .122596638 < q < .314370972 (rounded endpoints, for the fixed decimal poles). At q=.2 the worst errors are 8.924% and 7.405%. As q→0 the two channels coalesce. At large q the total depends on subtraction. These are synthetic conditioning bounds with calibrated poles and no shot noise. Physical access to that band is unknown.

## Onset, coherence and conversion

In a distinct ensemble let V and H be independent centered perturbations, with rms ratio h. The squared coherence of the lensing mode with the visible density is

    C = |⟨V* L⟩|² / [⟨|V|²⟩ ⟨|L|²⟩] = u²/(u²+h²v²).

This differs from both coherent work contrast and the vacuum source correlator. For h=5.4 the prediction is .038994 at q=.01, .788364 at 1 and .998773 at 10. For H=hV with the same marginal power it is exactly 1, as it is with no hidden population for a noiseless linear lens. Multiplicative gains cancel in C while additive noise changes it.

The same link moments control two limits. At fixed spatial k the retarded tensor impulse between leaves starts with st τ⁵/120 versus τ/p locally. In the static light kernel v starts at st/q² for large q, while u→1/p. Hence the independent deficit behaves as h²(pst)²/q⁴. The exponent four of the cross/local onset ratio is also the high-q deficit exponent in **squared** wave number, under constant h and the stated probe couplings. This is a common propagator identity, without an assertion that a finite-distance echo or evolving galaxy has this slope. A varying spectrum, correlated source, extra pole or inaccessible ultraviolet regime spoils the inference.

The [parent hidden conversion](../../LAW-0230/transport/README.md) substitutes −4d dust, +d vacuum and +3d isotropic radiation at fixed total stress. If all three changes occur on R, **every site's initial stress is preserved**. The tuned local compensation can keep it so, and no purely gravitational echo of the same stress history can reveal that decomposition. If dust is removed from L while the other two increments occur on R, only the sum is preserved at launch. The new stress on R then has zero net pressure. The instantaneous static dust comparison would shift L by 4d(v−u), D by 16d(v−u)/3 for a spatial Fourier component d, leaving 4L−3D unchanged. This is a comparison of prepared sources. Moving energy between sites needs a physical transfer law, unavailable in this isolated-matter setup. A homogeneous conversion has no such finite-q component.

In the parent's prescribed common expansion with no further exchange, the density difference at a=2 is 11d/16 or +.872049% of reference. The corresponding +.435078% in Hubble rate uses a single flat Friedmann law and no other components. The tree's independent gravitational equations and dynamical lapses have yet to be solved for this history. The dust estimator does not apply to the later radiation and vacuum. Neither the fitted tensor poles nor the onset exponent changes by .872% as a deduction of this calculation.

## Observational boundaries

* [Planck VI](https://arxiv.org/abs/1807.06209), Table 2, base ΛCDM TT,TE,EE+lowE+lensing, gives cold and baryon physical densities .1200±.0012 and .02237±.00015. The central ratio 5.364 is a model-dependent abundance. The tree supplies no production process or initial power spectra. A ratio uncertainty would require their covariance.
* [Planck I](https://www.aanda.org/articles/aa/pdf/2020/09/aa33880-18.pdf), Table 5, TT peaks two and three are 2586±23 and 2518±17 μK². Their central third-to-second ratio .973705 is neither a coherence nor a conversion probability. This calculation lacks the multimetric homogeneous solution, photon-baryon and neutrino dynamics, recombination and angular projection needed to predict it.
* [SPARC](https://arxiv.org/abs/1606.09251) contains rotation curves for 175 disks. With only a compact visible source, all same-site massive corrections to the point force have positive weights times (1+mr)exp(−mr), each decreasing. Far outside finite mass, v_c² tends to GM/r. Neither placement gives an asymptotically flat rotation curve from the force law alone. Adding a real extended dark halo with enclosed mass proportional to radius can produce a flat interval in the long-range Newtonian regime. Its profile is supplied. The formal opposite-site slow-force reversal at μr≈.474 is subject to [Vainshtein screening](https://arxiv.org/abs/1304.7240) and the parent's scale failure.
* [Clowe et al.](https://arxiv.org/abs/astro-ph/0608407) report an 8σ offset between total and baryonic mass centers in the Bullet Cluster. An isotropic kernel acting on one spherical gas source gives no directed centroid shift. A separated, effectively collisionless hidden population could contribute a displaced lens at long wavelengths where v≈1, as could conventional cold matter. No merger, gas drag or observed separation has been fitted.

Clock and length remain external for the background, transfer functions and astronomical deprojection. Relative onset slopes can use counts under the other modules' timing assumptions. The dust and light tests introduce no absolute unit, and an identical-record fundamental metric remains allowed. A decisive future attack would compare velocity and lens modes with jointly bounded gains and a nonlinear solution for screened sources, while independently measuring dark-visible correlation.
