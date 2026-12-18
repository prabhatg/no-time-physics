; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= x 0.0))
(assert
 (= (* (* 6.0 x) x) (* (* 2.0 x) x)))
(check-sat)
