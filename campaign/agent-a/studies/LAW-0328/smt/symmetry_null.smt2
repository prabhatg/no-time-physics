; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (= b 0.0))
(assert
 (let ((?x82 (* b b)))
(>= ?x82 (* (* 2.0 a) a))))
(check-sat)
