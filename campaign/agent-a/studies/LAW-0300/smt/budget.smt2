; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= (/ 27.0 80.0) x))
(assert
 (> (/ 153.0 20.0) (- 9.0 (* 4.0 x))))
(check-sat)
