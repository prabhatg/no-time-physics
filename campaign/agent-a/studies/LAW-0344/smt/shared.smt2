; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (= z 1.0))
(assert
 (let ((?x101 (+ x y)))
 (> (+ ?x101 (* 2.0 z)) ?x101)))
(assert
 (let ((?x109 (* z z)))
(let ((?x36 (* x y)))
(>= ?x36 ?x109))))
(check-sat)
