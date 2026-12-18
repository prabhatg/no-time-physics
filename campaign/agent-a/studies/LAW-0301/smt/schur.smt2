; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun h () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (> h 0.0))
(assert
 (>= (* h a) b))
(assert
 (> h 0.0))
(assert
 (let ((?x20 (/ b h)))
(> ?x20 a)))
(check-sat)
