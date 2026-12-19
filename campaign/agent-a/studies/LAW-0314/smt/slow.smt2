; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 1.0 4.0) x))
(assert
 (= y 1.0))
(assert
 (> (- 1.0 x) 0.0))
(assert
 (let ((?x56 (* x y)))
(> ?x56 0.0)))
(check-sat)
