; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ a (/ b 2.0)) 1.0))
(assert
 (let ((?x29 (+ a b)))
 (> ?x29 0.0)))
(assert
 (= a 1.0))
(check-sat)
