; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x50 (* y y)))
 (let ((?x61 (* x x)))
 (let ((?x44 (+ ?x61 ?x50)))
 (> ?x44 0.0)))))
(assert
 (> (^ (+ x y) 2.0) (* 2.0 (+ (* x x) (* y y)))))
(check-sat)
