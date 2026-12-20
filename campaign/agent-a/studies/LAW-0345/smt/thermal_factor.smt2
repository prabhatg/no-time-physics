; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (> a b))
(assert
 (> b 0.0))
(assert
 (> x 0.0))
(assert
 (= (* a x) (* b x)))
(check-sat)
