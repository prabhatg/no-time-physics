; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (> y x))
(assert
 (<= (* y (+ 1.0 x)) (* x (+ 1.0 y))))
(check-sat)
