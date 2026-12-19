; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x (/ 13.0 20.0)))
(assert
 (<= x (/ 21.0 25.0)))
(assert
 (>= x (/ 99.0 100.0)))
(check-sat)
