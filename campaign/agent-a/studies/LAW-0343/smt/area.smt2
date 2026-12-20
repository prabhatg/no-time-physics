; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (* x y) 1.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (and (distinct x y) true))
(check-sat)
