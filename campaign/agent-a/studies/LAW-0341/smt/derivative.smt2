; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (and (distinct (* (- 1.0 (/ t 6.0)) (- 3.0 (/ t 2.0))) (/ (^ (- t 6.0) 2.0) 12.0)) true))
(check-sat)
