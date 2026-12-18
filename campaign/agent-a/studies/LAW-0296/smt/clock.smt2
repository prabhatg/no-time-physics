; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun t () Real)
(assert
 (= x 1.0))
(assert
 (= t 2.0))
(assert
 (let ((?x57 (* t x)))
 (= ?x57 (* (/ t 2.0) (* 2.0 x)))))
(assert
 (let ((?x134 (* 2.0 x)))
(and (distinct x ?x134) true)))
(check-sat)
