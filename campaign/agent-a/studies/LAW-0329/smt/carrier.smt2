; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (and (distinct x 0.0) true))
(assert
 (= y x))
(assert
 (> z 0.0))
(assert
 (= (* (* (* x x) z) z) 0.0))
(check-sat)
