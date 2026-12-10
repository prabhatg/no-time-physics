# LAW-0030 calorimeter calibration audit

Audit status: the examined public calibration does not establish an independently calibrated electron-temperature crossing observable. No held cooling trace was opened or scored.

I retrieved only five code members from the [Gunyhó et al. v2 archive](https://zenodo.org/records/16038651) using ZIP central-directory byte offsets and HTTP 206 range requests, and verified each member with its ZIP CRC. The raw calorimetry runs 50 and 52 were left unread.

| Archive member | CRC-32 | Relevant finding |
|---|---|---|
| Plot operating principle.py | 899664eb | Figure readout is digitized I/Q voltage in mV. The plot overlays a rising-step response from the run-10 NEP fit. |
| Preprocess data.py | ea3b54c1 | Rotates the complex signal using the reference and subtracts a pre-pulse baseline. Neither operation supplies an absolute temperature conversion. |
| NEP analysis.py | 37022a82 | Estimates responsivity in mV/aW and fits a rising-step time constant. The response is calibrated in input power. |
| util_nep.py | a8f6d8d6 | The fitted step model has one exponential and assumes the input remains on. It does not separate the thermometer's impulse response from the absorber's thermal transient. |
| Extra calculations.py | 6563869b | Discusses temperature-fluctuation energy resolution as an estimate. |

The [paper](https://doi.org/10.1038/s41928-026-01615-2) separately documents input-line attenuation calibration. That places energy at the sample-holder input reference plane. It does not itself give absorbed energy or an I/Q-to-electron-temperature transfer. A monotone but unknown thermometer curve preserves crossing order while moving the voltages associated with 2, 1.5 and 1.2 times bath temperature. Likewise a fitted rising-edge time constant combines the response of the physical system and reader unless the reader dynamics are supplied independently.

Release criteria for this source: calibrated complex I/Q versus independently determined electron temperature over the full crossing range at the same bias point, a separate thermometer bandwidth or impulse-response record, and the in-operation bath or baseline calibration. For a heat-ledger check also obtain chip-input absorption or a defensible mismatch bound. If the available response never reaches 2 times bath temperature, this dataset is ineligible under the frozen crossing protocol. A voltage-space result would be a different observable and require a separate preregistration.