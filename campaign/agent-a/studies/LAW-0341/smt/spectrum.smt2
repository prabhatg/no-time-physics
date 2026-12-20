; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= a 1.0))
(assert
 (let ((?x51 (* 6.0 y)))
 (= ?x51 (* a x))))
(assert
 (and (distinct y 0.0) true))
(assert
 (= x 0.0))
(check-sat)
