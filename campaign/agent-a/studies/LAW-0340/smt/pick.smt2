; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(assert
 (> y 0.0))
(assert
 (> t 0.0))
(assert
 (<= (- (* y (+ x t)) (* x y)) 0.0))
(check-sat)
