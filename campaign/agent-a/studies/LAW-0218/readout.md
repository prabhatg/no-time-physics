# Does the same ensemble support clocks and rulers?

[Forecast](detector-plan.md) · [Detector challenge](records/README.md) · [Arb](checks.log) · [Scale law](mixture.md)

**A/P.** Under stationarity, Poincaré symmetry, simplicity and finite ordinary count variance, the future null coefficient c of all partners gives E[N(N−1)]∼λcπ²T⁶/288 if c>0. For c=0 the same term vanishes and the remainder is o(T⁶). The [proof](records/README.md) treats non-null sheets by dominated convergence. A bounded flag has its own amplitude even at fixed c and λ. The selected coefficient cₑ counts the actual transmitting edges. For constant amplitude w the null coefficient of J is d=w cₑ=M₂/(2π) under the [inverse hypotheses](response.md). Substituting raw c in the hard chart biases the inference upward by 36.84%.

**A/C.** For the mixture, cₑ=c₀ E_site[h/r²]=c₀(2/5+1/11)/B≈.936238 where B normalizes the site scale law. Keeping the unit-chart amplitude would overshoot by 23.71%. Instead weight each selected future pair by w(r)=r²/(2πc₀h). This calibrates the unit massless channel with c_eff=1/(2π) for every r. For gravity multiply that amplitude by M₂. Let D_w be twice the sum of the unit-channel weights inside a diamond as seen by one detector, with A its detected site count. Retain the original saturation tags. At fixed independent site efficiency p the means are pλπT⁴/24 and p²λc_eff π²T⁶/288 respectively. Thus

    E D_w / (E A)^(3/2) = √p √(π/6) c_eff/√λ,
    X=(E A)² / E D_w = λT²/(2c_eff).

For p=1 the first statistic is .08497967 in chart units. For two independent detectors the [overlap calibration](records/README.md) removes the remaining efficiency. These are ratios of means with positive denominators.

**Noise of this reader, A.** In a fixed nondegenerate diamond the unweighted saturated pair mean conditional on r is proportional to λᵣ h/r², of order r⁻⁴ near zero. Jensen implies divergent ordinary second moment against density proportional to r^(α+3), α=5/2. For weighted pairs let N count unthinned sites, D bound their saturated degree. Pairing two edges according to two, three or four distinct endpoints bounds the conditional second moment by a constant times

    w² (ND h² + ND² h³ + N²D² h⁴).

Packing gives D=O(r⁻²) near zero, and tiling with the hard chart's finite count variance gives E Nʲ=O(r⁻⁴ʲ) for j=1,2. Hence the averaged bound at each scale is O(r⁻⁶), integrable. At large r these count and degree bounds are uniform, the weight squared costs r⁴ and the ordinary density decays as r⁻⁶. This establishes finite variance without providing a finite-sample efficiency guarantee for the mixture.

**Two independent ratio panels, C.** Read each chord as √X. For clock settings C,A use C/A. For fresh spatial settings A,B,U,V let k=(A+B)/2, Δ=(U²−V²)/(4k), then arm/k=√(k²+Δ²−(U²+V²)/2)/k. The [settings and interval boxes](records/README.md) are external. No clock setting is reused in the ruler.

| Preparation | Clock ratio | Arm ratio |
|---|---:|---:|
| Common fixed scale across tags, or common ensemble | .707107 | .636364 |
| r=1 for C,U,V and r=1/2 for other settings | .250000 | .961621 |
| Hard chart with ±.5% mean errors, relative error cap | 1.52% | 3.88% |

The second row changes λ by a factor of eight across labels. There is no setting-independent clock or ruler under such drift. The last row has its own hard-chart budget of 12.6 trillion independent offers, sufficient by a conservative bound. No trials were performed. The same joint detection records can conceal a one-third change in cₑ under correlated losses. Even the successful rows use externally specified station geometry, authenticated labels and a calibrated transmitter. Neither an absolute time nor a length unit has emerged.
