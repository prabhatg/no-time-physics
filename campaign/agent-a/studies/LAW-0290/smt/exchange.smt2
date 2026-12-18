; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= t 1.0))
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= x 1.0))
(assert
 (= y (- 1.0)))
(assert
 (= (+ (+ (+ (* a t) x) (* b t)) y) (* (+ a b) t)))
(assert
 (let ((?x50 (* a t)))
(let ((?x96 (+ ?x50 x)))
(and (distinct ?x96 ?x50) true))))
(check-sat)
