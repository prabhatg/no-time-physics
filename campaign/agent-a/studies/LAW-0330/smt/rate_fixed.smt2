; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (> a 0.0))
(assert
 (> x 0.0))
(assert
 (let ((?x33 (* a x)))
(= ?x33 (* (* 2.0 a) x))))
(check-sat)
