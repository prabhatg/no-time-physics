; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun s () Real)
(declare-fun t () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> s 0.0))
(assert
 (> t 0.0))
(assert
 (= (* s x) (* t x)))
(assert
 (and (distinct (* s y) (* t y)) true))
(check-sat)
