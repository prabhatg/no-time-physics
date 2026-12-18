; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun h () Real)
(assert
 (= x y))
(assert
 (= h 1.0))
(assert
 (let ((?x67 (* h h)))
 (let ((?x71 (* x y)))
 (>= ?x71 ?x67))))
(assert
 (= x 1.0))
(check-sat)
