; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun v () Real)
(assert
 (= p (/ 1.0 4.0)))
(assert
 (= q (- 1.0 p)))
(assert
 (= v (- 1.0 (* q q))))
(assert
 (= (* 9.0 (+ (* q q) v)) 9.0))
(check-sat)
