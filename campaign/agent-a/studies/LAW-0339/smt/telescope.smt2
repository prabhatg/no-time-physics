; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(declare-fun x () Real)
(assert
 (and (distinct (+ (* (- x y) v) (* (- u v) x)) (- (* x u) (* y v))) true))
(check-sat)
