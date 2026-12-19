; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= a 2.0))
(assert
 (= b 1.0))
(assert
 (= (* x a) (* y b)))
(assert
 (and (distinct x y) true))
(check-sat)
