; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x49 (* y y)))
 (let ((?x64 (* x x)))
 (= ?x64 ?x49))))
(assert
 (and (distinct x y) true))
(assert
 (and (distinct x (- y)) true))
(check-sat)
