; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (> y x))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x102 (* b (^ y 4.0))))
(let ((?x59 (* a (^ x 4.0))))
(= ?x59 ?x102))))
(check-sat)
