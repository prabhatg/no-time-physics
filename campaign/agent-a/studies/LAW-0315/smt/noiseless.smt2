; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x67 (* x y)))
 (>= ?x67 (+ (* z z) 1.0))))
(assert
 (or (= x 0.0) (= y 0.0)))
(check-sat)
