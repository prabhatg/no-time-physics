; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (= t 2.0))
(assert
 (> r 0.0))
(assert
 (> s 0.0))
(assert
 (and (distinct r s) true))
(assert
 (let ((?x71 (* s (^ t 4.0))))
(= r ?x71)))
(check-sat)
