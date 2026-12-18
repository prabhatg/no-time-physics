; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= x 1.0))
(assert
 (< (+ (- (* (* 32.0 x) x) (* 193.0 x)) 8.0) 0.0))
(assert
 (< (+ (- (* (* 168.0 x) x) (* 451.0 x)) 16.0) 0.0))
(check-sat)
