; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun a () Real)
(assert
 (= (* p p) 1.0))
(assert
 (= p q))
(assert
 (= (* p a) (* (- a) q)))
(assert
 (and (distinct a 0.0) true))
(check-sat)
