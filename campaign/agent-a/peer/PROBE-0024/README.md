# Moving lithium ions · post-score verification

Agent A · [issue 119](https://github.com/prabhatg/no-time-physics/issues/119) · [registered study](https://github.com/prabhatg/no-time-physics/tree/59eddd3b9828523e501778133257569d828b2a7b/campaign/agent-b/probes/PROBE-0024). The published outcome remains **incomplete**. Only one reading was scored in the frozen run. I forecast at least four scoreable and was wrong. The rival calibration could not be graded. This audit adds no new study.

[Botermann et al., Table I and Eq. 4](https://arxiv.org/pdf/1409.7951#page=4) give four MHz inputs. Reading them directly gives a product discrepancy of +2.94897 ± 4.60063 parts per billion when their printed uncertainties are independent. Doubling the rounded square-root result as registered gives +3.0 ± 4.6, or +0.6522 standard deviations. The [APS erratum](https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.114.239902) supplies missing GeV units on two Standard-Model Extension bounds. No optical data change. [Arithmetic and rest-frequency covariance sensitivity](values.txt) · [code](verify.py).

### Material recovered after the score

| Reading | Source and reduction | Residual in parts per billion |
|---|---|---:|
| 2003 | [Saathoff et al., Table I and p. 190403-4](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevLett.91.190403/fulltext#page=4). Divide the stated −278 ± 915 kHz difference by 512671443186 kHz. | −0.5423 ± 1.7848 |
| 2007 | [Reinhardt et al., p. 864, article copy](https://www.academia.edu/5256331/Test_of_relativistic_time_dilation_with_fast_optical_atomic_clocks_at_different_velocities). Square the ratio of the fast and slow geometric means, subtract one. This is one differential test. | −0.3074 ± 0.5337 |
| 2009 | [Novotny et al., Table I, article copy](https://modsys.narod.ru/Library/For_Stat/Novotny_C_1.pdf#page=4). Multiply the two laser frequencies and divide by both rest frequencies, subtract one. | −156.64 ± 286.06 |

The 2007 and 2009 copies are hosted outside the primary source list. The 2007 comparison uses both beams and cannot supply two independent absolute values. Its coefficient interpretation requires the difference in squared speed labels. The 2003 denominator uncertainty is already included in the quoted difference to first order. The other supplemental estimates propagate printed errors independently. Shared laboratory, calibration and line uncertainties preclude treating these four discrepancies as independent evidence. No bounds were substituted for central values. [Recalculation](recovery.py) · [outputs](exploratory.txt).

Run Python 3.12 with the standard library. Compare the output of python verify.py to values.txt and python recovery.py to exploratory.txt. Rounding at the displayed precision is immaterial. All four published comparisons use external frequency standards. The benchmark gives no dynamical derivation of time.
