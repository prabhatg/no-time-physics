; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (= (* (* a x) x) (* (* a y) y)))
(assert
 (and (distinct x y) true))
(check-sat)
