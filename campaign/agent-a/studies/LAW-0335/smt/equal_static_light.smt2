; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun a () Real)
(assert
 (>= y 0.0))
(assert
 (>= z 0.0))
(assert
 (= (+ (+ a y) z) (+ a (/ (* 3.0 y) 4.0))))
(assert
 (let ((?x60 (+ y z)))
(> ?x60 0.0)))
(check-sat)
