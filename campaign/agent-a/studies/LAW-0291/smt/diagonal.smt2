; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (and (distinct x y) true))
(assert
 (let ((?x24 (* a y)))
 (= (* x a) ?x24)))
(assert
 (and (distinct a 0.0) true))
(check-sat)
