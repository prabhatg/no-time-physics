; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun x () Real)
(declare-fun s () Real)
(declare-fun r () Real)
(assert
 (> c 0.0))
(assert
 (> x 0.0))
(assert
 (> s 0.0))
(assert
 (> r c))
(assert
 (let ((?x29 (* x r)))
(= (* c (+ s x)) ?x29)))
(check-sat)
