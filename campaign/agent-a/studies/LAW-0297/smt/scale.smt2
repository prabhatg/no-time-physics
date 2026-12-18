; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (let ((?x140 (^ x 4.0)))
(= ?x140 (/ (^ y 4.0) 16.0))))
(check-sat)
