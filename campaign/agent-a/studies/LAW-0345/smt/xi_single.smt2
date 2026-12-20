; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun r () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (> r 0.0))
(assert
 (= (+ x (/ r 6.0)) (+ y (/ r 2.0))))
(assert
 (and (distinct x y) true))
(check-sat)
