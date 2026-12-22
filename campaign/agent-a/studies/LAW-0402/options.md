# Choosing a next line • design calculations only

[Three frozen specifications](next.md) · [Time of public commit](https://github.com/prabhatg/no-time-physics/commit/7f38623e5cca64b9158d66a78b0e373316c5b9fc) · [Calculation](design.py) · [All power and prior checks](design.log)

Use the conditional predictive density ratio locked/flexible. The design approximation takes the statistic as normal with residual standard error s, with an independent normal residual of width τ in the rival. Thus the ratio is the density with width s divided by the density with width hypot(s,τ). The .05 two-sided gate needs |displacement| ≥ 3.242 s for 90% power. The 3.5 s alternatives below deliberately have equal benchmark power. That is a design convention and supplies no evidence for any physical law.

|Lock|s|τ|Reference displacement|Ratio at zero|Ratio at displacement|Power|
|---|---:|---:|---:|---:|---:|---:|
|Horizon cycle, natural log|.080|.50|+.280|6.33|.0161|93.8%|
|TM1, solar fraction|.006|.05|−.021|8.39|.0200|93.8%|
|Neutral neutron, elementary charge|10⁻²²|10⁻²¹|+3.5×10⁻²²|10.05|.0234|93.8%|

**Which uncertainty matters?**

1. The known galaxy summary corresponds to a .3301 log offset. Power for it falls from 98.5% to 37.9% when s goes from .08 to .20, even with many radii. The shared stellar calibration must be propagated. A catalog fit alone cannot derive 2π. The identifier rule in the freeze fixes membership independently of profile quality. The 175 identities can be assigned before reading rotation curves.
2. Daya Bay maps to x=.021774, hence TM1=.31849 with propagated reactor error .000437. At total .006 the power for a nearer −.010 miss is only 38.5%. To detect that miss with 90% power requires .00308 total. The next JUNO release may not suffice.
3. The neutron design uses an explicit prior scale. Changing τ by factors of three moves the central density ratio between 3.48 and 30.02. Power is 17.0% for a +10⁻²² miss. Do not infer a new symmetry from prior volume. The test could wait a long time for an independent experiment.

**Recommendation.** Choose A if the goal remains an observable difference specific to emergent distance. First require the mechanism to supply the cycle factor and the acceleration response independently of the catalog. Stop the emergence claim if it cannot. Any subsequent SPARC exercise then tests only the phenomenological rule. Choose C instead if the priority is changing the method after two unproductive searches for absolute numbers. It can return a useful negative result by finding a charge deformation before any measurement. B is a clean follow-up when a new likelihood is available. None has been run.
