; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun x () Real)
(assert
 (>= r (- (/ 41.0 1000000.0))))
(assert
 (<= r (/ 237.0 100000.0)))
(assert
 (<= x (- (/ 267.0 100000.0))))
(assert
 (= x r))
(check-sat)
