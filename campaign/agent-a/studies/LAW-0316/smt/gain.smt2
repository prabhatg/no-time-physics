; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun c () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x562 (* x y)))
 (>= ?x562 (+ (* c c) (* t t)))))
(assert
 (= x 0.0))
(assert
 (and (distinct t 0.0) true))
(check-sat)
