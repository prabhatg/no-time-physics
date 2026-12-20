; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x 1.0))
(assert
 (= y 0.0))
(assert
 (= z 2.0))
(assert
 (= (/ (+ y z) 2.0) x))
(assert
 (let ((?x23 (* x x)))
(> (/ (+ (* y y) (* z z)) 2.0) ?x23)))
(check-sat)
