# Prospective copper experiment

**Primary decision.** Does a kilogram of well-isolated copper exhibit a persistent heat input large enough for the [committed record law](gate.md)? Use a conventional-model upper mean of 15 pW/kg and a record-model lower mean of 80 pW/kg **after** calibration. They are target conditions, not certified capabilities. The second allows margin below the calculated 84.03 recovered floor. A high result would first be a heat anomaly. Repeat independently before attributing a cause.

![Recovered power versus the spatial band](gravity.svg)

## Equipped-laboratory design

* Use a 1 kg high-purity copper absorber and a separately instrumented reference platform with interchangeable mounts. Operate on a stabilized sub-millikelvin stage with a characterized weak thermal link. Set a pilot design point near 0.5 mK with differential conductance near 1 μW/K. A 45 pW input would then give approximately 45 μK above the sink under linear response. Measure the integral of the real conductance over temperature. If operation leaves the calibrated range, invalidate the design.
* Provide primary noise or susceptibility thermometry, an independent secondary thermometer, four-wire heater and electrical metrology, two sink sensors, thermal shields, vibration and magnetic monitors, radiation counters, time logger and isolated acquisition. Existing dilution and nuclear refrigeration, clean materials and preferably underground access are assumed. Account for thermometer self-heating, induced currents, hydrogen relaxation, eddy-current heating, radiation and cosmic energy deposits. Record the protective auxiliaries' masses and heat paths.
* No prepared two-path state is needed. The microscopic scale is inverse wave number 2 pm at the band edge. Thermal response and equilibration times replace an interferometric coherence-time requirement. A second 0.5 kg absorber and an empty holder are independent controls, never substitutes for one of the 16 primary observations. Subtracting another equal copper mass as a reference would cancel a universal signal.
* For an absorber block infer input power from integrated heat carried to the measured sink plus change in stored energy per time minus known heater and independently calibrated parasitic inputs. Normalize by weighed active mass. Determine the instrument contribution using blanks with their own mass contribution accounted for. Record uncorrected absolute heat as well. Never fit a free additive offset to the unknown block data. It would absorb the signal exactly.

## Before the hidden run

1. Verify the temperature, stored-energy and conductance curves using separate traceable injections spanning 0–150 pW. Measure the slowest thermal time constant and all relevant relaxation tails. A custodian randomizes hidden heater powers in a separate pilot, including nulls and 85 pW. Lock the transfer curve, blank model, event handling, block times and lag error budget before primary acquisition.
2. Require a documented ≥90% recovery for distributed nuclear recoil energy including delayed channels. Characterize bulk energy deposition at different locations and thermal escape into supports and wiring. Heater recovery alone cannot verify a THz phonon deposition model. An independent thermalization calculation or a physically appropriate bulk proxy with bounded extrapolation is needed. Otherwise report a limit on **recovered heat only**. The high-k force coupling, rigid support, lack of refrigeration by the proposed channel and essentially complete nuclear mass fraction are assumptions.
3. Verify on separate long records that residuals are stationary, that effective per-block Gaussian SD is at most 40 pW/kg and that the background including systematic uncertainty meets the 15 pW/kg condition. To retain the 80 endpoint the net downward bias allowance including calibration is at most 4 pW/kg given the recovery floor. Include uncertainty in the blank subtraction. Cosmic-ray veto counters aid modeling, without discarding primary blocks selectively. If the limits cannot be met, stop as a feasibility study. The published 10–15 estimate does not certify this bench.
4. Measure relaxation versus elapsed time independently. Predeclare an equilibration period of at least ten measured slow time constants, longer if the long tail requires it. Choose block integration duration during pilot to satisfy the variance bound. Plan for at least one complete re-equilibration between independent readings. Splitting one slowly drifting trace into sixteen intervals does not create sixteen resets.
5. An independent custodian conceals diagnostic heater offsets within the calibrated operating range. The analyst seals raw estimates and all quality flags before the schedule is opened. The custodian subtracts injected powers by the locked transfer rule. Seal the code, calibration, settings and protocol with timestamps before the first primary block. Log every scheduled observation, failed preparations and missing data. No replacements, early rejection or threshold changes.

