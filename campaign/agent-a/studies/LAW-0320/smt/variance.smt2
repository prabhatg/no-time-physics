; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun q () Real)
(assert
 (= x (+ y z)))
(assert
 (and (distinct (- (* (* q q) x) (* (* q q) y)) (* (* q q) z)) true))
(check-sat)
