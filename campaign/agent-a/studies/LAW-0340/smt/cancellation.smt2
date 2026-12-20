; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= (/ 1.0 960.0) x))
(assert
 (let ((?x146 (- x)))
 (= y ?x146)))
(assert
 (= (/ 1.0 1200.0) z))
(assert
 (let ((?x90 (* 2.0 z)))
 (>= ?x90 (ite (> (+ x y) 0.0) (+ x y) (- (+ x y))))))
(assert
 (let ((?x95 (+ (ite (> x 0.0) x (- x)) (ite (> y 0.0) y (- y)))))
(let ((?x90 (* 2.0 z)))
(< ?x90 ?x95))))
(check-sat)
