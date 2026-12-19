; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun p () Real)
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (let ((?x36 (+ (^ (- 1.0 (* (- 1.0 p) x)) 2.0) (^ (* (- 1.0 p) y) 2.0))))
(and (distinct ?x36 (+ (* p p) (* (* 2.0 (- 1.0 p)) (- 1.0 x)))) true)))
(check-sat)
