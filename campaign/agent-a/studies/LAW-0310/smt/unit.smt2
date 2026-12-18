; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= x 1.0))
(assert
 (<= (* (* 2.0 x) x) 1.0))
(check-sat)
