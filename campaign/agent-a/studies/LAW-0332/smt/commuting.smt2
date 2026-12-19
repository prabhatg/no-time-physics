; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun g () Real)
(declare-fun a () Real)
(assert
 (= x y))
(assert
 (> g 0.0))
(assert
 (= (* g x) (* g y)))
(assert
 (and (distinct a 0.0) true))
(check-sat)
