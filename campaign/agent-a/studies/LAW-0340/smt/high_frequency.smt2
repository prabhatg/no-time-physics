; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun s () Real)
(declare-fun w () Real)
(declare-fun x () Real)
(assert
 (>= t 0.0))
(assert
 (>= s t))
(assert
 (> s 0.0))
(assert
 (> w 0.0))
(assert
 (>= (* x (+ s t)) w))
(assert
 (< (* (* 2.0 s) x) w))
(check-sat)
