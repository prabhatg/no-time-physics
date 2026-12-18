; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (< (+ (- (* (* 32.0 x) x) (* 193.0 x)) 8.0) 0.0))
(assert
 (<= (* x 24.0) 1.0))
(check-sat)
