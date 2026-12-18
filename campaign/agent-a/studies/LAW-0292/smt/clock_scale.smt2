; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun t () Real)
(declare-fun y () Real)
(declare-fun s () Real)
(assert
 (> x 0.0))
(assert
 (> t 0.0))
(assert
 (let ((?x82 (* 2.0 x)))
 (= y ?x82)))
(assert
 (let ((?x115 (* 2.0 s)))
 (= ?x115 t)))
(assert
 (let ((?x43 (* x t)))
 (let ((?x21 (* y s)))
 (= ?x21 ?x43))))
(assert
 (and (distinct y x) true))
(check-sat)
