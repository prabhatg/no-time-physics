; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= x y))
(assert
 (> x 0.0))
(assert
 (> (* 2.0 (- x y)) 0.0))
(check-sat)
