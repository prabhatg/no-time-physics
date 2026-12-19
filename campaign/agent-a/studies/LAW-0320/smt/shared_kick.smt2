; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (or (>= (^ (- a b) 2.0) (+ (* a a) (* b b))) (<= (^ (+ a b) 2.0) (+ (* a a) (* b b)))))
(check-sat)
