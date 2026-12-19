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
 (let ((?x73 (+ x y)))
 (= (/ 4.0 9.0) ?x73)))
(assert
 (let ((?x33 (+ x z)))
 (= (/ 16.0 45.0) ?x33)))
(assert
 (= (/ 8.0 55.0) x))
(check-sat)
