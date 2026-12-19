; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> a 0.0))
(assert
 (let ((?x104 (* a (^ x 4.0))))
 (= (* (* 4.0 a) (^ y 4.0)) ?x104)))
(assert
 (let ((?x53 (* x x)))
(and (distinct (* (* 2.0 y) y) ?x53) true)))
(check-sat)
