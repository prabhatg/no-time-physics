; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(assert
 (> x u))
(assert
 (> u 0.0))
(assert
 (> c 0.0))
(assert
 (<= (+ 1.0 (/ (* (* c x) u) (- x u))) 0.0))
(check-sat)
