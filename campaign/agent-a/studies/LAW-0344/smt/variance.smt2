; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(assert
 (> p 0.0))
(assert
 (>= p 1000000.0))
(assert
 (= (* p x) 1.0))
(assert
 (< (/ 1.0 1000000.0) x))
(check-sat)
