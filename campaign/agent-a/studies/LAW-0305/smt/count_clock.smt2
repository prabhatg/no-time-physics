; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (= (* 2.0 (^ x 4.0)) 1.0))
(assert
 (or (<= x (/ 84089.0 100000.0)) (>= x (/ 8409.0 10000.0))))
(check-sat)
