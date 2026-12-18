; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (and (distinct x 0.0) true))
(assert
 (>= (* (- x) x) 0.0))
(check-sat)
