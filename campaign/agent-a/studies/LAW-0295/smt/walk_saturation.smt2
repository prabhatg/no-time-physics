; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun r () Real)
(declare-fun w () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= n 6.0))
(assert
 (= r 2.0))
(assert
 (<= (+ (+ x y) w) n))
(assert
 (>= x r))
(assert
 (>= y r))
(assert
 (>= w r))
(check-sat)
