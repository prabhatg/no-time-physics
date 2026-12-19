; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun u () Real)
(declare-fun z () Real)
(declare-fun v () Real)
(assert
 (> k 0.0))
(assert
 (let ((?x1844 (* u u)))
 (let ((?x287 (* v z)))
 (> ?x287 ?x1844))))
(assert
 (>= (+ (* (* (- k) v) z) (* (* u k) u)) 0.0))
(check-sat)
