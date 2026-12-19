; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(assert
 (> p 0.0))
(assert
 (< p (/ 1.0 2.0)))
(assert
 (= (* 3.0 (^ (- 1.0 (* 2.0 p)) 2.0)) (* (* 2.0 p) (- 1.0 p))))
(check-sat)
