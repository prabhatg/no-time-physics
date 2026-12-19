; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (/ 1.0 4.0) x))
(assert
 (let ((?x94 (* x x)))
(= (^ (- x (/ 1.0 2.0)) 2.0) ?x94)))
(check-sat)
