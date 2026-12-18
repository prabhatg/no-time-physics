; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (* x (- 1.0 x)) 0.0))
(assert
 (and (distinct x 0.0) true))
(assert
 (and (distinct x 1.0) true))
(check-sat)
