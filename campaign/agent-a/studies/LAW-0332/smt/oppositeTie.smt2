; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= p 1.0))
(assert
 (= q (- 1.0)))
(assert
 (= (* p a) (* (- a) q)))
(assert
 (= a 1.0))
(assert
 (= x y))
(check-sat)
