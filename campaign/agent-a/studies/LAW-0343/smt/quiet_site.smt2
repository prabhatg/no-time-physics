; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun z () Real)
(declare-fun y () Real)
(assert
 (let ((?x82 (* x x)))
 (>= (* (* 4.0 y) z) ?x82)))
(assert
 (>= y 0.0))
(assert
 (>= z 0.0))
(assert
 (> x 0.0))
(assert
 (let ((?x78 (+ y z)))
(< ?x78 x)))
(check-sat)
