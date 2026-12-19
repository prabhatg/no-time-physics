; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (* (* 2.0 x) x) 3.0))
(assert
 (= (* 2.0 (^ x 4.0)) 3.0))
(check-sat)
