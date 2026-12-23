# Experiments, calibration and statistical decision

These are model controls. There is no laboratory dataset, origin forecast or new physics detection. The [opening record](gate.md) specifies the Poisson comparison before simulation. The numerical power designs and the growth-range checks were added afterward.

## Does a physical probe remember more than the counters?

Prepare a polarization probe with unit Stokes vector parallel to $a+b$, using two calibrated orthogonal axes on the Stokes sphere. Apply two quarter-turn rotations, one about each axis, in a uniformly randomized secret order. Use matched paths and a single final analyzer projecting along the difference between the two predicted final Stokes vectors. Keep an independent append log of the two known settings. The commutative counters are identical on both arms.

For equal angle θ, put $c=\cos(\theta/2)$, $s=\sin(\theta/2)$ and let α be the angle between a and b. In quaternion representation the two products have common real part $c^2-s^2\cos\alpha$, common vector part $cs(a+b)$ and opposite additional parts $\pm s^2 a\times b$. Writing $q=s^2\sin\alpha$, their relative quaternion has real part $1-2q^2$ and vector perpendicular to $a+b$. For a nonzero sum the chosen probe therefore gives final trace distance

$$
D=2q\sqrt{1-q^2}.
$$

The antiparallel case commutes with D = 0. At $\theta=\alpha=\pi/2$ this gives $\sqrt3/2$ and optimal equal-prior success $(1+D)/2=0.933013$. For example with a and b along x and y the outputs have opposite z components and their difference is parallel to $(1,-1,-2)$ up to sign for active right-handed rotations. [400 rotation checks](order.py) use vectors rather than the quaternion formula.

Blind the analyst to order, calibrate using separate preparations, score all randomized shots, assign misses by a precommitted independent fair coin and report loss by arm. Use heralding before randomization, no postselection on detection. Check identical-axis sham controls and swap the optical paths. A timing leak or order-dependent loss can also reveal the order. For independent trials, at least 28 correct of 40 gives size .0082945 against chance and power .999912 at .90. Ordinary polarization dynamics predicts this contrast. This probes sufficiency of an aggregate, with no need for spacelike signaling. Reversing updates changes no dose and supplies no absolute tick.

## Can finite thresholds preserve the cone?

Measure the intensity response separately on known polarizations using a balanced analyzer and monitor the launch intensity. Program the two classical profiles $F_A=1,\ F_B=1+t+r\cos\theta$ from [resolution.md](resolution.md) at $\ell=1$. The second profile is physically allowed since $1+t\ge r$. It can be synthesized by an incoherent mixture of opposite preparations with weights $(1+t\pm r)/2$. Compare the integrated outputs with the same random threshold list per pair, independently refreshed between pairs. Use calibrated mean intensities per direction. Recording incompatible polarizations on the same unknown photon would not implement this protocol.

The primary comparison uses $u=1,2$, 30 independent pairs each, conditional one-sided Fisher exact size at most .01, with ties counted as inclusion. Power by summing the independent binomial laws is .970927 for the predicted .018316 and .449329, and .875282 at .04 and .42. The u = 4 setting is a separate shape check. If a validated null has inclusion at most .04, the alternative single-arm test of 6 or more inclusions in 40 has size .004878 and power .999945 at .42. Choose one primary test before acquisition. [Recalculation](marks.py) · [Log](marks.log).

Finite contrast v common to the two preparations changes L to $[vr-t]_+^2/(4vr)$ for $v>0$. A smaller v can mimic the effect, so calibrate v, relative intensity and the Poisson threshold distribution independently. If large drift invalidates the assumed probabilities, report it and do not use the quoted power. These settings implement different register inputs at fixed algebraic invariant length. They involve no physical boost of the laboratory. A boost dependence of the apparatus is not a Lorentz violation in nature.

For inclusion outcomes $k_i$ out of $n_i$, the likelihood is the product of binomials with $P_i=\exp(-\lambda/[2u_i(u_i^2+1)])$ and $\lambda=\rho\ell$. The ideal rate Fisher information for λ is $\sum_i n_i P_i/[4u_i^2(u_i^2+1)^2(1-P_i)]$. Its rank is one for the pair $(\rho,\ell)$ because only their product is identified. Calibrating one separately matters. In the tree a known set of m independent birth trials gives a binomial split count with information $m/[p(1-p)]$ for interior p. Neither trial identifies a spacetime origin.

## Keep the 32-site trial separate

[LAW-0429](../LAW-0429/experiment.md) and [Agent B](https://github.com/prabhatg/no-time-physics/pull/912) give a different hardware target. First check single-particle return at $Jt/\hbar=\pi/4$. Then launch a pair at site zero of the signed 32-site cell. At $Jt/\hbar=1$ count coincidences on the same site among sites 1 through 15. Without attraction the prediction is zero, and at attraction magnitude $8J$ it is .11014438. With independently validated background ≤ .01, seven or more successes in 200 have size .004296 and power .999852 at .10. A missing pair is not a success. This requires controlled signs and a real interaction. No record growth experiment or graph emergence claim follows from observing it.

## Fixed-background control and pricing

Implement the same random tree as an ordinary memory on a fixed metric, with the same register labels, transitions and local controls. Parent messages travel over conventional links with sufficient time allowed. Keep only the modeled observables. A supplied background clock can schedule the same doses. Independently, supplied spatial coordinates can host the same questions and threshold table. The copy uses exactly the same distribution for every recorded variable. Hidden coordinates have no fitted response functions. A measured transit time, gravitational response or spacelike intervention would require extending both models.

For time alone, distance alone and both together, the likelihood ratio is 1 on common support. Use any identical proper priors, for example uniform p on [0,1] and uniform log λ on [log 1, log 100], conditioning on the same calibration and d. Other common calibration uncertainties can be integrated identically. Marginal likelihoods coincide and **each Bayes factor is 1**. Normalized priors on unused background variables integrate to one. With equal prior odds posterior odds remain equal. A continuous mixture between the identical record laws has origin Fisher rank zero. At any given size the power against the matched copy equals that size. This is an identity between proposed models, not an estimate from 19 independent observational datasets.
