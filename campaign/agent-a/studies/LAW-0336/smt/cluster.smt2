; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(assert
 (> (* k 1000000000000000000000000.0) 1.0))
(assert
 (< (* k 1000000000000000000000000000000000000000.0) 2.0))
(check-sat)
