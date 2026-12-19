; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> a 0.0))
(assert
 (= (* (* a x) x) (* (* a y) y)))
(assert
 (and (distinct x y) true))
(check-sat)
