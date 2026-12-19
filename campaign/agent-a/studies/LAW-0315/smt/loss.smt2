; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (let ((?x45 (* x x)))
(= ?x45 (/ (* y y) 4.0))))
(check-sat)
