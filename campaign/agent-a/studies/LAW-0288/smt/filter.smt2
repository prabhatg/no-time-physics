; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (+ (+ x y) t) 0.0))
(assert
 (= y 0.0))
(assert
 (= t 0.0))
(assert
 (and (distinct x 0.0) true))
(check-sat)
