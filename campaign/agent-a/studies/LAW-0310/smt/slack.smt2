; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(assert
 (= p (/ 1.0 4.0)))
(assert
 (<= (^ (* 2.0 p) 2.0) (^ (- 1.0 (* 2.0 p)) 2.0)))
(check-sat)
