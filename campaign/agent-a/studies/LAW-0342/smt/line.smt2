; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun t () Real)
(declare-fun m () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (let ((?x96 (* m x)))
 (= ?x96 t)))
(assert
 (= y (- t)))
(assert
 (and (distinct (+ y (* m (+ x (* (+ y t) a)))) 0.0) true))
(check-sat)
