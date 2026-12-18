; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (- (* a a) (* b b)) 25.0))
(assert
 (= (* (* 2.0 a) b) 4.0))
(assert
 (> b 0.0))
(check-sat)
