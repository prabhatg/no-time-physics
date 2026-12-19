; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= p 1.0))
(assert
 (= q 2.0))
(assert
 (= x 2.0))
(assert
 (= y 1.0))
(assert
 (= (* p x) (* q y)))
(assert
 (and (distinct p q) true))
(check-sat)
