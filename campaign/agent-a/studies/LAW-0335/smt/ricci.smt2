; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (= (* 10.0 x) 1.0))
(assert
 (= y (^ (+ 1.0 (/ x 2.0)) 2.0)))
(assert
 (> y (/ 11.0 10.0)))
(check-sat)
