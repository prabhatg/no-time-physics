; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (= (* (* 2.0 x) x) 3.0))
(assert
 (let ((?x66 (^ x 4.0)))
(let ((?x25 (* 2.0 ?x66)))
(> ?x25 3.0))))
(check-sat)
