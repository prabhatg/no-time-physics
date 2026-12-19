; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= x (- y)))
(assert
 (and (distinct x y) true))
(assert
 (let ((?x152 (* y y)))
(let ((?x127 (* x x)))
(= ?x127 ?x152))))
(check-sat)
