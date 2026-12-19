; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (* a a) (* b b)) 1.0))
(assert
 (and (distinct b 0.0) true))
(assert
 (let ((?x520 (* a a)))
(= ?x520 1.0)))
(check-sat)
