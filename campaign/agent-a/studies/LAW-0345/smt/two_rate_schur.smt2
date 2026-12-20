; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (and (distinct y 0.0) true))
(assert
 (= (* b (- (* a x) (* y y))) (* a (- (* b x) (* y y)))))
(check-sat)
