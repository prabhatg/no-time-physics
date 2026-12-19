; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (> p 0.0))
(assert
 (> q 0.0))
(assert
 (= (* p 1.0) (* q (- 1.0 (* 6.0 (/ 1.0 3.0))))))
(check-sat)
