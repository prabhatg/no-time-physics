; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 1.0 2.0) x))
(assert
 (= y 1.0))
(assert
 (let ((?x106 (+ x y)))
 (= (/ 3.0 2.0) ?x106)))
(assert
 (let ((?x106 (+ x y)))
(> ?x106 1.0)))
(check-sat)
