; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun r () Real)
(assert
 (> t 0.0))
(assert
 (> r 0.0))
(assert
 (and (distinct t r) true))
(assert
 (let ((?x61 (^ r 5.0)))
(let ((?x106 (^ t 5.0)))
(= ?x106 ?x61))))
(check-sat)
