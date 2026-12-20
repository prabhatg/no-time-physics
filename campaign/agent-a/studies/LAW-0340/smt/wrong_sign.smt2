; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun t () Real)
(assert
 (= c 3.0))
(assert
 (= t 2.0))
(assert
 (< (+ 1.0 (* c (+ (- (* t t) (* 4.0 t)) 2.0))) 0.0))
(check-sat)
