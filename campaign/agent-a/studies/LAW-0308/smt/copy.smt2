; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun s () Real)
(assert
 (and (distinct c 0.0) true))
(assert
 (let ((?x94 (* c s)))
 (= c ?x94)))
(assert
 (and (distinct s 1.0) true))
(check-sat)
