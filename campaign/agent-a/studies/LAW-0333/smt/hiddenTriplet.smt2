; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun h () Real)
(assert
 (= a 1.0))
(assert
 (= b 8.0))
(assert
 (= (/ 1.0 64.0) h))
(assert
 (let ((?x114 (* a b)))
 (> ?x114 0.0)))
(assert
 (and (distinct (* (+ a h) b) (* a (+ b h))) true))
(check-sat)
