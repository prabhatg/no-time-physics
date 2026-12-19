; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun h () Real)
(declare-fun g () Real)
(assert
 (= (/ 1.0 250.0) k))
(assert
 (= h 7.0))
(assert
 (= (/ 1.0 4.0) g))
(assert
 (let ((?x34 (* g g)))
 (< (* k h) ?x34)))
(assert
 (> k 0.0))
(check-sat)
