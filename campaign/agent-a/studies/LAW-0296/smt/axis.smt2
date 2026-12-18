; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= x 1.0))
(assert
 (and (distinct (- 1.0 (^ x 6.0)) 0.0) true))
(check-sat)
