; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= p 1.0))
(assert
 (= q 3.0))
(assert
 (= x 3.0))
(assert
 (= y 1.0))
(assert
 (= (* p x) (* q y)))
(check-sat)
