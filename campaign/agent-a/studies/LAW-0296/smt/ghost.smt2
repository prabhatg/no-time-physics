; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (+ (- (* x x) (* 16.0 x)) 33.0) 0.0))
(assert
 (> x 8.0))
(assert
 (<= (- (* 2.0 x) 16.0) 0.0))
(check-sat)
