; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 1.0))
(assert
 (= b 0.0))
(assert
 (= x 0.0))
(assert
 (let ((?x117 (* b x)))
 (let ((?x67 (* a x)))
 (= ?x67 ?x117))))
(assert
 (> y 0.0))
(assert
 (and (distinct (* y a) (* y b)) true))
(check-sat)
