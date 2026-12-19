; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x (- (/ 2369.0 1000000.0))))
(assert
 (<= x (- (/ 497.0 1000000.0))))
(assert
 (< y (- (/ 267.0 100000.0))))
(assert
 (= x y))
(check-sat)
