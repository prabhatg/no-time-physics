; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> w 0.0))
(assert
 (> z 0.0))
(assert
 (and (distinct x y) true))
(assert
 (= (* (+ w z) (+ (* (* w x) x) (* (* z y) y))) (^ (+ (* w x) (* z y)) 2.0)))
(check-sat)
