; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun w () Real)
(assert
 (= (+ (+ x y) z) 0.0))
(assert
 (and (distinct (+ (+ (* x w) (* y w)) (* z w)) 0.0) true))
(check-sat)
