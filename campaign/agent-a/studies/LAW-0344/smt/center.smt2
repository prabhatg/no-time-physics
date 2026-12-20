; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (- (/ 1.0 2.0)) x))
(assert
 (let ((?x44 (* 4.0 y)))
 (= ?x44 (- 1.0 x))))
(assert
 (< (/ 1.0 4.0) y))
(check-sat)
