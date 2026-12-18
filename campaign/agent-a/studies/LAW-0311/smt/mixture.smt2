; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (and (distinct u v) true))
(assert
 (<= (* (* x (- 1.0 x)) (^ (- u v) 2.0)) 0.0))
(check-sat)
