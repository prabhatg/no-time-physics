; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (<= x 2.0))
(assert
 (or (> x 2.0) (> x (+ (* 1.0 x) 2.0)) (> x (+ (/ (* 9.0 x) 4.0) 2.0))))
(check-sat)