## Frozen decision

Use [decision.py](decision.py) on UTF-8 CSV with header `block,net_pWkg,qc` and 16 consecutive rows indexed 1 to 16. Give unrounded net pW/kg as decimal values and the word `pass` only for a valid block. A failed control invalidates the primary test. The program checks the supplied record format and arithmetic. It cannot certify physical quality.

```bash
python decision.py
python decision.py run.csv --calibration-locked
```

Call **high** for mean strictly greater than 45 pW/kg, otherwise **low**. At independent Gaussian block SD 40 the standard error is 10. Conditional size is at most .001350 and power at least .999767. At mean exactly 45, the low verdict is fixed by convention. For actual block means in the indifference region (15,80), neither simple endpoint describes the experiment. Compare the confidence interval against both endpoints. The fixed cutoff controls risks, while the endpoint log likelihood ratio at SD 40 is a separate output, (130 times the sum minus 98,800) divided by 3,200. A positive value favors the 80 endpoint. A low result with verified recovery challenges the joint assumptions. A high result calls for mass scaling and independent replication. No outcome uniquely establishes an origin for spacetime.

The [sensitivity calculation](decision.log) gives size .02889 at common pairwise correlation .10. Even .0443 is too large for the .01 target at the worst-case SD. Mean Fisher information is .01 in inverse squared pW/kg. For a predicted mean μ(θ) multiply by its squared derivative. For the point band model at fixed recovery and no extra background, the absolute derivative for log bias gain is 8.05 pW/kg, information about .648. With all else fixed the log measurement-rate derivative is half this magnitude since the rate scales as gain squared. Information then falls to .162. With unknown constant background the two-parameter matrix has rank one. Sensitivity to the **presence** of heat is very different from resolving f against the minimum. Their recovered power difference is about .096 pW/kg. Resolving that difference at size .01 and power .99 would require a standard error around .021 pW/kg and tighter systematic control.

## Relative priority

Indicative incremental USD allowances for existing facilities only, including staff time and instrument access. These are planning judgments, not quotes, bookings or validated levels of performance. The order balances direct relevance, achievable signal and cost. The cheapest first step is reanalysis of archived cold-stage heat traces if their owners make them available. The copper setup is the first **new** experiment I would pursue. No lab was contacted.

|Order|Platform and comparison group|Planning allowance|Reason|
|---|---|---:|---|
|1|Low-temperature calorimetry, Gloos-type copper demagnetization stage|$60k–150k|Direct test of the heat floor. Model 600 staff hours at $100/h plus up to $90k in links, materials, instrumentation and access. Recovery is the hard part.|
|2|Levitated and cryogenic force sensors, Fuchs or Vinante-type apparatus|$80k–220k|Can test anomalous diffusion and damping with an independent readout. The quoted levitation floor is over five orders above the estimated amplitude.|
|3|Torsion instrumentation, Florida-style inertial pendulum|$100k–250k|Controls for spatially correlated forces and ordinary coupling. Low present reach for the specified noise.|
|4|Massive molecular beams, Vienna-type Talbot–Lau setup|$150k–400k|Direct coherence, but extremely small predicted effect at current masses.|
|5|Free-fall atom fountains or held atom interferometers|$200k–500k|Clock and separation dependence, limited here by mass.|

[LAW-0436's eight experiments](../LAW-0436/portfolio.md) ranged from $2.8k to $32k on equipped benches. The top polarization choice remains cheaper for testing memory of order. It has no power against competing origins with identical apparatus physics. This gravity proposal introduces a distinct prediction against conventional no-extra-heat physics. It does not distinguish a record-based origin from a fixed manifold with the same noise generator.
