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
 (let ((?x39 (* x y)))
 (let ((?x59 (* z z)))
 (<= ?x59 ?x39))))
(assert
 (let ((?x46 (+ x y)))
(> (+ ?x46 (* 2.0 z)) ?x46)))
(check-sat)
