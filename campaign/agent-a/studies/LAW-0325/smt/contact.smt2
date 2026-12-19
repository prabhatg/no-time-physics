; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= p 1.0))
(assert
 (= q 0.0))
(assert
 (= a 0.0))
(assert
 (= b 1.0))
(assert
 (= (* p a) (* q b)))
(assert
 (and (distinct p q) true))
(check-sat)
