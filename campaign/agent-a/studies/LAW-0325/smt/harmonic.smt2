; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(assert
 (>= q 0.0))
(assert
 (< q 1.0))
(assert
 (> (+ (+ (+ 1.0 q) (^ q 2.0)) (^ q 3.0)) (/ 1.0 (- 1.0 q))))
(check-sat)
