; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> d 0.0))
(assert
 (let ((?x41 (* d y)))
 (let ((?x29 (* d x)))
 (= ?x29 ?x41))))
(assert
 (and (distinct x y) true))
(check-sat)
