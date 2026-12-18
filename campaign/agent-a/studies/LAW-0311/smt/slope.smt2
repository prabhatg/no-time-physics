; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(assert
 (>= t b))
(assert
 (let ((?x42 (* 6.0 (- t b))))
 (<= x ?x42)))
(assert
 (let ((?x42 (* 6.0 (- t b))))
(> (ite (> x 0.0) x 0.0) ?x42)))
(check-sat)
