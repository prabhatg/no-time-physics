; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (>= (/ 27.0 80.0) a))
(assert
 (> (/ 153.0 20.0) (- 9.0 (* 4.0 a))))
(check-sat)
