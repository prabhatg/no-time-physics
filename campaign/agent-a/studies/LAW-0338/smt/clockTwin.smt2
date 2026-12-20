; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun t () Real)
(declare-fun y () Real)
(declare-fun v () Real)
(assert
 (> x 0.0))
(assert
 (> t 0.0))
(assert
 (= (* (* x t) t) 1.0))
(assert
 (> y 0.0))
(assert
 (> v 0.0))
(assert
 (= (* (* y v) v) 1.0))
(assert
 (and (distinct x y) true))
(assert
 (and (distinct t v) true))
(check-sat)
