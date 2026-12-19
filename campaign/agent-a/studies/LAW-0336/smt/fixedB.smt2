; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x (- (/ 1309.0 1000000.0))))
(assert
 (<= x (/ 231.0 1000000.0)))
(assert
 (< y (- (/ 267.0 100000.0))))
(assert
 (= x y))
(check-sat)
