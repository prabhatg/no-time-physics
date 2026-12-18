; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun c () Real)
(assert
 (>= t 2.0))
(assert
 (<= c 1.0))
(assert
 (< (- (+ 1.0 (* t t)) (* (* 2.0 t) c)) 1.0))
(check-sat)
