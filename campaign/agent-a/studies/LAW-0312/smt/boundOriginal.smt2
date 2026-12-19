; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (* 6.0 x) 1.0))
(assert
 (< (- (* 173.0 (^ x 3.0)) (* 172.0 (^ x 4.0))) 1.0))
(check-sat)
