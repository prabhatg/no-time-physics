; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> t 0.0))
(assert
 (>= y 0.0))
(assert
 (<= (* 2.0 y) x))
(assert
 (= (* a (+ t y)) t))
(assert
 (let ((?x485 (* 2.0 t)))
 (= (* b (+ ?x485 x)) ?x485)))
(assert
 (< a b))
(check-sat)
