; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(assert
 (= r 1.0))
(assert
 (= p 2.0))
(assert
 (= q 1.0))
(assert
 (= x 4.0))
(assert
 (= (* (* p p) r) (* (* q q) x)))
(check-sat)
