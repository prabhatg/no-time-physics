; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> (* (* 2.0 (- x y)) 1000000000000000.0) (* 3.0 (+ x y))))
(check-sat)
