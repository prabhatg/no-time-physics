# T379 · Independent common-rate bound on the case-4 reunion

Two independently calibrated matter species travel right for 40 synchronous updates and left for 40 updates at speed 3/5 cell per update. Both start at cell 0, turn at cell 24 and return to 0 under coherent, phase-continuous ideal reversal. A stationary comparison accumulates 80 times each species' rest phase advance. All phases below are unwrapped radians. A rate is the ratio of the reunion phase to the stationary exposure for the same species.

| Coin angle (rad/update) | Stationary exposure (rad) | Reunion phase (rad) | Normalized rate |
|---:|---:|---:|---:|
| 0.25 | 20 | 15.9033132916456731 | 0.795165664582283654 |
| 0.8 | 64 | 46.6272641389583549 | 0.728551002171224295 |

The larger-angle species minus the smaller-angle species gives −0.066614662411059359. For any common predicted rate q, the triangle inequality implies that the larger of the two absolute errors is at least half their separation, **0.0333073312055296794**. Their midpoint attains that bound. Even an unrestricted common-rate fit therefore misses at least one species by more than the registered 0.01 tolerance.

The companion T378 optical reference is a separately specified ideal light clock with a one-cell rest gap and c=1. Lorentz contraction gives a translating gap of 0.8 cell. Outbound and inbound flight intervals across that gap sum to 0.8/(1−0.6)+0.8/(1+0.6) = 2.5 updates, against two updates at rest. The normalized optical rate is **0.8**. The large-angle matter rate lies 0.0714489978287757050 below this reference. The optical model assumes the spacetime geometry, mirror contraction and a steady-leg period. Its rate comparison excludes finite-phase transients at the change of direction. The matter comparison assumes ordered updates, coherent plane-wave phase sampling, and a supplied lattice length and velocity scale. The result gives a simulated counterexample to universality within this model class.

## Independent calculation

The positive branch of the one-step coin and shift obeys cos(ω) = cos(θ) cos(k). On its low-momentum branch the local phase advance per update is S(v) = ω(k) − v k at the selected group velocity ω′(k)=v. Reversing both momentum and velocity preserves S. The reference calculation integrates S′(v) = −k(v) from S(0) = θ, using k(v) = arcsin[tan(θ) v / sqrt(1−v²)]. It independently recovers the stationary point by numerical differentiation and root solving and requires the two actions to agree within 10⁻⁷⁵ radians/update. No original measurement, forecast or evaluator is imported.

The outputs use 64 significant decimal digits computed with 90-digit internal precision. These digits document arithmetic agreement in the specified model. The original experiment's numeric results, recorded precision and area of physical applicability are unchanged. This supplement was computed after the original results were frozen and scored. Case-4 is the registered comparison with the largest observed difference.

With Python 3 and mpmath 1.3.0, run the following from this directory.

```sh
python3 recalculate.py > check.json
cmp check.json high-precision.json
```
