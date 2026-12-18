; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (< x y))
(assert
 (<= y 1.0))
(assert
 (<= (* (^ (- 1.0 x) 3.0) (+ 1.0 x)) (* (^ (- 1.0 y) 3.0) (+ 1.0 y))))
(check-sat)
