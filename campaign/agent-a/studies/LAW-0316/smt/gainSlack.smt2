; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(declare-fun c () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (> t 0.0))
(assert
 (let ((?x562 (* x y)))
(> ?x562 (+ (* c c) (* t t)))))
(check-sat)
