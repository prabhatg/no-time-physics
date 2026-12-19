; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= p (/ 1.0 4.0)))
(assert
 (= q (/ 3.0 4.0)))
(assert
 (= (* p (- 1.0 p)) (* q (- 1.0 q))))
(check-sat)
