; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (* x 10000000000000000000000000000.0) 107.0))
(assert
 (> x 0.0))
(assert
 (< (* x 10000000000000000000000000.0) 1.0))
(check-sat)
