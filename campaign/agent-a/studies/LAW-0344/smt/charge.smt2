; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (let ((?x121 (* x a)))
 (= ?x121 (* a y))))
(assert
 (and (distinct a 0.0) true))
(assert
 (and (distinct x y) true))
(check-sat)
