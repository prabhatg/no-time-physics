; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (= (* 2.0 (^ x 4.0)) 1.0))
(assert
 (or (<= x (/ 1051.0 1250.0)) (>= x (/ 841.0 1000.0))))
(check-sat)
