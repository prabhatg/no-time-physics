; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= h 0.0))
(assert
 (< h 1.0))
(assert
 (<= x (+ y (* h x))))
(assert
 (> (* (- 1.0 h) x) y))
(check-sat)
