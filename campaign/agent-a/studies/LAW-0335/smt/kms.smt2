; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (> t 0.0))
(assert
 (> a 0.0))
(assert
 (let ((?x62 (* a (^ t 2.0))))
 (= (* (* x a) (^ (+ 1.0 t) 2.0)) ?x62)))
(assert
 (>= x 1.0))
(check-sat)
