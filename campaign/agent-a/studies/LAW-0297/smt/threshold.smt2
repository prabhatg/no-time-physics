; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (+ (- (* (* 240.0 x) x) (* 160.0 x)) 15.0) 0.0))
(assert
 (>= x 0.0))
(assert
 (>= (/ 1.0 4.0) x))
(assert
 (or (>= (/ 14.0 125.0) x) (<= (/ 113.0 1000.0) x)))
(check-sat)
