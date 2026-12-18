; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun p () Real)
(declare-fun s () Real)
(assert
 (> t 0.0))
(assert
 (> p 0.0))
(assert
 (let ((?x74 (* (* 2.0 t) p)))
 (>= ?x74 1.0)))
(assert
 (>= s 0.0))
(assert
 (>= (- s (* (* (* 2.0 t) p) (+ p s))) 0.0))
(check-sat)
