; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun z () Real)
(declare-fun v () Real)
(declare-fun k () Real)
(assert
 (let ((?x67 (* u u)))
 (let ((?x80 (* v z)))
 (> ?x80 ?x67))))
(assert
 (> k 0.0))
(assert
 (>= (+ (* (* (- k) v) z) (* (* k u) u)) 0.0))
(check-sat)
