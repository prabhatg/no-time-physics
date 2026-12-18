; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (* 5.0 (^ (- (* 2.0 x) 1.0) 2.0)) 9.0))
(assert
 (or (= x 0.0) (= x 1.0)))
(check-sat)
