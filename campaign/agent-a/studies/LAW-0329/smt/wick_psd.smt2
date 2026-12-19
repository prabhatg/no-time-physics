; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (= x (* (* 2.0 a) a)))
(assert
 (< x 0.0))
(check-sat)
