; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun w () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (>= b 0.0))
(assert
 (<= b x))
(assert
 (> w 0.0))
(assert
 (>= (* (+ x b) y) w))
(assert
 (< (* (* 2.0 x) y) w))
(check-sat)
