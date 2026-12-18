; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun h () Real)
(declare-fun y () Real)
(assert
 (= x 0.0))
(assert
 (and (distinct h 0.0) true))
(assert
 (let ((?x67 (* h h)))
(let ((?x71 (* x y)))
(>= ?x71 ?x67))))
(check-sat)
