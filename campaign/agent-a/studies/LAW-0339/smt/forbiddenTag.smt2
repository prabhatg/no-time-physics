; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(assert
 (> r 1.0))
(assert
 (= x 0.0))
(assert
 (= y 0.0))
(assert
 (> u 0.0))
(assert
 (< (+ (* r (+ (* x x) (* y y))) (* (- 1.0 r) u)) 0.0))
(check-sat)
