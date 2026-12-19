; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun e () Real)
(declare-fun s () Real)
(declare-fun z () Real)
(assert
 (>= x 0.0))
(assert
 (>= e 0.0))
(assert
 (= (+ (* s s) (* x x)) 1.0))
(assert
 (let ((?x81 (* z z)))
 (= ?x81 (+ (* e e) (* s s)))))
(assert
 (> z 1.0))
(assert
 (<= e x))
(check-sat)
