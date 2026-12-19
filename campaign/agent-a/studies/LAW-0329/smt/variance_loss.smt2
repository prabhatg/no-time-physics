; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= p 0.0))
(assert
 (<= p 1.0))
(assert
 (< (+ (* (* p x) x) (* (* (- 1.0 p) y) y)) (^ (+ (* p x) (* (- 1.0 p) y)) 2.0)))
(check-sat)
