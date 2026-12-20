; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (= t 8.0))
(assert
 (< (* (- 1.0 (/ t 12.0)) (- 3.0 (/ t 2.0))) 0.0))
(check-sat)
