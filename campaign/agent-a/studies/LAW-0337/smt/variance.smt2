; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun m () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> t 0.0))
(assert
 (> m 0.0))
(assert
 (= (* (^ (* t m) 2.0) a) (* t x)))
(assert
 (= (* (* m m) b) x))
(assert
 (and (distinct (* t a) b) true))
(check-sat)
