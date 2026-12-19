; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= p 1.0))
(assert
 (= q 1.0))
(assert
 (= (* p q) 1.0))
(assert
 (and (distinct x y) true))
(check-sat)
