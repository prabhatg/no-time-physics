; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= (* x b) (* y a)))
(assert
 (= (* x a) (* y b)))
(assert
 (or (and (distinct x y) true) (and (distinct a b) true)))
(check-sat)
