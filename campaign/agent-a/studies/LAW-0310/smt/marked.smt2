; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(assert
 (= p (/ 1.0 2.0)))
(assert
 (= x (* p 2.0)))
(assert
 (= x 0.0))
(check-sat)
