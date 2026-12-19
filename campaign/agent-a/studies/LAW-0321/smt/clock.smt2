; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun p () Real)
(assert
 (> x 0.0))
(assert
 (> p 0.0))
(assert
 (let ((?x92 (* p p)))
(>= ?x92 (+ ?x92 (* x x)))))
(check-sat)
