; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun e () Real)
(assert
 (> x 0.0))
(assert
 (<= (/ 9.0 10.0) y))
(assert
 (>= (/ 11.0 10.0) y))
(assert
 (> e 0.0))
(assert
 (let ((?x150 (* (* 2.0 x) y)))
 (>= ?x150 e)))
(assert
 (let ((?x56 (* (/ 7.0 5.0) e)))
 (let ((?x150 (* (* 2.0 x) y)))
 (<= ?x150 ?x56))))
(assert
 (or (< x (* (/ 9.0 20.0) e)) (> x (* (/ 4.0 5.0) e))))
(check-sat)
