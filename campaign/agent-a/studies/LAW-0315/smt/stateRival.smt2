; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (< x 2.0))
(assert
 (> x 0.0))
(assert
 (= (+ (^ (- 1.0 x) 2.0) 1.0) 2.0))
(check-sat)
