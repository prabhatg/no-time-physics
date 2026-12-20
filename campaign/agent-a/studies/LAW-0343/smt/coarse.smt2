; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(assert
 (= (/ 1.0 12.0) p))
(assert
 (= (* p x) (- 1.0 p)))
(assert
 (> (/ 1.0 100.0) x))
(check-sat)
