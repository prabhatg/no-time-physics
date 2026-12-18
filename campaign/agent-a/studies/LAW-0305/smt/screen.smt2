; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (= (* (* 2.0 x) x) 1.0))
(assert
 (or (<= x (/ 7071.0 10000.0)) (>= x (/ 442.0 625.0))))
(check-sat)
