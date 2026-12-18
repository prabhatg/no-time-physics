; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (let ((?x46 (* b b)))
 (= ?x46 (* (* 6.0 a) a))))
(assert
 (let ((?x46 (* b b)))
 (= ?x46 (* (* 5.0 a) a))))
(assert
 (let ((?x46 (* b b)))
(let ((?x26 (* a a)))
(let ((?x40 (+ ?x26 ?x46)))
(> ?x40 0.0)))))
(check-sat)
