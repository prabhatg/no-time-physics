; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(assert
 (>= k (/ 19.0 1000.0)))
(assert
 (<= (* k 10000000000000000000000000000000000000000000000000000000000000.0) 1.0))
(check-sat)
