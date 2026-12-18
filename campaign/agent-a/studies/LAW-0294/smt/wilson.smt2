; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(assert
 (> u 0.0))
(assert
 (<= (* 4.0 u) 1.0))
(assert
 (> (* (* 64.0 u) (- (/ 1.0 4.0) u)) 1.0))
(check-sat)
