; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun c () Real)
(declare-fun s () Real)
(declare-fun x () Real)
(assert
 (> c r))
(assert
 (> r 0.0))
(assert
 (> s 0.0))
(assert
 (> x 0.0))
(assert
 (let ((?x74 (* x r)))
(= (* c (+ s x)) ?x74)))
(check-sat)
