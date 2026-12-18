; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun t () Real)
(assert
 (> n 0.0))
(assert
 (> t 0.0))
(assert
 (let ((?x174 (* n t)))
(and (distinct ?x174 (* (* 2.0 n) (/ t 2.0))) true)))
(check-sat)
