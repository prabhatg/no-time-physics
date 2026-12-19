; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (= (* 10000.0 x) 1.0))
(assert
 (let ((?x83 (* 100.0 x)))
 (< ?x83 1.0)))
(assert
 (let ((?x85 (* 20000.0 x)))
(> ?x85 1.0)))
(check-sat)
