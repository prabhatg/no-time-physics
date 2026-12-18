; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun w () Real)
(declare-fun b () Real)
(assert
 (> k 0.0))
(assert
 (> w 0.0))
(assert
 (< b (* k w)))
(assert
 (>= (- (* (* 2.0 k) b) (* (* (* 2.0 k) k) w)) 0.0))
(check-sat)
