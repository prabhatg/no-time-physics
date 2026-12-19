; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (let ((?x51 (* 32.0 a)))
 (= b ?x51)))
(assert
 (= a b))
(assert
 (and (distinct a 0.0) true))
(check-sat)
