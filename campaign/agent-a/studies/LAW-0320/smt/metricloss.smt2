; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun p () Real)
(assert
 (> x 0.0))
(assert
 (> p 0.0))
(assert
 (let ((?x113 (* p p)))
(>= ?x113 (+ ?x113 (* x x)))))
(check-sat)
