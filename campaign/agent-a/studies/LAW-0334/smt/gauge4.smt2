; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (> a 0.0))
(assert
 (let ((?x110 (^ x 4.0)))
 (let ((?x83 (* b ?x110)))
 (= ?x83 1.0))))
(assert
 (and (distinct (* (* b (^ x 4.0)) a) a) true))
(check-sat)
