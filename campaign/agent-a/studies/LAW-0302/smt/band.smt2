; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (/ a 10000.0) (/ b 100.0)))
(assert
 (let ((?x95 (* 100.0 b)))
(and (distinct a ?x95) true)))
(check-sat)
