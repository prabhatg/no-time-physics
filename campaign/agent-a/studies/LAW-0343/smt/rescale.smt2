; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (and (distinct x y) true))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x75 (* b (^ y 4.0))))
(let ((?x62 (* a (^ x 4.0))))
(= ?x62 ?x75))))
(check-sat)
