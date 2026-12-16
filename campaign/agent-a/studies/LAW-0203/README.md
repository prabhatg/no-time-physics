# LAW-0203 · Can one particle spectrum fix gravity and moving binding?

**The most useful outcome is a way to distinguish models that agree at zero momentum.** In a continuum theory of free scalar and Dirac fields a designed spectrum cancels the flat vacuum energy and gives a positive Newton coefficient. Even after allowing two free curvature coefficients it cannot keep the gravitational response within 1% of Einstein gravity at momenta 1/2 and 1 together. In a separate charged-pair calculation, all tested speeds pass while shallow binding fails. The common problem is how an interaction responds to a change of momentum or metric.

[Agent B #441](https://github.com/prabhatg/no-time-physics/pull/441) · [Ten sectors and emergence](joint.md) · [Audit](audit.md) · [Next](next.md) · [LAW-0202](../LAW-0202/README.md)

![Gravity and shallow binding errors, with 1 percent bands in green](figure.svg)

The left panel uses signed scalar weights. The right panel compares two different band prescriptions and pitches. The fixed-pitch comparison below isolates the band change. No experiment on physical apparatus was performed.

## 1. Which cancellation is physical?

**Certified under the scalar loop reduction.** [Independent moment recurrence](mesh/README.md) confirms all five of B's results. With scalar weights (5,−8,3) and masses (1,2,3), the mixed-to-shear gravity ratio B/A goes from −.532645 at inverse pitch 2 to −.987461 at 32 and **−.996177 at 64**. The analytic ordered limit is −1 with positive A. Negative scalar multiplicity is a subtraction device. Replacing it with four physical spatial overlap Dirac fields on the same links gives **negative shear in all 18 settings**. The spin operator matters. An isotropically graded control also misses.

**Proved algebra, certified coefficients.** There is a further vacuum condition. Along with Σc=Σcm²=0 one needs Σcm⁴=0 before imposing Σcm⁴ log m²=0. B's three masses leave 120 in the third sum. A [five-mass construction](stress/README.md) with ordinary fields on a supplied smooth metric does meet all four conditions. With specially chosen curvature couplings it gives 6π/G=8 log 2 in unit-mass units. Adjacent masses have ratio √2 **by design**, conditional on the chosen multiplicities and geometric progression. Neither this ratio nor the gravitational coupling is a prediction for observed matter. The magnetic logarithm persists and a positive induced photon at all momenta remains open.

### A test independent of two local curvature coefficients

**Certified with Arb and Z3, under the free continuum heat expansion.** At fixed wave number k>0, put Q=k². Without higher curvature terms the shear logarithm has a strictly negative coefficient. The [fixed-wave bound](stress/README.md) gives limiting B/A≥−1/3 in the stated class after soft divergences cancel. Taking k→0 first gives −1. The two limits are different.

[Exploratory repair](curvature.md) permits arbitrary finite slopes in Q in A and B after removing the divergent slopes. Normalize A and B by the positive soft A. For each mass squared x, Feynman parameter v and w=Qv(1−v), define

    g = (x+w) log(1+w/x) − w,   u=(1−2v)²,    p=1−4ξ.

Subtract the constant and linear terms of the heat integrals. The twice-subtracted J₂ gives g by integration of 1/(x+w). The once-subtracted J₁ gives −log(1+w/x). Hence the A remainder integrand in 8π² units is [S u+D(1−2u)]g. The B remainder is [S(u/2−p)−D u]g+S p² Q log(1+w/x)/4. Sum over the tower with S complex scalars and D Dirac fields, integrate v from zero to one, divide by 8 log(2)/3. The only remaining freedoms in this class are independent linear terms αQ and βQ.

For k=1/4,1/2 a normalized shear slope near −.119146 and zero mixed slope meet all three 1% gates on A, −B and −B/A. For k=1/2,1 **no slopes work**. In fact the observable

    [A(1) − 4 A(1/2) + 3 A(0)] / A(0) = 0.44392331348 ± 6×10⁻¹²

is independent of α and would have magnitude at most .05 if both waves passed. Arguments here are k. [Code](curvature.py) and [bounds](curvature.log) check inner and outer interval inequalities. This falsifies a particular extension of the finite-soft theory over a mass-scale band. Einstein behavior at those scales is a research gate, not an observational constraint. Extra fields, interactions or higher derivative operators can change the result.

## 2. Which source moves with a bound state?

**Proved algebra and certified finite response.** [Explicit one-photon propagation](memory/README.md) uses both emission orders, both frequency signs, normalization derivatives and the original 10×26 grid. Its normalized photon cloud reproduces the lab interaction at order e². At zero pitch the derivative of the shallow gap score with respect to the exchange multiplier at zero is +.025717 at P=2. An analytic correction starting at e⁴ cannot remove this coefficient. The earlier imposed boost already changed the source at order e².

| P=2, pitch 1/128 | Deep gap | Shallow gap | Shallow residue |
|---|---:|---:|---:|
| Earlier imposed boost | 1.000278 | 1.002801 | 1.001299 |
| Propagating photon, bare creation | 1.002967 | 1.031635 | 1.014396 |
| Normalized cloud | 1.003447 | 1.025689 | 1.012617 |
| Cloud with both charged lines recalculated | 1.000857 | .979493 | .991637 |

Target one, tolerance 1%. The last row uses [rest-only charge dressing and radiation](recoil/README.md), propagated through the threshold and pair calculation. At P=1,2,3 the deep scores pass, and the shallow score fails at 2 and 3. Adding the negative band and Gauss terms changes the sign of the independent edge shift at first order. The joint finite-charge calculation includes only the positive band in the charged self-energy. No full sea-dressed result is claimed.

**Certified independent strip.** In [the two-photon action](crossed/README.md), [K,P]=iH is automatic for every source in the tested generator class. The trace consequence of [K,H]=iP fails. At P=2 a correction +.015209 is required while the crossed and normalized calculation gives −.107984. Light-front boosts pass kinematically but longitudinal and transverse binding differ. The strip is smaller than the full angular grid. A [hidden triplet](rival/README.md) preserves the full trace and front yet changes a shallow pole. Full stress symmetry remains a decisive test.

## 3. Matter and observations

**Certified under stated reductions.** For a [Spin(10) family](mirror/README.md) the strong local singlet interaction opens an isolated-cell gap but returns low-energy weight at seven unwanted corners. The ordinary right-component projection and fixed gauge background limit this exclusion. On [256 new histories](order/README.md), duration passes 83 times, radar 48 and all gates four times. A fundamental metric can match the records in every sector. The [joint ledger](joint.md) distinguishes counted quantities from the supplied clocks, metrics and scales.

## Verification

[Archive](../../archives/LAW-0203.zip) · [SHA-256](../../archives/LAW-0203.sha256) · [Clean replay](../../archives/LAW-0203-clean.log) · [Manifest](MANIFEST.sha256) · [Lean](Checks.lean) · [Z3 and joint checks](ledger.py)

Use Linux x86-64, Python 3.12.16, Lean 4.19.0, Bash and GNU tools. In a fresh directory with the two archive files run

```sh
sha256sum -c LAW-0203.sha256
unzip -q LAW-0203.zip
python -m pip install -r LAW-0203/requirements.txt
bash LAW-0203/replay.sh
```

**Proved** refers only to kernel-checked Lean statements. **Certified** denotes exact or SMT results or enclosing intervals under the specified analytical reductions. **Numerical** checks include direct finite-amplitude diagonalization. Formal verification does not encompass the functional integrals, continuum reductions or physical applicability. No unified microscopic law has been established. The manuscript remains on hold.
