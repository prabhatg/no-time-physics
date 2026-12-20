# Other physical scales and the boundary of the comparison

The changes to order probabilities are finite-model predictions. No conversion from the two-dimensional interval scale to a laboratory meter, a four-dimensional particle threshold or a Newton coefficient was derived. The two comparisons below carry over earlier, separate assumptions.

## Species and dark matter

Use [LAW-0337 transport](../LAW-0337/halo.md) and [its independent growth check](../LAW-0337/kinetic.log). With a fully induced area coefficient g, two calibrations give inverse spacing in Planck units 3.398 or 4.292. **Correction to the multi-species extrapolation in LAW-0337 and the first draft of this study.** The [late comment on #716](https://github.com/prabhatg/no-time-physics/pull/716#issuecomment-7877037825) prompted a check against [LAW-0336](../LAW-0336/motion.md). Write the area coefficient as $a_N=N a_1$ in regulator units, so $1/(4G)=a_N/\ell^2$. Therefore $g_N=G/\ell^2=1/(4a_N)=g_1/N$. At fixed measured G the spacing grows as $\sqrt N$. The earlier calculation multiplied g by N, inverting the dependence. The original output is retained in [the superseded table](species-first.txt). The assumed impulse diffusion goes as $m^{17/3}\ell^{8/3}$. Dividing by squared mass for velocity diffusion leaves $m^{11/3}N^{4/3}$. Thus every fixed-diffusion mass threshold scales as $N^{-4/11}$. The [new table calculation](resources.log) reuses earlier one-species transport outputs. It is a scaling check, with no new transport solution.

|N|Halo energy screen, GeV|90% linear power screen, GeV|
|---:|---:|---:|
|1|17.67–29.16|8.21–9.73|
|100|3.31–5.46|1.54–1.82|
|120|3.10–5.11|1.44–1.71|

These are upper screens under continuous heating. The first uses formation at z=1 and different velocity allowances. The second uses an arbitrary retained-power threshold in a single-species linear model. Different bare gravity, vector edge contributions, a different horizon η/m or a new recoil reservoir change the calculation. Only $m/(\eta g^{4/11})$ enters that model. The time interval, cosmic history, velocity budget and wavenumber are supplied. S in the order experiment counts real fields in two dimensions. It does not determine N.

## Legacy force at 52.9 μm

Keep the [LAW-0266 proposal](../LAW-0266/cold/README.md) separate. The target is a Yukawa strength 1/3 at 52.9204 μm. [Lee et al.](https://arxiv.org/abs/2002.11761) report a 38.6 μm limit for gravitational strength. It cannot be used as the limit at strength 1/3. Reuse the [LAW-0262 transcription](../LAW-0262/force/knots.py) at 50 and 56 μm. Log-linear interpolation in both axes gives .35444 from .419 and .300, or .41568 from the positive branch .494 and .350. At 52.211 and 53.645 μm even the smaller interpolation gives .36882 and .34051. These internal interpolations do not exclude the target. They are neither independent experimental data nor a new confidence construction. At the central range the positive bound would need to tighten by about 19.8% to meet the prediction. Recheck the amplitude's theoretical origin and the original likelihood before deciding whether to retain it by LAW-0341. This study gives it no new support.
