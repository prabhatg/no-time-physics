; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= x (- 1.0)))
(assert
 (= (* x x) 1.0))
(assert
 (and (distinct x 1.0) true))
(check-sat)
