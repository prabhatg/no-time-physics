; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun k () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= m 64.0))
(assert
 (= k (/ 1.0 8.0)))
(assert
 (>= (* (* 4.0 a) b) (* (* m k) k)))
(assert
 (= a (/ 1.0 2.0)))
(assert
 (= b 1.0))
(check-sat)
