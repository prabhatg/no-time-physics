; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (>= (* a 10000000000.0) (- 12553207.0)))
(assert
 (= a 0.0))
(check-sat)
