; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun g () Real)
(assert
 (= (+ x y) 1.0))
(assert
 (and (distinct (+ (* g x) (* g y)) g) true))
(check-sat)
