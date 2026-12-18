; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (= (* 2.0 y) x))
(assert
 (let ((?x42 (* 17.0 x)))
(let ((?x97 (+ (* 9.0 x) (* 16.0 y))))
(and (distinct ?x97 ?x42) true))))
(check-sat)
