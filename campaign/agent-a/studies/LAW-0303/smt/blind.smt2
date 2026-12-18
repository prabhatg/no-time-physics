; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (and (distinct x y) true))
(assert
 (let ((?x21 (* y y)))
(let ((?x70 (* x x)))
(= ?x70 ?x21))))
(check-sat)
