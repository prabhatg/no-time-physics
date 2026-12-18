; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (and (distinct x 2.0) true))
(assert
 (<= (* x (^ (- 2.0 x) 2.0)) 0.0))
(check-sat)
