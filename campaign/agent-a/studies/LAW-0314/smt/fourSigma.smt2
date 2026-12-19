; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (> (/ 9.0 25.0) a))
(assert
 (<= (* 17.0 (- 1.0 a)) (* 8.0 (+ 1.0 a))))
(check-sat)
