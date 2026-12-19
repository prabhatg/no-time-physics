; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun x () Real)
(declare-fun s () Real)
(assert
 (= e 0.0))
(assert
 (> x 0.0))
(assert
 (= (+ (* s s) (* x x)) 1.0))
(assert
 (> s 0.0))
(assert
 (< (+ (* s s) (* e e)) 1.0))
(check-sat)
