; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun q () Real)
(declare-fun m () Real)
(assert
 (= a 4.0))
(assert
 (= q 1.0))
(assert
 (= m 1.0))
(assert
 (= (/ (* (* a q) q) 2.0) (+ (/ (* a (^ (- q 1.0) 2.0)) 2.0) (* 2.0 m))))
(check-sat)
