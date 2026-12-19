; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= t 1.0))
(assert
 (let ((?x529 (* 4.0 x)))
 (= ?x529 (* 4.0 t))))
(assert
 (let ((?x457 (* 6.0 y)))
 (= ?x457 (* 6.0 t))))
(assert
 (= x y))
(check-sat)
