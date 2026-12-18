; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun w () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun r () Real)
(assert
 (> n 0.0))
(assert
 (<= (+ (+ x y) w) n))
(assert
 (>= x r))
(assert
 (>= y r))
(assert
 (>= w r))
(assert
 (let ((?x49 (* 3.0 r)))
(> ?x49 n)))
(check-sat)
