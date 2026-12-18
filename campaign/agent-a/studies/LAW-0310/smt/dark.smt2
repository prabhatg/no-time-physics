; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(assert
 (= (* 2.0 p) 1.0))
(assert
 (= x (* p 0.0)))
(assert
 (= x 0.0))
(check-sat)
