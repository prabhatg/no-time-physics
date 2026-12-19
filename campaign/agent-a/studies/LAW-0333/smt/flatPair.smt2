; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x150 (+ a b)))
 (= (/ 1.0 2.0) ?x150)))
(assert
 (> a b))
(assert
 (>= (/ 1.0 4.0) a))
(check-sat)
