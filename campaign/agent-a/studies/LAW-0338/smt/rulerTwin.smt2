; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= (* x a) 1.0))
(assert
 (= (* y b) 1.0))
(assert
 (and (distinct x y) true))
(assert
 (and (distinct a b) true))
(check-sat)
