; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (>= t 0.0))
(assert
 (and (distinct (* (+ (* x y) (* t x)) y) (* (* (+ y t) x) y)) true))
(check-sat)
