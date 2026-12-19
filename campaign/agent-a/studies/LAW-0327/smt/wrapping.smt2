; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(assert
 (= (/ 1.0 8.0) x))
(assert
 (= y (+ x 2.0)))
(assert
 (= t 1.0))
(assert
 (> y t))
(assert
 (< x t))
(assert
 (= (- y 2.0) x))
(check-sat)
