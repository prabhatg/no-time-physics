; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (let ((?x24 (* a y)))
 (= (* x a) ?x24)))
(assert
 (= a 2.0))
(check-sat)
