; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun t () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun f () Real)
(assert
 (= k 5.0))
(assert
 (= (/ 1.0 5.0) t))
(assert
 (= a 5.0))
(assert
 (= b 5.0))
(assert
 (= f 1.0))
(assert
 (< (* (- (* k a) f) (- (* t b) f)) 16.0))
(check-sat)
