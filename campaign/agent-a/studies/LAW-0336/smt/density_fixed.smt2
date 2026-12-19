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
 (> a 0.0))
(assert
 (let ((?x52 (* a (^ y 4.0))))
(let ((?x25 (* a (^ x 4.0))))
(= ?x25 ?x52))))
(check-sat)
