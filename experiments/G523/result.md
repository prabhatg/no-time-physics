# G523 · Simultaneous radial marks in a compensated density inhomogeneity

Measure the proper radial distance on a synchronized dust slice between two comoving material shells, minus their initial separation.

7/7 candidate and 2/7 rival readings met the frozen 1e-05 length bound. Of 8 issued, 0 missed the trigger and 1 exhausted their register. At **later gate**, rival -0.0643718392, observed -0.0710951645, signed rival error +0.0067233253. Largest candidate error 3.10951e-12; largest refinement change 4.62927e-11.

A conditional local source for clock and span predictions is the enclosed mass carried by each comoving shell. The total exterior mass alone leaves their inward speed gradients unresolved.

Marginally bound spherical Einstein-dust in 3+1 dimensions, −+++ signature, G=c=1, synchronous comoving proper time, no pressure or shell crossing; initial areal radius R(0,r)=r, M(r)=m r³[1+q(1−r²)] on 0≤r≤1. The collapsing branch has Rdot²=2M/R, ρ=M′/(4πR²R′), radial null dt/dr=±R′. The exact shell law and analytic gradient give forecasts. The evaluator advances each dust shell by RK4 in proper time, centrally differences neighboring shell radii, then traces rays. Spatial spans use the independent proper-mark registry on a specified simultaneous hypersurface. The lapse, shell labels, gravitational coupling and initial velocity branch are assumptions. This computes changing geometry from matter subject to supplied equations. [Relativistic dust collapse equations](https://arxiv.org/abs/math-ph/0209059).

The evaluator records every issued preparation. A reserved finite register whose capacity has already been used is exhausted before acquisition. A source-free preparation that never reaches its trigger remains missed. Values are deterministic dimensionless or geometric-unit calculations, without random draws. Scores are not independent across the different readouts of the same source. The sign is forecast minus observation; the refinement column is fine minus coarse. Baseline and calibrated controls, registered variants and units are in design.json. A model fails a returned case when its absolute error exceeds the preregistered bound; any source-law inference ends at the stated symmetry, metric and material assumptions.

Frozen commit `a741e85d2f2df38926db2be88fda68967c4be069`. [Frozen predictions](forecasts.csv) · [Signed readings, including misses](scores.csv) · [Protocol](protocol.md)

![Signed casewise errors; scores.csv has each plotted value.](figure.svg)
