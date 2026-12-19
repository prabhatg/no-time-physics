; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 2.0))
(assert
 (= y 4.0))
(assert
 (= a 4.0))
(assert
 (= b 1.0))
(assert
 (= (* (* x x) a) (* (* y y) b)))
(assert
 (and (distinct a b) true))
(check-sat)
