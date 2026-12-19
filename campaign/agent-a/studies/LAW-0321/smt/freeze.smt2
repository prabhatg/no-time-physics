; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= (/ 1.0 3.0) p))
(assert
 (= (/ 2.0 3.0) q))
(assert
 (= a 0.0))
(assert
 (= b 0.0))
(assert
 (= (* p a) (* q b)))
(check-sat)
