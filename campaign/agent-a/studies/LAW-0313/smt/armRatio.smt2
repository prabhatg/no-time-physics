; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (> y x))
(assert
 (>= (* (+ y 8.0) (^ (+ x 2.0) 2.0)) (* (+ x 8.0) (^ (+ y 2.0) 2.0))))
(check-sat)
