; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (>= a 0.0))
(assert
 (> (/ 1.0 9.0) a))
(assert
 (<= (* 5.0 (- 1.0 a)) (* 4.0 (+ 1.0 a))))
(check-sat)
