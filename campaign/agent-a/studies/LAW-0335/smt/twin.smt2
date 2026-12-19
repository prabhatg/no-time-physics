; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= (* 4.0 a) 1.0))
(assert
 (= (* 2.0 b) 1.0))
(assert
 (let ((?x113 (* b x)))
 (let ((?x71 (* a y)))
 (= ?x71 ?x113))))
(assert
 (and (distinct (* (+ a 1.0) y) (* (+ b 1.0) x)) true))
(check-sat)
