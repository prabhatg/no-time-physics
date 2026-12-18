; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (<= c 1.0))
(assert
 (< (- (+ (* a a) (* b b)) (* (* (* 2.0 a) b) c)) (^ (- a b) 2.0)))
(check-sat)
