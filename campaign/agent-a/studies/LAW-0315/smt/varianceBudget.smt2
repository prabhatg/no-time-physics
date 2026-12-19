; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> t 0.0))
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (let ((?x91 (* t t)))
 (>= (* (* 4.0 x) y) ?x91)))
(assert
 (let ((?x61 (+ x y)))
(< ?x61 t)))
(check-sat)
