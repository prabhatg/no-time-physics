; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun w () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (>= z 0.0))
(assert
 (>= w 0.0))
(assert
 (= (+ (+ (+ x y) z) w) 1.0))
(assert
 (let ((?x29 (+ x y)))
 (= (/ 8.0 9.0) ?x29)))
(assert
 (let ((?x35 (+ x z)))
 (= (/ 2.0 3.0) ?x35)))
(assert
 (= (/ 16.0 29.0) x))
(check-sat)
