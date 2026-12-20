; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun x () Real)
(assert
 (< c (- 1.0)))
(assert
 (< x (- 1.0)))
(assert
 (= (+ (- (* x x) (* (* 2.0 c) x)) 1.0) 0.0))
(check-sat)
