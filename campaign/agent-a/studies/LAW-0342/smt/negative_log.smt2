; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (* 2.0 a) b) 2.0))
(assert
 (let ((?x29 (+ a b)))
(< ?x29 0.0)))
(check-sat)
