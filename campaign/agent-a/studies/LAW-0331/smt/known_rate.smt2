; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (> x 0.0))
(assert
 (> y x))
(assert
 (let ((?x77 (* a y)))
(let ((?x152 (* a x)))
(= ?x152 ?x77))))
(check-sat)
