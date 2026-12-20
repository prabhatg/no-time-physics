; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (and (distinct a 0.0) true))
(assert
 (= (* a x) (* a y)))
(assert
 (and (distinct x y) true))
(check-sat)
