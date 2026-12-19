; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun e () Real)
(declare-fun h () Real)
(assert
 (>= y 0.0))
(assert
 (let ((?x69 (+ h e)))
 (>= ?x69 (+ a (/ (* 3.0 y) 4.0)))))
(assert
 (let ((?x69 (+ h e)))
(> a ?x69)))
(check-sat)
