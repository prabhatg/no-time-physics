; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (>= a (- 1.0)))
(assert
 (<= a 1.0))
(assert
 (= (/ 1.0 10.0) b))
(assert
 (> (/ 4.0 5.0) (+ (- 1.0 b) (* b a))))
(check-sat)
