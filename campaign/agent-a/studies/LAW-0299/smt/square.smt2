; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (< (- (* (* a b) b) (* (* 2.0 b) c)) (/ (* (- c) c) a)))
(check-sat)
