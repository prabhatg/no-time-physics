; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 1563000000.0))
(assert
 (<= y 1000000000.0))
(assert
 (> y 0.0))
(assert
 (< x y))
(check-sat)
