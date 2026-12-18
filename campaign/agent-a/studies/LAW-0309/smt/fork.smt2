; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (* 7.0 x) 1.0))
(assert
 (<= (* (* 107.0 x) x) 2.0))
(check-sat)
