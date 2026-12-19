; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun s () Real)
(declare-fun k () Real)
(assert
 (let ((?x1265 (* x x)))
 (>= s ?x1265)))
(assert
 (>= k (- (* 2.0 s) 1.0)))
(assert
 (< k (- (* (* 2.0 x) x) 1.0)))
(check-sat)
