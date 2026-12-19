; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (let ((?x55 (* b b)))
 (let ((?x54 (* a a)))
 (let ((?x32 (+ ?x54 ?x55)))
 (= ?x32 1.0)))))
(assert
 (and (distinct (* (+ (* a a) (* b b)) x) x) true))
(check-sat)
