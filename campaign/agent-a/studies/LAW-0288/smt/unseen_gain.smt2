; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= x 1.0))
(assert
 (= y (/ 1.0 4.0)))
(assert
 (= (* (* a a) x) (* (* b b) y)))
(assert
 (and (distinct x y) true))
(check-sat)
