; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(assert
 (= p 0.0))
(assert
 (= q 1.0))
(assert
 (= x 2.0))
(assert
 (= (* p q) 0.0))
(assert
 (> x q))
(check-sat)
