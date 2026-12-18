; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= a b))
(assert
 (let ((?x65 (* 100.0 a)))
(= ?x65 b)))
(check-sat)
