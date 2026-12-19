; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= (/ 12001.0 1000.0) x))
(assert
 (<= (/ 349.0 25.0) y))
(assert
 (= x y))
(check-sat)
