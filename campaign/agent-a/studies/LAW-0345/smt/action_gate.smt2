; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 8.0))
(assert
 (<= (* (^ x 4.0) y) 2442.0))
(assert
 (>= (* 5.0 y) 3.0))
(check-sat)
