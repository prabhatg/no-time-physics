; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x93 (* 3.0 y)))
 (= x ?x93)))
(assert
 (> x 0.0))
(assert
 (= (- x (* 3.0 y)) 0.0))
(assert
 (let ((?x93 (* 3.0 y)))
(let ((?x32 (+ x ?x93)))
(and (distinct ?x32 0.0) true))))
(check-sat)
