; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (> y x))
(assert
 (= a 0.0))
(assert
 (let ((?x138 (* y a)))
(let ((?x121 (* x a)))
(= ?x121 ?x138))))
(check-sat)
