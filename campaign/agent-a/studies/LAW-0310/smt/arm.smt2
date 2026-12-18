; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= (- 1.0 (* (* 2.0 x) x)) 0.0))
(assert
 (let ((?x111 (* x x)))
(> ?x111 (/ 1.0 2.0))))
(check-sat)
