; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (> y x))
(assert
 (= (* x (^ (+ x 1.0) 3.0)) (* 64.0 (+ (* 3.0 x) 4.0))))
(assert
 (= (* y (^ (+ y 1.0) 3.0)) (* 64.0 (+ (* 3.0 y) 4.0))))
(check-sat)
