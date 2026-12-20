; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (= y (- x)))
(assert
 (and (distinct y 0.0) true))
(check-sat)
