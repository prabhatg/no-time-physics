; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (let ((?x42 (* 3.0 y)))
 (= ?x42 x)))
(assert
 (let ((?x42 (* 3.0 y)))
(>= ?x42 1.0)))
(check-sat)
