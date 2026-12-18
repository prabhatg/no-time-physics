; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> z y))
(assert
 (= (* (* x y) y) 1.0))
(assert
 (<= (* (* x z) z) 1.0))
(check-sat)
