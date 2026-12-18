; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x30 (* b b)))
 (let ((?x51 (* a a)))
 (let ((?x38 (+ ?x51 ?x30)))
 (> ?x38 0.0)))))
(assert
 (let ((?x30 (* b b)))
(let ((?x51 (* a a)))
(let ((?x38 (+ ?x51 ?x30)))
(= ?x38 0.0)))))
(check-sat)
