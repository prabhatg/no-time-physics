; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (>= (/ 3.0 10.0) x))
(assert
 (let ((?x124 (* x x)))
 (let ((?x129 (* 1200.0 y)))
 (= ?x129 ?x124))))
(assert
 (let ((?x98 (* 40000.0 y)))
(> ?x98 3.0)))
(check-sat)
