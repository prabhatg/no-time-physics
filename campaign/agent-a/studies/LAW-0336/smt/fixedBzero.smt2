; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x (- (/ 1309.0 1000000.0))))
(assert
 (<= x (/ 231.0 1000000.0)))
(assert
 (= x 0.0))
(check-sat)
