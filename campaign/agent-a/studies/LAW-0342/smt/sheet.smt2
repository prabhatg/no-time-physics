; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> m 0.0))
(assert
 (<= (* m 100000000.0) 2.0))
(assert
 (<= (+ (* a a) (* b b)) 4.0))
(assert
 (= (+ (^ (+ 1.0 (* m a)) 2.0) (^ (* m b) 2.0)) 0.0))
(check-sat)
