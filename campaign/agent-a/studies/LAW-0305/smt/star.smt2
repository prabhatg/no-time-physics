; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun a () Real)
(declare-fun k () Real)
(declare-fun b () Real)
(assert
 (= m 64.0))
(assert
 (= a (/ 1.0 2.0)))
(assert
 (= k 1.0))
(assert
 (>= (* (* 4.0 a) b) (* (* m k) k)))
(assert
 (< b 32.0))
(check-sat)
