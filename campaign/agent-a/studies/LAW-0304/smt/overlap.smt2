; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (<= x 1.0))
(assert
 (= (/ 135.0 256.0) (* (^ (- 1.0 x) 3.0) (+ 1.0 x))))
(assert
 (and (distinct (/ 1.0 4.0) x) true))
(check-sat)
