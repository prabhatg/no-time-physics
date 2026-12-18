; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (>= a (- (/ 41.0 2500000.0))))
(assert
 (<= b (- (/ 49.0 2000000.0))))
(assert
 (>= (/ 1.0 125000.0) (- a b)))
(check-sat)
