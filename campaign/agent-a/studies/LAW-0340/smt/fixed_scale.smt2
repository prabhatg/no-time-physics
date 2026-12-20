; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (<= x 1.0))
(assert
 (>= (^ x 5.0) 100000000000000000000000.0))
(check-sat)
