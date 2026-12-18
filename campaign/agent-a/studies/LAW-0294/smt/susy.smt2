; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (>= y x))
(assert
 (let ((?x59 (* x x)))
(let ((?x31 (* y y)))
(< ?x31 ?x59))))
(check-sat)
