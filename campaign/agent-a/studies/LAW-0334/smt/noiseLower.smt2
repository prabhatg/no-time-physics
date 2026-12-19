; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun e () Real)
(declare-fun a () Real)
(declare-fun g () Real)
(declare-fun h () Real)
(assert
 (>= y 0.0))
(assert
 (>= z 0.0))
(assert
 (>= e 0.0))
(assert
 (>= (+ g e) (+ (+ a y) z)))
(assert
 (<= (- h e) (+ a (/ (* 3.0 y) 4.0))))
(assert
 (> (- (- (* 4.0 h) (* 3.0 g)) (* 7.0 e)) a))
(check-sat)
