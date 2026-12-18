; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(assert
 (> x 0.0))
(assert
 (> y x))
(assert
 (> t 0.0))
(assert
 (<= (^ (+ y t) 6.0) (^ (+ x t) 6.0)))
(check-sat)
