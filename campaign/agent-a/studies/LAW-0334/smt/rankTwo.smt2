; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun z () Real)
(declare-fun u () Real)
(assert
 (let ((?x44 (* 2.0 (+ a (/ (* 3.0 y) 4.0)))))
(let ((?x38 (* z v)))
(let ((?x37 (+ (* a (- (* 2.0 u) v)) (* y (- (/ (* 3.0 u) 2.0) (/ v 2.0))))))
(and (distinct (+ ?x37 ?x38) (+ (* ?x44 u) (* (- (+ (+ a y) z) ?x44) v))) true)))))
(check-sat)
