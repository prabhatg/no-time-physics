; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (> a 0.0))
(assert
 (< a 1.0))
(assert
 (let ((?x37 (^ a 4.0)))
(let ((?x29 (^ a 3.0)))
(= ?x29 ?x37))))
(check-sat)
