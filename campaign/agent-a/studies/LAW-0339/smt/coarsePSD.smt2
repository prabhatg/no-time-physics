; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun u () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= r 0.0))
(assert
 (<= r 1.0))
(assert
 (>= u 0.0))
(assert
 (< (+ (* r (+ (* x x) (* y y))) (* (- 1.0 r) u)) 0.0))
(check-sat)
