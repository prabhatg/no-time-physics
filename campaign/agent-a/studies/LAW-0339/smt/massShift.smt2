; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun v () Real)
(assert
 (> r 0.0))
(assert
 (> v 0.0))
(assert
 (= (* (* 2.0 r) v) 1.0))
(assert
 (let ((?x51 (* r v)))
(and (distinct (/ 1.0 2.0) ?x51) true)))
(check-sat)
