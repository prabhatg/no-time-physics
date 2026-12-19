; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (let ((?x30 (* x y)))
 (> ?x30 0.0)))
(assert
 (let ((?x79 (+ x (^ x 3.0))))
(> ?x79 1.0)))
(check-sat)
