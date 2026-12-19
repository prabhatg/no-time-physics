; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun s () Real)
(assert
 (and (distinct (- (+ s x) (+ s y)) (- x y)) true))
(check-sat)
