; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun s () Real)
(declare-fun t () Real)
(assert
 (= (+ x y) 1.0))
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (<= s 2.0))
(assert
 (<= t 2.0))
(assert
 (> (+ (* s x) (* t y)) 2.0))
(check-sat)
