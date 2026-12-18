; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (and (distinct x y) true))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x79 (* b (^ y 4.0))))
(let ((?x68 (* a (^ x 4.0))))
(= ?x68 ?x79))))
(check-sat)
