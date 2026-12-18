; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (= (* z (+ x y)) 6.0))
(assert
 (let ((?x77 (* z x)))
(>= ?x77 6.0)))
(check-sat)
